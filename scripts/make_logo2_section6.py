# Source of content/logo-course-2/section-6.json. Edit the JSON directly for small changes.
"""Writes content/logo-course-2/section-6.json (Logo Course 2, Section 6: Turtle Geometry and Maths).
Reading level about 11 to 12 years. No Cambridge pseudocode panel in this section (it is approved only for Sections 1, 3, 4 and 8);
Grown-up corners explain Pythagoras (DISTANCE), SIN and COS and the maths-book angle, and MOD in Python and Cambridge pseudocode.
Engine facts used here (probed, see the PR 6 handover):
  - SIN and COS work in degrees. The heading is measured clockwise from the top, so the point at heading a on a circle of radius r
    is x = r * SIN a, y = r * COS a. This puts hour 12 at the top and hour 3 on the right, like a clock;
  - POS gives [x y]; DISTANCE [x y] and TOWARDS [x y] are measured from where the turtle is now; SETPOS [x y] moves there;
  - ARCTAN takes ONE number (ARCTAN 1 is 45), so it is not taught here: TOWARDS does the job;
  - maths words bind tightly: INT 17 / 5 is (INT 17) / 5, ROUND 100 * COS 30 rounds only the 100. Use round brackets;
  - a sum cannot go straight inside ITEM (ITEM 1 + MOD :n 3 :list is a mistake): work the pick out first with MAKE;
  - MOD :h 12 * 30 + :m / 2 is worked out as ((MOD :h 12) * 30) + (:m / 2);
  - FOR [h 1 12 1] keeps h inside the loop only, so it does not change a procedure input called :h;
  - a zero-length line is ignored by the shape and lines checks, so SPOT draws a line of 1 step (FD 1 BK 1) with a thick pen;
  - LABEL starts writing at the turtle (left end, baseline), so numbers on a clock are moved left 6 and down 6;
  - READWORD answers are words, but :hour * 30 works with them."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content" / "logo-course-2"


def img(name, alt):
    return {"src": f"logo-course-2/{name}", "alt": alt, "width": 640, "height": 480}


VALID = {"type": "valid", "label": "Runs with no mistakes", "fail": "Logo found a mistake. Read the yellow Fix this box under the drawing."}


def shape(label="Draws the picture you were asked for", fail="Your drawing is not the same as the one asked for yet. Check your numbers and the order of your steps. Press Show outline to see the target.", code=None):
    c = {"type": "shape", "label": label, "fail": fail}
    if code:
        c["code"] = code
    return c


def has(pattern, label, fail, n=None):
    c = {"type": "code_has", "pattern": pattern, "label": label, "fail": fail}
    if n:
        c["min"] = n
    return c


def lacks(pattern, label, fail):
    return {"type": "code_lacks", "pattern": pattern, "label": label, "fail": fail}


def out(lines, label, fail, extra=False):
    c = {"type": "output", "lines": lines, "label": label, "fail": fail}
    if extra:
        c["extra"] = True
    return c


def out_has(text, label, fail):
    return {"type": "output", "has": text, "label": label, "fail": fail}


def loop(kind, label, fail):
    c = {"type": "uses_loop", "label": label, "fail": fail}
    if kind:
        c["kind"] = kind
    return c


def ends(x, y, label, fail, tol=2):
    return {"type": "ends_at", "x": x, "y": y, "tol": tol, "label": label, "fail": fail}


def cols(n, label, fail, fills=False):
    c = {"type": "colours", "min": n, "label": label, "fail": fail}
    if fills:
        c["fills"] = True
    return c


def task(step, outline="off"):
    """A code task with a dotted target: the outline starts hidden (Show outline brings it back), or showing on project parts."""
    step["outline"] = outline
    return step


def grownup(text):
    return f'<aside class="lc-grownup"><p class="lc-grownup-title">Grown-up corner</p>{text}</aside>'


PREDICT = "Predict what happens. Choose your answer, then run the code to check."

SPOT = ["TO SPOT", "  SETPENSIZE 10", "  FD 1", "  BK 1", "  SETPENSIZE 1", "END"]
TILE = ["TO TILE", "  REPEAT 4 [FD 30 RT 90]", "  PU RT 45 FD 15 LT 45 PD", "  FILL", "  PU RT 45 BK 15 LT 45 PD", "END"]
POLY = ["TO POLY :n :r", "  LOCAL \"a", "  PU SETXY 0 :r PD", "  REPEAT :n [MAKE \"a REPCOUNT * 360 / :n SETXY :r * SIN :a :r * COS :a]", "END"]
AXES = ["TO AXES", "  PU SETXY -150 0 PD SETXY 150 0", "  PU SETXY 0 -150 PD SETXY 0 150",
        "  FOR [x -4 4 1] [PU SETXY :x * 25 0 PD SETH 0 FD 5 BK 10 FD 5]", "  PU HOME PD", "END"]
SCALES = ["MAKE \"sx 25", "MAKE \"sy 10"]
NEXT36 = "PU RT 90 FD 36 LT 90 PD"

# ---------------------------------------------------------------- Lesson 1: POS, DISTANCE and TOWARDS
L1 = {
    "id": "pos-distance-towards",
    "title": "POS, DISTANCE and TOWARDS",
    "summary": "Find out where the turtle is, how far away a place is, and which way to face to get there.",
    "steps": [
        {"type": "learn", "title": "POS: where is the turtle?",
         "html": "<p>You already know <code>XCOR</code> and <code>YCOR</code>, which give the turtle's x and y. <code>POS</code> gives both at once, as a list of two numbers: x first, then y.</p><!--term-->"
                 "<p>The turtle's place is written as a list, such as <code>[40 60]</code>. <code>SETPOS [40 60]</code> sends the turtle to that place, just like <code>SETXY 40 60</code>.</p>",
         "image": img("logo2-pos-grid.svg", "The turtle after FD 60, RT 90 and FD 40 stands 40 steps right of home and 60 steps up. POS gives the list 40 60. XCOR gives 40 and YCOR gives 60."),
         "code": ["FD 60", "RT 90", "FD 40", "SHOW POS", "PRINT XCOR", "PRINT YCOR"],
         "after": "<ul><li>Try it. The Output panel shows <code>[40 60]</code>, then <code>40</code>, then <code>60</code>.</li><li>The first item of <code>POS</code> is the same as <code>XCOR</code>, and the second item is the same as <code>YCOR</code>.</li></ul>",
         "terms": [{"word": "POS", "say": "Gives the turtle's place as a list: x first, then y.", "eg": "SHOW POS", "mark": "POS"}],
         "cheat": [{"code": "SHOW POS", "say": "Show the turtle's place as a list [x y]."}, {"code": "SETPOS [40 60]", "say": "Go to a place given as a list."}]},
        {"type": "learn", "title": "DISTANCE: how far away?",
         "html": "<p><code>DISTANCE</code> gives the straight-line distance from the turtle to a place. The place is a list of two numbers. The turtle does not move.</p><!--term-->"
                 "<p>From home, the place <code>[30 40]</code> is <strong>50</strong> steps away. It is not 30 + 40 = 70, because the turtle walks in a straight line, not along the edges of the grid.</p>"
                 + grownup("<p>Logo works out <code>DISTANCE</code> with Pythagoras' theorem. In a right-angled triangle, the square of the longest side is the sum of the squares of the other two sides. For the place [30 40]: 30 &times; 30 + 40 &times; 40 = 2500, and the square root of 2500 is 50.</p>"),
         "image": img("logo2-distance.svg", "Home is at 0 0 and a flag is at 30 40. The straight line from home to the flag is the longest side of a right-angled triangle with sides of 30 and 40. DISTANCE [30 40] gives 50."),
         "code": ["PRINT DISTANCE [30 40]", "SETXY 30 40", "PRINT DISTANCE [0 0]", "PRINT DISTANCE [30 40]"],
         "after": "<ul><li>Try it. The Output panel shows <code>50</code>, <code>50</code> and <code>0</code>.</li><li>From home the flag is 50 steps away. Once the turtle is at the flag, home is 50 steps away and the flag is 0 steps away.</li></ul>",
         "terms": [{"word": "DISTANCE", "say": "Gives how far the turtle is from a place, in a straight line.", "eg": "PRINT DISTANCE [30 40]", "mark": "DISTANCE"}],
         "cheat": [{"code": "DISTANCE [30 40]", "say": "How far away a place is, in a straight line."}]},
        {"type": "learn", "title": "TOWARDS: which way?",
         "html": "<p><code>TOWARDS</code> gives the heading the turtle must face to point at a place. Use it with <code>SETH</code> to turn the turtle.</p><!--term-->"
                 "<p>Then <code>FD DISTANCE</code> walks exactly the right way. These two lines send the turtle in a straight line to any place:</p>"
                 "<p><code>SETH TOWARDS [60 80]</code><br><code>FD DISTANCE [60 80]</code></p>"
                 "<p>Both are measured from <strong>where the turtle is now</strong>, not from home.</p>",
         "image": img("logo2-towards.svg", "The turtle is at home and a flag is at 60 80. TOWARDS [60 80] gives the heading 36.87 degrees, measured clockwise from straight up. DISTANCE [60 80] gives 100. SETH TOWARDS then FD DISTANCE walks straight to the flag."),
         "code": ["PRINT TOWARDS [60 80]", "SETH TOWARDS [60 80]", "FD DISTANCE [60 80]", "SHOW POS"],
         "after": "<ul><li>Try it. The turtle turns to 36.869898 degrees, walks 100 steps and arrives at <code>[60 80]</code>.</li><li>Change the place to <code>[-60 80]</code> in all three lines and run it again.</li></ul>",
         "terms": [{"word": "TOWARDS", "say": "Gives the heading to face to point at a place. Use it with SETH.", "eg": "SETH TOWARDS [60 80]", "mark": "TOWARDS"}],
         "remember": ["<code>POS</code> gives the turtle's place as a list <code>[x y]</code>.", "<code>DISTANCE [x y]</code> gives how far away a place is.", "<code>TOWARDS [x y]</code> gives the heading to face the place.", "<code>SETH TOWARDS [x y]</code> then <code>FD DISTANCE [x y]</code> walks straight there."],
         "cheat": [{"code": "SETH TOWARDS [60 80]", "say": "Turn to face the place."}, {"code": "FD DISTANCE [60 80]", "say": "Walk straight to it."}]},
        {"type": "quiz", "ask": "What does POS give?", "options": ["A list of two numbers: x then y", "The heading of the turtle", "Whether the pen is up or down", "The distance from home"], "answer": 0,
         "explain": "POS gives the turtle's place as a list, such as [40 60]. The first number is x and the second is y."},
        {"type": "quiz", "ask": "From home, what does DISTANCE [0 70] give?", "options": ["70", "0", "7", "180"], "answer": 0,
         "explain": "The place [0 70] is straight up from home, so it is 70 steps away."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["SETXY 0 80", "PRINT TOWARDS [0 0]"],
         "options": ["180", "0", "90", "80"], "answer": 0,
         "explain": "The turtle is at the top of the screen. To face home it must point straight down, and the heading for straight down is 180."},
        {"type": "quiz", "ask": "TOWARDS gives a distance in steps.", "options": ["True", "False"], "answer": 1,
         "explain": "False. TOWARDS gives a heading, which is a turning angle. DISTANCE is the one that gives steps."},
        {"type": "quiz", "ask": "Which line turns the turtle to face the place [50 50]?", "options": ["SETH TOWARDS [50 50]", "SETH DISTANCE [50 50]", "FD TOWARDS [50 50]", "SETPOS [50 50]"], "answer": 0,
         "explain": "TOWARDS gives the heading and SETH turns to it. SETPOS would jump to the place without turning, and FD needs a number of steps."},
        {"type": "fill", "ask": "Finish the code so the turtle faces the place [60 80] and walks straight to it.",
         "code": ["SETH [[TOWARDS]] [60 80]", "FD [[DISTANCE]] [60 80]"], "extra": ["POS", "HEADING"],
         "explain": "TOWARDS gives the heading to turn to. DISTANCE gives how many steps to walk."},
        {"type": "code", "title": "Spot the bug: the wrong place",
         "html": "<p>This turtle should walk straight to the flag at <code>[60 80]</code>, but it ends up in the wrong place.</p>"
                 "<p>Press ▶ Run and read the place in the Output panel. Then fix the bug.</p>",
         "starter": ["SETH DISTANCE [60 80]", "FD TOWARDS [60 80]", "SHOW POS"],
         "hint": "TOWARDS and DISTANCE are the wrong way round. SETH needs a heading, and FD needs steps.",
         "checks": [VALID, ends(60, 80, "Ends at the flag, [60 80]", "The turtle should end at [60 80]. Use SETH to turn and FD to walk."),
                    has(r"SETH\s+TOWARDS\s*\[", "Turns with SETH TOWARDS", "Turn with SETH TOWARDS [60 80]."), has(r"FD\s+DISTANCE\s*\[", "Walks with FD DISTANCE", "Walk with FD DISTANCE [60 80].")],
         "solution": ["SETH TOWARDS [60 80]", "FD DISTANCE [60 80]", "SHOW POS"]},
        task({"type": "code", "title": "Your turn: three flags",
              "html": "<p>Visit three flags and come home. The turtle must walk in a straight line from place to place:</p>"
                      "<ol><li>From home to <code>[60 80]</code></li><li>Then to <code>[-60 80]</code></li><li>Then back home to <code>[0 0]</code></li></ol>"
                      "<p>Each leg needs <code>SETH TOWARDS</code> and then <code>FD DISTANCE</code>. Remember: both are measured from where the turtle is now.</p>",
              "starter": ["; Leg 1: home to [60 80]", "; Leg 2: to [-60 80]", "; Leg 3: back to [0 0]"],
              "trace": ["SETXY 60 80", "SETXY -60 80", "SETXY 0 0"],
              "hint": "SETH TOWARDS [60 80], FD DISTANCE [60 80]. Then the same two lines with [-60 80], and then with [0 0].",
              "checks": [VALID, shape("Draws a triangle through the three places", "Your drawing is not the triangle yet. Each leg is SETH TOWARDS and FD DISTANCE with the next place."),
                         has(r"\bTOWARDS\b", "Uses TOWARDS three times", "Use SETH TOWARDS [x y] for each of the three legs.", 3), has(r"\bDISTANCE\b", "Uses DISTANCE three times", "Use FD DISTANCE [x y] for each of the three legs.", 3),
                         ends(0, 0, "Ends back at home", "The last leg should end at [0 0].")],
              "solution": ["SETH TOWARDS [60 80]", "FD DISTANCE [60 80]", "SETH TOWARDS [-60 80]", "FD DISTANCE [-60 80]", "SETH TOWARDS [0 0]", "FD DISTANCE [0 0]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 2: SIN and COS
L2 = {
    "id": "sin-and-cos",
    "title": "SIN and COS: Points Round a Circle",
    "summary": "Use SIN and COS to find points on a circle, put twelve dots round a clock face, and add the hour numbers.",
    "steps": [
        {"type": "learn", "title": "SIN and COS give a place",
         "html": "<p>A <strong>radius</strong> is the distance from the centre of a circle to its edge. Every point on a circle is one radius from the centre.</p><!--term-->"
                 "<p>To find the point at an angle on a circle, use <code>SIN</code> and <code>COS</code>. They turn an angle into a number between -1 and 1. Multiply each one by the radius:</p>"
                 "<ul><li>x = <code>radius * SIN angle</code></li><li>y = <code>radius * COS angle</code></li></ul><!--term-->"
                 "<p>The angle is a heading, like the one <code>SETH</code> uses: 0 is straight up, 90 is right, 180 is down and 270 is left.</p>"
                 + grownup("<p>SIN and COS come from right-angled triangles. Maths books measure the angle anticlockwise from the right, so there x uses COS and y uses SIN. Logo measures the heading clockwise from the top, so the two swap places: x uses SIN and y uses COS.</p>"),
         "image": img("logo2-sin-cos-circle.svg", "A circle of radius 100 with its centre at home. The point at the heading 30 degrees is at x = 100 times SIN 30, which is 50, and y = 100 times COS 30, which is 86.6. A right-angled triangle joins the centre, the point and the point's x position on the horizontal line."),
         "code": ["MAKE \"a 30", "PRINT SIN :a", "PRINT COS :a", "PRINT 100 * SIN :a", "PRINT 100 * COS :a", "SETXY 100 * SIN :a 100 * COS :a"],
         "after": "<ul><li>Try it. SIN 30 is 0.5 and COS 30 is 0.866025. Times the radius 100, the point is at x = 50 and y = 86.6025.</li><li>The turtle draws a line to that point. It is exactly 100 steps from home, on the circle.</li><li>Change <code>:a</code> to <code>90</code>. SIN 90 is 1 and COS 90 is 0, so the turtle goes straight right.</li></ul>",
         "terms": [{"word": "Radius", "say": "The distance from the centre of a circle to its edge.", "eg": "SETXY 100 * SIN :a 100 * COS :a", "mark": "100"},
                   {"word": "SIN and COS", "say": "Turn an angle into a number from -1 to 1. Times the radius, they give the x and y of a point on a circle.", "eg": "SETXY :r * SIN :a :r * COS :a", "mark": "SIN :a"}],
         "cheat": [{"code": "SETXY :r * SIN :a :r * COS :a", "say": "Go to the point at angle :a on a circle of radius :r."}, {"code": "PRINT SIN 30", "say": "SIN works in degrees. The answer is 0.5."}]},
        {"type": "learn", "title": "Dots round a circle",
         "html": "<p>A clock face has twelve dots, one every 30 degrees. <code>FOR</code> can count the angles for you: 0, 30, 60 and so on up to 330. For each angle the turtle lifts the pen, jumps to the point and makes a dot.</p>"
                 "<p><code>SPOT</code> is a small procedure that makes a fat dot. It draws a very short line with a thick pen.</p>",
         "image": img("logo2-clock-dots.svg", "Twelve dots on a circle, one every 30 degrees. The dot at the top is angle 0, the dot on the right is angle 90, the one at the bottom is 180 and the one on the left is 270. The last dot is at 330, so the loop stops at 330 and not 360."),
         "code": SPOT + ["FOR [a 0 330 30] [PU SETXY 90 * SIN :a 90 * COS :a PD SPOT]"],
         "after": "<ul><li>Try it. Twelve dots make a ring, with one at the top.</li><li>Why stop at 330? Angle 360 is the same place as angle 0, so the top dot would be drawn twice.</li><li>Change both <code>90</code> numbers to <code>60</code>. The ring gets smaller. The radius is the only thing that changes.</li></ul>",
         "cheat": [{"code": "FOR [a 0 330 30] [ ... ]", "say": "Count the angles round a circle."}, {"code": "PU SETXY 90 * SIN :a 90 * COS :a PD", "say": "Jump to the point without drawing."}]},
        {"type": "learn", "title": "Numbers on the clock face",
         "html": "<p>A clock needs numbers. <code>LABEL</code> writes a number or word where the turtle is. The hour numbers sit a little closer to the centre, so use a smaller radius, such as 68.</p>"
                 "<p>Hour <code>h</code> is at the angle <code>h * 30</code>. <code>LABEL</code> starts writing at the turtle, so the sum moves a little left and down (<code>- 6</code>) to centre the number.</p>",
         "code": SPOT + ["FOR [a 0 330 30] [PU SETXY 90 * SIN :a 90 * COS :a PD SPOT]", "FOR [h 1 12 1] [MAKE \"a :h * 30 PU SETXY 68 * SIN :a - 6 68 * COS :a - 6 PD LABEL :h]"],
         "after": "<ul><li>Try it. The numbers 1 to 12 sit inside the dots. The 12 is at the top.</li><li>Hour 12 is at angle 12 * 30 = 360, the same place as angle 0.</li></ul>",
         "remember": ["The point at angle <code>a</code> on a circle of radius <code>r</code> is <code>SETXY :r * SIN :a :r * COS :a</code>.", "The angle is a heading: 0 is up, 90 is right, 180 is down, 270 is left.", "<code>FOR [a 0 330 30]</code> counts the twelve clock angles.", "A smaller radius puts things closer to the centre."],
         "cheat": [{"code": "LABEL :h", "say": "Write the number :h at the turtle."}]},
        {"type": "quiz", "ask": "What is 100 * SIN 90?", "options": ["100", "0", "90", "1"], "answer": 0,
         "explain": "SIN 90 is 1, so 100 * 1 = 100. The point is 100 steps to the right of the centre."},
        {"type": "quiz", "ask": "Which command moves the turtle to the point at angle :a on a circle of radius 50?", "options": ["SETXY 50 * SIN :a 50 * COS :a", "SETXY 50 * COS :a 50 * SIN :a", "SETXY SIN :a COS :a", "FD 50 * SIN :a"], "answer": 0,
         "explain": "In Logo, x uses SIN and y uses COS, and both are multiplied by the radius. The other lines swap them, leave out the radius, or move the wrong way."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"a 180", "PRINT 80 * SIN :a", "PRINT 80 * COS :a"],
         "options": ["0 then -80", "80 then 0", "-80 then 0", "0 then 80"], "answer": 0,
         "explain": "At 180 degrees the point is straight below the centre, so x is 0 and y is -80."},
        {"type": "quiz", "ask": "At the angle 90, the point on the circle is to the right of the centre.", "options": ["True", "False"], "answer": 0,
         "explain": "True. A heading of 90 points right, so x = radius * SIN 90 = radius and y = radius * COS 90 = 0."},
        {"type": "quiz", "ask": "How many angles does FOR [a 0 330 30] use?", "options": ["12", "11", "330", "30"], "answer": 0,
         "explain": "The angles are 0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300 and 330. That is 12 angles, one for each hour."},
        {"type": "fill", "ask": "Finish the code. It works out x and y for the point at 90 degrees on a circle of radius 50.",
         "code": ["MAKE \"a 90", "MAKE \"x 50 * [[SIN]] :a", "MAKE \"y 50 * [[COS]] :a", "PRINT SE :x :y"], "extra": ["ITEM", "ROUND"],
         "explain": "x uses SIN and y uses COS. At 90 degrees x is 50 and y is 0, so the Output panel shows 50 0."},
        {"type": "code", "title": "Spot the bug: the ring is turned",
         "html": "<p>This ring of five dots should have one dot at the <strong>top</strong>. But one dot is on the right instead.</p>"
                 "<p>Press ▶ Run, look at the ring, then fix the bug.</p>",
         "starter": SPOT + ["FOR [a 0 288 72] [PU SETXY 90 * COS :a 90 * SIN :a PD SPOT]"],
         "trace": SPOT + ["REPEAT 5 [PU FD 90 PD SPOT PU BK 90 RT 72]"],
         "hint": "In Logo, x uses SIN and y uses COS. The two are the wrong way round.",
         "checks": [VALID, shape("Draws five dots with one at the top", "The dots are not in the right places yet. One dot should be at the top, straight above the centre."),
                    has(r"SETXY\s+90\s*\*\s*SIN\s*:a\s+90\s*\*\s*COS\s*:a", "x uses SIN and y uses COS", "Write SETXY 90 * SIN :a 90 * COS :a."), loop("FOR", "Uses FOR", "Keep the FOR loop.")],
         "solution": SPOT + ["FOR [a 0 288 72] [PU SETXY 90 * SIN :a 90 * COS :a PD SPOT]"]},
        task({"type": "code", "title": "Your turn: eight dots",
              "html": "<p>Make a ring of <strong>eight</strong> dots on a circle of radius <strong>100</strong>. The first dot is at the top. <code>SPOT</code> is made for you.</p>"
                      "<p>The dots are 360 / 8 = 45 degrees apart, so the last angle is 315.</p>",
              "starter": SPOT + ["; FOR the angles 0 to 315, step 45", "; Jump to the point with PU SETXY ... PD, then SPOT"],
              "trace": SPOT + ["REPEAT 8 [PU FD 100 PD SPOT PU BK 100 RT 45]"],
              "hint": "FOR [a 0 315 45] [PU SETXY 100 * SIN :a 100 * COS :a PD SPOT].",
              "checks": [VALID, shape("Draws eight dots on a circle of radius 100", "You need eight dots, 100 from the centre, one at the top."), has(r"\b(FOR|REPEAT)\b", "Uses a loop", "Use a loop, such as FOR [a 0 315 45] [ ... ], to count the angles."),
                         has(r"\bSIN\b", "Uses SIN", "x needs SIN: 100 * SIN :a."), has(r"\bCOS\b", "Uses COS", "y needs COS: 100 * COS :a.")],
              "solution": SPOT + ["FOR [a 0 315 45] [PU SETXY 100 * SIN :a 100 * COS :a PD SPOT]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 3: polygons inside a circle
L3 = {
    "id": "polygons-in-a-circle",
    "title": "Polygons Inside a Circle",
    "summary": "Put the corners of a polygon on a circle, then write one procedure that draws any polygon of any radius.",
    "steps": [
        {"type": "learn", "title": "Corners on a circle",
         "html": "<p>You have drawn polygons with <code>REPEAT 6 [FD 50 RT 60]</code>. There the <em>side length</em> was the size. Now the <strong>radius</strong> will be the size: all the corners sit on a circle of that radius.</p>"
                 "<p>A regular polygon with <code>n</code> corners has its corners <code>360 / n</code> degrees apart round the circle. A hexagon has 6 corners, and 360 / 6 = 60 degrees.</p><!--term-->"
                 "<p>Start at the top (angle 0) and go round: 60, 120, 180, 240, 300 and 360, which is back at the top.</p>",
         "image": img("logo2-polygon-circle.svg", "A hexagon drawn inside a circle. All six corners touch the circle. The corners are at the angles 0, 60, 120, 180, 240 and 300 degrees, and 360 divided by 6 is 60, so each corner is 60 degrees round from the last."),
         "code": ["ARC 360 100", "SETPC blue", "PU SETXY 0 100 PD", "FOR [a 60 360 60] [SETXY 100 * SIN :a 100 * COS :a]"],
         "after": "<ul><li>Try it. A circle, and a blue hexagon whose six corners touch it.</li><li><code>ARC 360 100</code> draws a circle of radius 100 with the turtle at its centre.</li><li>The first <code>SETXY</code> moves to the top corner with the pen up. Then the loop draws the six sides.</li></ul>",
         "terms": [{"word": "Corner angle", "say": "The angle round the circle from one corner to the next: 360 divided by the number of corners.", "eg": "360 / 6", "mark": "360 / 6"}],
         "cheat": [{"code": "360 / :n", "say": "The angle between corners."}, {"code": "ARC 360 100", "say": "Draw a circle of radius 100 round the turtle."}]},
        {"type": "learn", "title": "A POLY procedure",
         "html": "<p>Let us write a procedure that works for any number of corners <code>:n</code> and any radius <code>:r</code>.</p>"
                 "<p>On pass 1 of <code>REPEAT</code> the corner is one step round the circle, on pass 2 it is two steps, and so on. So the angle is <code>REPCOUNT * 360 / :n</code>. On the last pass it is 360, back at the top.</p>"
                 "<p><code>LOCAL \"a</code> keeps the variable <code>:a</code> inside the procedure, as you learned in Section 2.</p>",
         "image": img("logo2-poly-loop.svg", "A pentagon with five numbered corners. For POLY 5 100, REPCOUNT goes 1, 2, 3, 4, 5 and the angle REPCOUNT times 360 divided by 5 goes 72, 144, 216, 288 and 360. The fifth corner is at 360 degrees, back at the top."),
         "code": POLY + ["ARC 360 100", "SETPC blue", "POLY 5 100"],
         "after": "<ul><li>Try it. A pentagon sits inside the circle.</li><li>Change <code>POLY 5 100</code> to <code>POLY 8 100</code>. You get an octagon, and you did not change the procedure.</li></ul>",
         "cheat": [{"code": "MAKE \"a REPCOUNT * 360 / :n", "say": "The angle of this corner."}, {"code": "POLY 5 100", "say": "A pentagon on a circle of radius 100."}]},
        {"type": "learn", "title": "Any corners, any radius",
         "html": "<p>Because <code>:n</code> and <code>:r</code> are inputs, one procedure draws every polygon. The more corners, the closer the shape gets to the circle. With 3 corners you have a triangle, with 4 a square, and with 12 corners it already looks round.</p>"
                 "<p>The radius works the same way: <code>POLY 6 100</code> is a big hexagon and <code>POLY 6 50</code> is a small one.</p>",
         "image": img("logo2-poly-nested.svg", "Four polygons inside one circle: a triangle, a square, a hexagon and a polygon with 12 corners. All their corners touch the circle. The more corners, the more the shape looks like the circle."),
         "code": POLY + ["ARC 360 100", "SETPC red", "POLY 3 100", "SETPC orange", "POLY 4 100", "SETPC green", "POLY 6 100", "SETPC blue", "POLY 12 100"],
         "after": "<ul><li>Try it. Four polygons share one circle. The blue 12-sided shape is almost round.</li><li>Change every <code>100</code> after POLY to <code>60</code>. The polygons shrink, and the circle stays big.</li></ul>",
         "remember": ["The corners of a regular polygon are <code>360 / n</code> degrees apart.", "A corner at angle <code>a</code> is <code>SETXY :r * SIN :a :r * COS :a</code>.", "<code>REPCOUNT * 360 / :n</code> is the angle of the corner on each pass.", "<code>POLY :n :r</code> draws any polygon on any circle."],
         "cheat": [{"code": "TO POLY :n :r", "say": "A polygon with :n corners on a circle of radius :r."}]},
        {"type": "quiz", "ask": "How many degrees apart are the corners of a pentagon (5 corners) on a circle?", "options": ["72", "60", "108", "90"], "answer": 0,
         "explain": "360 divided by 5 is 72 degrees."},
        {"type": "quiz", "ask": "In TO POLY :n :r, what does :r stand for?", "options": ["The radius of the circle that the corners touch", "The number of corners", "The length of one side", "The turning angle"], "answer": 0,
         "explain": ":n is the number of corners and :r is the radius. Every corner is :r steps from the centre."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["REPEAT 4 [PRINT REPCOUNT * 360 / 4]"],
         "options": ["90, 180, 270, 360", "90, 90, 90, 90", "360, 360, 360, 360", "4, 8, 12, 16"], "answer": 0,
         "explain": "REPCOUNT is 1, 2, 3 and 4. Multiplied by 360 and divided by 4 gives 90, 180, 270 and 360."},
        {"type": "quiz", "ask": "The more corners a regular polygon has, the more it looks like a circle.", "options": ["True", "False"], "answer": 0,
         "explain": "True. A polygon with 3 corners is a triangle, but one with 100 corners looks almost exactly like a circle."},
        {"type": "quiz", "ask": "What does POLY 3 100 draw?", "options": ["A triangle with its corners on a circle of radius 100", "A circle with three dots", "A triangle with sides of 100", "Three circles"], "answer": 0,
         "explain": "The 3 is the number of corners and the 100 is the radius. The sides of this triangle are about 173 long, not 100."},
        {"type": "fill", "ask": "Finish the code. It goes to four corners of a square on a circle of radius 50, one after the other.",
         "code": ["FOR [a 0 270 90] [SETXY 50 * [[SIN]] :a 50 * [[COS]] :a]"], "extra": ["FD", "TOWARDS"],
         "explain": "x uses SIN and y uses COS. The angles 0, 90, 180 and 270 are the four corners of a square."},
        {"type": "code", "title": "Spot the bug: only one line",
         "html": "<p>This procedure should draw a hexagon, but it draws just one line. The program has no mistake, so Logo shows no Fix this box.</p>"
                 "<p>Press ▶ Run, look at the drawing, then fix the bug.</p>",
         "starter": ["TO POLY :n :r", "  LOCAL \"a", "  PU SETXY 0 :r PD", "  REPEAT :n [MAKE \"a 360 / :n SETXY :r * SIN :a :r * COS :a]", "END", "SETPC blue", "POLY 6 100"],
         "trace": POLY + ["SETPC blue", "POLY 6 100"],
         "hint": "The angle is the same on every pass, so the turtle goes to the same corner each time. Multiply by REPCOUNT.",
         "checks": [VALID, shape("Draws a hexagon on a circle of radius 100", "The shape is not a hexagon yet. Each pass should go to the next corner."), has(r"\bREPCOUNT\b", "Uses REPCOUNT", "Use REPCOUNT * 360 / :n so every pass has its own angle.")],
         "solution": POLY + ["SETPC blue", "POLY 6 100"]},
        task({"type": "code", "title": "Your turn: polygons in a circle",
              "html": "<p>Draw polygons with <strong>3, 4, 5, 6, 7 and 8</strong> corners, all on the circle of radius 100. The circle and <code>POLY</code> are made for you.</p>"
                      "<p>Use a loop, such as <code>FOR [n 3 8 1] [ ... ]</code>, so you do not write six lines.</p>",
              "starter": POLY + ["ARC 360 100", "SETPC blue", "; FOR n from 3 to 8: POLY :n 100"],
              "trace": POLY + ["ARC 360 100", "SETPC blue", "POLY 3 100", "POLY 4 100", "POLY 5 100", "POLY 6 100", "POLY 7 100", "POLY 8 100"],
              "hint": "FOR [n 3 8 1] [POLY :n 100].",
              "checks": [VALID, shape("Draws six polygons inside the circle", "You need polygons with 3, 4, 5, 6, 7 and 8 corners, all on the circle of radius 100."), has(r"\[[^\[\]]*\bPOLY\s+\S+", "Calls POLY inside a loop", "Put POLY inside a loop, such as FOR [n 3 8 1] [POLY :n 100], so you do not write six lines."),
                         has(r"\bPOLY\s+[^\n\[]*\d", "Calls POLY with a number of corners and a radius", "Call POLY with the number of corners and the radius, such as POLY :n 100.")],
              "solution": POLY + ["ARC 360 100", "SETPC blue", "FOR [n 3 8 1] [POLY :n 100]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 4: graphs
L4 = {
    "id": "graphs",
    "title": "Graphs: Plot a Rule",
    "summary": "Draw axes, work out y from x with a rule, and plot the straight line y = 2x and the curve y = x * x.",
    "steps": [
        {"type": "learn", "title": "Axes and a scale",
         "html": "<p>A <strong>graph</strong> is a picture of a rule that links two numbers, <code>x</code> and <code>y</code>. It is drawn on <strong>axes</strong>: the x axis goes across and the y axis goes up. They cross at home, <code>[0 0]</code>.</p><!--term--><!--term-->"
                 "<p>To <strong>plot</strong> a point, multiply each number by a scale factor so it fits the screen. Here <code>:sx</code> is 25 steps for each x and <code>:sy</code> is 10 steps for each y. So x = 2 and y = 6 is at <code>SETXY 2 * :sx 6 * :sy</code>, which is <code>[50 60]</code>.</p><!--term-->"
                 "<p>The procedure <code>AXES</code> is made for you. Its tick marks are one step of x apart.</p>",
         "image": img("logo2-axes-scale.svg", "Axes with tick marks one step of x apart, 25 screen steps. The point x = 2, y = 6 is plotted with dashed lines to each axis. On the screen it is at SETXY 2 times sx and 6 times sy, which is 50 and 60. The scale factors sx is 25 and sy is 10."),
         "code": AXES + SPOT + SCALES + ["AXES", "SETPC red", "PU SETXY 2 * :sx 6 * :sy PD SPOT", "PU SETXY -3 * :sx 4 * :sy PD SPOT"],
         "after": "<ul><li>Try it. Two red dots: the first is 2 across and 6 up, and the second is 3 to the left and 4 up.</li><li>The ticks on the x axis show each step of x. Each is 25 screen steps apart.</li></ul>",
         "terms": [{"word": "Axes", "say": "The two number lines of a graph: x goes across and y goes up.", "eg": "SETXY :x * :sx :y * :sy", "mark": ":x"},
                   {"word": "Graph", "say": "A picture of a rule that shows how y changes when x changes.", "eg": "MAKE \"y 2 * :x", "mark": "2 * :x"},
                   {"word": "Plot", "say": "To mark a point at its place on a graph.", "eg": "SETXY 2 * :sx 6 * :sy", "mark": "2 * :sx 6 * :sy"}],
         "cheat": [{"code": "SETXY :x * :sx :y * :sy", "say": "Plot the point (x, y) with scale factors."}]},
        {"type": "learn", "title": "A rule gives y",
         "html": "<p>A rule says how to work out y from x. The rule <code>y = 2x</code> means y is double x. A <strong>table of values</strong> lists some pairs of x and y. <code>FOR</code> and <code>MAKE</code> can make the table for you.</p>"
                 "<p>In Logo, the rule becomes one line: <code>MAKE \"y 2 * :x</code>. Change that line and you change the graph.</p>",
         "image": img("logo2-graph-table.svg", "A table of values for the rule y = 2x. When x is -2, y is -4. When x is -1, y is -2. When x is 0, y is 0. When x is 1, y is 2. When x is 2, y is 4, when x is 3, y is 6 and when x is 4, y is 8."),
         "code": ["FOR [x -2 4 1] [MAKE \"y 2 * :x PRINT SE :x :y]"],
         "after": "<ul><li>Try it. Each line of the Output panel is a pair: x, then y. The first is <code>-2 -4</code> and the last is <code>4 8</code>.</li><li>Change the rule to <code>MAKE \"y :x + 3</code> and run it. The table changes.</li></ul>",
         "cheat": [{"code": "MAKE \"y 2 * :x", "say": "The rule y = 2x."}]},
        {"type": "learn", "title": "Plot a straight line",
         "html": "<p>Now plot every pair as a point, and join the points. The pen must be <strong>up</strong> for the first point and <strong>down</strong> after that:</p>"
                 "<ul><li>Put <code>PU</code> before the loop.</li><li>Work out <code>:y</code> with <code>MAKE</code>.</li><li><code>SETXY :x * :sx :y * :sy</code> moves the turtle, and <code>PD</code> puts the pen down for the next point.</li></ul>"
                 "<p>The loop counts x from -4 to 4 in steps of 0.5, so the points are close together.</p>",
         "image": img("logo2-graph-2x.svg", "The graph of y = 2x on axes. The line goes up to the right through home. For every step across it goes up two steps. At x = 4 the line is at y = 8. Points are marked at x = -4, -2, 0, 2 and 4."),
         "code": AXES + SCALES + ["AXES", "SETPC blue", "PU", "FOR [x -4 4 0.5] [MAKE \"y 2 * :x SETXY :x * :sx :y * :sy PD]"],
         "after": "<ul><li>Try it. A blue straight line goes up through home.</li><li>For every 1 step across, it goes up 2 steps.</li><li>The line is straight because the rule <code>y = 2x</code> adds the same amount each time.</li></ul>",
         "cheat": [{"code": "PU FOR [x -4 4 0.5] [ ... PD]", "say": "Pen up for the first point, then down."}]},
        {"type": "learn", "title": "Plot a curve",
         "html": "<p>Change the rule and you get a different graph. For <code>y = x * x</code>, y is x multiplied by itself. When x is 3, y is 9. When x is -3, y is also 9, because a negative number times a negative number is positive.</p>"
                 "<p>The red curve is a U shape. It is the same on both sides of the y axis, so it is <strong>symmetrical</strong>.</p>",
         "image": img("logo2-graph-xsquared.svg", "The graph of y = x * x as a red U-shaped curve with the blue line y = 2x. The curve is lowest at home. At x = 4 it reaches y = 16. At x = -4 it also reaches y = 16. The curve and the line cross twice, at home and at x = 2, y = 4."),
         "code": AXES + SCALES + ["AXES", "SETPC blue", "PU", "FOR [x -4 4 0.5] [MAKE \"y 2 * :x SETXY :x * :sx :y * :sy PD]", "SETPC red", "PU", "FOR [x -4 4 0.5] [MAKE \"y :x * :x SETXY :x * :sx :y * :sy PD]"],
         "after": "<ul><li>Try it. The red curve is a U shape, and it crosses the blue line twice.</li><li>The two graphs meet at home and at x = 2, y = 4, because 2 * 2 and 2 * 2 are both 4.</li></ul>",
         "remember": ["A <strong>graph</strong> draws the rule that links x and y on <strong>axes</strong>.", "Multiply by scale factors to <strong>plot</strong> a point: <code>SETXY :x * :sx :y * :sy</code>.", "Put <code>PU</code> before the loop, and <code>PD</code> after the first <code>SETXY</code>.", "A new rule gives a new graph: change only the <code>MAKE \"y</code> line."],
         "cheat": [{"code": "MAKE \"y :x * :x", "say": "The rule y = x * x."}]},
        {"type": "quiz", "ask": "In the rule y = 2x, what is y when x is 4?", "options": ["8", "6", "2", "16"], "answer": 0,
         "explain": "y is double x. Double 4 is 8."},
        {"type": "quiz", "ask": "In the rule y = x * x, what is y when x is -3?", "options": ["9", "-9", "6", "-6"], "answer": 0,
         "explain": "-3 times -3 is 9, because a negative number times a negative number is positive."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["FOR [x 1 3 1] [PRINT :x * :x]"],
         "options": ["1, 4, 9", "1, 2, 3", "2, 4, 6", "1, 3, 9"], "answer": 0,
         "explain": "The loop counts x as 1, 2 and 3. Each number is multiplied by itself: 1, 4 and 9."},
        {"type": "quiz", "ask": "The graph of y = 2x is a straight line.", "options": ["True", "False"], "answer": 0,
         "explain": "True. Each time x goes up by 1, y goes up by 2, so all the points lie on one straight line."},
        {"type": "quiz", "ask": "Why does the code use SETXY :x * :sx :y * :sy instead of SETXY :x :y?", "options": ["The scale factors make the graph big enough to see", "They change the rule", "They make the pen thicker", "They count the points"], "answer": 0,
         "explain": "Without the scale factors, x and y are only a few steps long, so the whole graph would be tiny."},
        {"type": "fill", "ask": "Finish the rule so it plots the curve y = x * x.",
         "code": ["MAKE \"sx 25", "MAKE \"sy 10", "PU", "FOR [x -4 4 1] [MAKE \"y :x [[*]] :x SETXY :x * :sx :y * :sy PD]"], "extra": ["+", "-"],
         "explain": "The rule x * x multiplies x by itself. Then SETXY plots the point with the two scale factors."},
        {"type": "code", "title": "Spot the bug: a tiny graph",
         "html": "<p>This program should plot the line <code>y = 2x</code> big enough to see on the axes. But the line is tiny.</p>"
                 "<p>Press ▶ Run, look at the drawing, then fix the bug.</p>",
         "starter": AXES + SCALES + ["AXES", "SETPC blue", "PU", "FOR [x -4 4 0.5] [MAKE \"y 2 * :x SETXY :x :y PD]"],
         "hint": "SETXY :x :y plots only a few steps. Multiply by the scale factors: SETXY :x * :sx :y * :sy.",
         "checks": [VALID, ends(100, 80, "The line ends at x = 4, y = 8 on the screen, which is [100 80]", "The last point should be at [100 80]. Use the scale factors."),
                    has(r":x\s*\*\s*:sx", "Scales x with :sx", "Write :x * :sx for the x position."), has(r":y\s*\*\s*:sy", "Scales y with :sy", "Write :y * :sy for the y position.")],
         "solution": AXES + SCALES + ["AXES", "SETPC blue", "PU", "FOR [x -4 4 0.5] [MAKE \"y 2 * :x SETXY :x * :sx :y * :sy PD]"]},
        task({"type": "code", "title": "Your turn: y = x + 3",
              "html": "<p>Plot the graph of the rule <code>y = x + 3</code> in green. <code>AXES</code> and the scale factors are made for you.</p>"
                      "<p>Use the same loop as the line <code>y = 2x</code>. Only the rule changes.</p>",
              "starter": AXES + SCALES + ["AXES", "SETPC green", "; PU", "; FOR x from -4 to 4 in steps of 0.5: work out y, then SETXY and PD"],
              "trace": AXES + SCALES + ["AXES", "PU SETXY -100 -10 PD", "SETXY 100 70"],
              "hint": "PU, then FOR [x -4 4 0.5] [MAKE \"y :x + 3 SETXY :x * :sx :y * :sy PD].",
              "checks": [VALID, shape("Plots the line y = x + 3", "The line should go from x = -4, y = -1 up to x = 4, y = 7. Check your rule."), loop("FOR", "Uses a FOR loop", "Use FOR [x -4 4 0.5] [ ... ]."),
                         has(r"MAKE\s+\"y\s+(:x\s*\+\s*3|3\s*\+\s*:x)\b", "Uses the rule y = x + 3", "Write the rule as MAKE \"y :x + 3."), ends(100, 70, "Ends at [100 70]", "The last point should be x = 4, y = 7, which is [100 70] on the screen.")],
              "solution": AXES + SCALES + ["AXES", "SETPC green", "PU", "FOR [x -4 4 0.5] [MAKE \"y :x + 3 SETXY :x * :sx :y * :sy PD]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 5: MOD
L5 = {
    "id": "mod-patterns",
    "title": "MOD: Patterns That Repeat",
    "summary": "Use MOD to find what is left over, pick every third tile, and make colours go round and round a list.",
    "steps": [
        {"type": "learn", "title": "MOD: what is left over?",
         "html": "<p>Share 17 sweets into groups of 5. You can make 3 full groups, and 2 sweets are left over. <code>MOD</code> gives the number left over, called the <strong>remainder</strong>: <code>MOD 17 5</code> is 2.</p><!--term-->"
                 "<p>If the number shares exactly, nothing is left: <code>MOD 20 5</code> is 0. The numbers 5, 10, 15 and 20 are <strong>multiples</strong> of 5, and MOD gives 0 for every multiple.</p><!--term-->"
                 + grownup("<p>Python writes the remainder as <code>17 % 5</code>. In Cambridge pseudocode it is <code>MOD(17, 5)</code>, and <code>DIV(17, 5)</code> gives the 3 whole groups. In Logo, <code>REMAINDER</code> is another name for <code>MOD</code>.</p>"),
         "image": img("logo2-mod-jumps.svg", "A number line from 0 to 17 with jumps of 5 landing on 5, 10 and 15. There are 3 jumps, and 2 steps are left over to reach 17. MOD 17 5 is the leftover, 2."),
         "code": ["PRINT MOD 17 5", "PRINT MOD 20 5", "PRINT MOD 3 5", "PRINT REMAINDER 17 5"],
         "after": "<ul><li>Try it. The Output panel shows <code>2</code>, <code>0</code>, <code>3</code> and <code>2</code>.</li><li>5 does not fit into 3 at all, so all 3 are left over: <code>MOD 3 5</code> is 3.</li><li><code>REMAINDER</code> does the same job as <code>MOD</code>.</li></ul>",
         "terms": [{"word": "MOD", "say": "Gives the remainder left over after dividing. REMAINDER does the same job.", "eg": "PRINT MOD 17 5", "mark": "MOD 17 5"},
                   {"word": "Multiple", "say": "A number in a times table. MOD gives 0 for a multiple.", "eg": "5 10 15 20", "mark": "15"}],
         "cheat": [{"code": "MOD 17 5", "say": "The remainder: 2."}, {"code": "MOD :n 2 = 0", "say": "True when :n is even."}]},
        {"type": "learn", "title": "Every third tile",
         "html": "<p>MOD is great for patterns. <code>MOD :n 3</code> counts 1, 2, 0, 1, 2, 0 ... again and again. It is 0 on every third number: 3, 6, 9. So <code>IFELSE MOD :n 3 = 0</code> picks every third tile.</p>"
                 "<p><code>TILE</code> draws one filled square. The loop moves right after each tile.</p>",
         "image": img("logo2-mod-cycle.svg", "A row of nine tiles numbered 1 to 9. Under each tile is the value of MOD n 3: 1, 2, 0, 1, 2, 0, 1, 2, 0. The tiles where MOD is 0, which are tiles 3, 6 and 9, are red. The other tiles are blue."),
         "code": TILE + ["PU SETXY -160 0 PD", "FOR [n 1 9 1] [IFELSE MOD :n 3 = 0 [SETPC red] [SETPC blue] TILE " + NEXT36 + "]"],
         "after": "<ul><li>Try it. Nine tiles: two blue, one red, two blue, one red, and so on. Every third tile is red.</li><li>Change the <code>3</code> to <code>2</code>. Now every second tile is red.</li><li>Change <code>= 0</code> to <code>= 1</code>. Which tiles are red now?</li></ul>",
         "cheat": [{"code": "IFELSE MOD :n 3 = 0 [SETPC red] [SETPC blue]", "say": "Every third one is red."}]},
        {"type": "learn", "title": "Round and round a list",
         "html": "<p>MOD can also make a list go round and round. <code>MOD :n 3</code> is always 0, 1 or 2. So <code>1 + MOD :n 3</code> is always 1, 2 or 3, which are exactly the item numbers of a list with three items.</p>"
                 "<p>Count <code>n</code> from 0, and the colours repeat: red, green, blue, red, green, blue ... Work the pick out first with <code>MAKE</code>, because a sum cannot go straight inside <code>ITEM</code>.</p>",
         "image": img("logo2-mod-list-cycle.svg", "The list colours holds red, green and blue as items 1, 2 and 3. For n = 0 to 8, the pick 1 + MOD n 3 goes 1, 2, 3, 1, 2, 3, 1, 2, 3, so the colours go red, green, blue, red, green, blue, red, green, blue."),
         "code": TILE + ["MAKE \"colours [red green blue]", "PU SETXY -160 0 PD", "FOR [n 0 8 1] [MAKE \"pick 1 + MOD :n 3 SETPC ITEM :pick :colours TILE " + NEXT36 + "]"],
         "after": "<ul><li>Try it. The colours repeat three times.</li><li>Add <code>orange</code> to the list, and change the <code>3</code> to <code>4</code>. Now four colours go round.</li><li>For a list of any length, write <code>MOD :n COUNT :colours</code>. Then you never need to change the number.</li></ul>",
         "remember": ["<code>MOD a b</code> gives the <strong>remainder</strong>: what is left after dividing.", "<code>MOD :n 2 = 0</code> is true for even numbers. <code>MOD :n 3 = 0</code> is true for every third number.", "<code>1 + MOD :n 3</code> counts 1, 2, 3, 1, 2, 3 ... so it can pick items from a list round and round.", "Work a sum out with <code>MAKE</code> before you use it inside <code>ITEM</code>."],
         "cheat": [{"code": "MAKE \"pick 1 + MOD :n 3", "say": "An item number that goes 1, 2, 3, 1, 2, 3 ..."}]},
        {"type": "quiz", "ask": "What does MOD 14 4 give?", "options": ["2", "3", "4", "0"], "answer": 0,
         "explain": "4 goes into 14 three times (12), and 2 is left over."},
        {"type": "quiz", "ask": "Which test is true when :n is an even number?", "options": ["MOD :n 2 = 0", "MOD :n 2 = 1", "MOD :n 3 = 0", "MOD 2 :n = 0"], "answer": 0,
         "explain": "Even numbers share exactly into groups of 2, so nothing is left over. The remainder is 0."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["FOR [n 1 6 1] [PRINT MOD :n 3]"],
         "options": ["1, 2, 0, 1, 2, 0", "0, 1, 2, 0, 1, 2", "1, 2, 3, 1, 2, 3", "3, 6"], "answer": 0,
         "explain": "MOD :n 3 counts 1, 2, 0 and then starts again: 1, 2, 0, 1, 2, 0."},
        {"type": "quiz", "ask": "MOD 7 10 gives 0.", "options": ["True", "False"], "answer": 1,
         "explain": "False. 10 does not fit into 7 at all, so all 7 are left over. MOD 7 10 is 7."},
        {"type": "quiz", "ask": "For n = 0, 1, 2, 3, what does 1 + MOD :n 3 give?", "options": ["1, 2, 3, 1", "0, 1, 2, 0", "1, 2, 3, 4", "1, 1, 1, 1"], "answer": 0,
         "explain": "MOD :n 3 gives 0, 1, 2, 0. Adding 1 makes 1, 2, 3, 1, which are always valid item numbers for a list of three."},
        {"type": "fill", "ask": "Finish the code. It should print red for every 4th number, and blue for the others.",
         "code": ["FOR [n 1 8 1] [IFELSE MOD :n [[4]] = [[0]] [PRINT [red]] [PRINT [blue]]]"], "extra": ["2", "1"],
         "explain": "MOD :n 4 is 0 when n is 4 or 8. The first number is the number to divide by, and the second is the remainder to look for."},
        {"type": "code", "title": "Spot the bug: the wrong tiles",
         "html": "<p>Every third tile should be red: tiles <strong>3, 6 and 9</strong>. The program prints the number of each red tile. But the wrong tiles are red.</p>"
                 "<p>Press ▶ Run, read the numbers in the Output panel, then fix the bug.</p>",
         "starter": TILE + ["PU SETXY -160 0 PD", "FOR [n 1 9 1] [IFELSE MOD :n 3 = 1 [SETPC red PRINT :n] [SETPC blue] TILE " + NEXT36 + "]"],
         "hint": "MOD :n 3 is 1 for tiles 1, 4 and 7. It is 0 for tiles 3, 6 and 9.",
         "checks": [VALID, out(["3", "6", "9"], "Prints 3, 6 and 9", "The red tiles should be 3, 6 and 9. The Output panel should show those numbers."),
                    {"type": "fills", "min": 9, "label": "Fills all nine tiles", "fail": "All nine tiles should be filled."}],
         "solution": TILE + ["PU SETXY -160 0 PD", "FOR [n 1 9 1] [IFELSE MOD :n 3 = 0 [SETPC red PRINT :n] [SETPC blue] TILE " + NEXT36 + "]"]},
        task({"type": "code", "title": "Your turn: four colours in turn",
              "html": "<p>Draw <strong>8</strong> tiles. Their colours go round the list <code>[red orange green blue]</code>: red, orange, green, blue, red, orange, green, blue.</p>"
                      "<ol><li>Count <code>n</code> from 0 to 7.</li><li>Work out <code>:pick</code> as <code>1 + MOD :n 4</code>.</li><li>Set the pen colour with <code>ITEM :pick :colours</code> and print it.</li><li>Draw the tile and move 36 to the right.</li></ol>"
                      "<p><code>TILE</code> is made for you.</p>",
              "starter": TILE + ["MAKE \"colours [red orange green blue]", "PU SETXY -144 0 PD", "; FOR n from 0 to 7", "; pick, SETPC, PRINT the colour, TILE, move right"],
              "hint": "FOR [n 0 7 1] [MAKE \"pick 1 + MOD :n 4 SETPC ITEM :pick :colours PRINT ITEM :pick :colours TILE PU RT 90 FD 36 LT 90 PD].",
              "checks": [VALID, out(["red", "orange", "green", "blue", "red", "orange", "green", "blue"], "Prints the colours red orange green blue twice", "The colours should go round twice: red, orange, green, blue, red, orange, green, blue."),
                         loop("FOR", "Uses a FOR loop", "Use FOR [n 0 7 1] [ ... ]."), has(r"\bMOD\b", "Uses MOD", "Use MOD :n 4 to make the item number go round."),
                         {"type": "fills", "min": 8, "label": "Fills eight tiles", "fail": "Draw eight tiles with TILE."}, cols(4, "Uses four different colours", "Each tile takes its colour from the list.", fills=True)],
              "solution": TILE + ["MAKE \"colours [red orange green blue]", "PU SETXY -144 0 PD", "FOR [n 0 7 1] [MAKE \"pick 1 + MOD :n 4 SETPC ITEM :pick :colours PRINT ITEM :pick :colours TILE " + NEXT36 + "]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 6: quiz and Clock project
FACE_DOTS = "FOR [h 1 12 1] [MAKE \"a :h * 30 IFELSE MOD :h 3 = 0 [SETPC red] [SETPC black] PU SETXY 90 * SIN :a 90 * COS :a PD SPOT]"
FACE_NUMS = "FOR [h 1 12 1] [MAKE \"a :h * 30 PU SETXY 68 * SIN :a - 6 68 * COS :a - 6 PD LABEL :h]"
HAND = ["TO HAND :angle :len :size", "  SETPENSIZE :size", "  SETH :angle", "  FD :len", "  BK :len", "  SETPENSIZE 1", "END"]
FACE_PROC = ["TO FACE", "  " + FACE_DOTS, "  SETPC black", "  " + FACE_NUMS, "  PU HOME PD", "END"]
ASK = ["PRINT [What hour is it?]", "MAKE \"hour READWORD", "PRINT [How many minutes?]", "MAKE \"minute READWORD", "CLOCK :hour :minute"]


def ref_clock(h, m):
    """Reference drawing for the time h:m: the twelve dots the turtle way, then the hands at their angles."""
    return SPOT + ["REPEAT 12 [PU FD 90 PD SPOT PU BK 90 RT 30]", "PD", "SETH " + f"{h * 30 + m / 2:g}", "FD 45", "BK 45", "SETH " + f"{m * 6:g}", "FD 65", "BK 65"]


def clock_check(h, m):
    return {"type": "with_input", "inputs": [str(h), str(m)], "checks": [shape(code=ref_clock(h, m), label="a", fail="a")],
            "label": f"Draws the right hands for {h}:{m:02d}", "fail": f"Test the program with {h} hours and {m} minutes. The hour hand should point to {h * 30 + m / 2:g} degrees and the minute hand to {m * 6:g} degrees."}


L6 = {
    "id": "section-6-quiz-and-project",
    "title": "Section 6 Quiz and Project: Clock",
    "summary": "Check what you know about DISTANCE and TOWARDS, SIN and COS, polygons, graphs and MOD. Then draw a clock face and make the hands show any time you type.",
    "steps": [
        {"type": "quiz", "ask": "From home, what does DISTANCE [0 70] give?", "options": ["70", "0", "7", "180"], "answer": 0,
         "explain": "The place [0 70] is straight above home, so it is 70 steps away."},
        {"type": "quiz", "ask": "Which command moves the turtle to the point at angle :a on a circle of radius :r?", "options": ["SETXY :r * SIN :a :r * COS :a", "SETXY :r * COS :a :r * SIN :a", "SETXY :a :r", "FD :r * :a"], "answer": 0,
         "explain": "In Logo, x uses SIN and y uses COS, and both are multiplied by the radius."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"a 270", "PRINT 60 * SIN :a", "PRINT 60 * COS :a"],
         "options": ["-60 then 0", "0 then -60", "60 then 0", "0 then 60"], "answer": 0,
         "explain": "At 270 degrees the point is to the left of the centre. SIN 270 is -1 and COS 270 is 0, so x is -60 and y is 0."},
        {"type": "quiz", "ask": "POLY 8 100 draws an octagon on a circle. At what angle is the 3rd corner?", "options": ["135", "120", "45", "90"], "answer": 0,
         "explain": "The angle is REPCOUNT * 360 / 8. On pass 3 that is 3 * 360 / 8 = 135."},
        {"type": "quiz", "ask": "In the rule y = x * x, what is y when x is -5?", "options": ["25", "-25", "10", "-10"], "answer": 0,
         "explain": "-5 times -5 is 25. A negative number times a negative number is positive."},
        {"type": "quiz", "ask": "MOD 20 6 is 3.", "options": ["True", "False"], "answer": 1,
         "explain": "False. 6 goes into 20 three times (18), but MOD gives what is left over, which is 2. The 3 is how many times it fits."},
        {"type": "fill", "ask": "Finish the code. The minute hand turns 6 degrees for each minute. At 20 minutes it points to 120 degrees.",
         "code": ["MAKE \"m 20", "SETH :m * [[6]]", "PRINT HEADING"], "extra": ["12", "30"],
         "explain": "A full turn is 360 degrees and there are 60 minutes, so each minute is 360 / 60 = 6 degrees. 20 * 6 = 120."},
        {"type": "fill", "ask": "Finish the code. The hour hand turns 30 degrees for each hour, plus half a degree for each minute.",
         "code": ["MAKE \"h 4", "MAKE \"m 20", "SETH :h * [[30]] + :m / [[2]]", "PRINT HEADING"], "extra": ["6", "12"],
         "explain": "360 / 12 hours = 30 degrees for each hour. In one hour the hour hand moves 30 degrees, which is half a degree for each of the 60 minutes, so add minutes / 2. At 4:20 the hour hand is at 130 degrees."},
        {"type": "learn", "title": "Plan the clock",
         "html": "<p>Now for a project: a <strong>clock</strong> that shows any time you type. This is a big program, so <strong>break it into four small jobs</strong> and do them one at a time:</p>"
                 "<ol><li>Twelve dots on a circle, found with <code>SIN</code> and <code>COS</code>. The dots at 3, 6, 9 and 12 are red, found with <code>MOD</code>.</li><li>The hour numbers 1 to 12, written with <code>LABEL</code>.</li><li>A procedure <code>HAND</code> that draws one hand.</li><li>A procedure <code>CLOCK :hour :minute</code> that works out the two angles and draws the hands.</li></ol>"
                 "<p>You will do jobs 1 and 2 in part 1, and jobs 3 and 4 in part 2. <code>SPOT</code> is made for you.</p>",
         "image": img("logo2-clock-plan.svg", "A plan for the clock in four boxes with arrows. 1 Dots: FOR, SIN, COS and MOD for the red dots. 2 Numbers: LABEL. 3 HAND: one procedure that draws a hand. 4 CLOCK: works out the angles from the hour and minute, then draws two hands. Four small jobs, one at a time."),
         "cheat": [{"code": "TO CLOCK :hour :minute", "say": "A procedure that draws the clock for any time."}]},
        {"type": "learn", "title": "Where do the hands point?",
         "html": "<p>The hands use headings, just like <code>SETH</code>. Straight up (12 o'clock) is 0 degrees.</p>"
                 "<ul><li><strong>Minute hand:</strong> a full turn is 360 degrees and there are 60 minutes, so it turns <strong>6 degrees</strong> for each minute. The angle is <code>:minute * 6</code>.</li>"
                 "<li><strong>Hour hand:</strong> there are 12 hours, so it turns <strong>30 degrees</strong> for each hour. It also creeps on as the minutes pass, half a degree each minute. The angle is <code>:hour * 30 + :minute / 2</code>.</li></ul>"
                 "<p>At 4:20 the minute hand is at 20 * 6 = 120 degrees and the hour hand is at 4 * 30 + 20 / 2 = 130 degrees. A 24-hour time such as 16:20 gives 16 * 30 + 10 = 490, and <code>SETH</code> wraps that round to 130, so it works too.</p>",
         "image": img("logo2-clock-angles.svg", "A clock face showing 4:20. The minute hand points to 120 degrees because 20 minutes times 6 is 120. The hour hand points to 130 degrees because 4 hours times 30 is 120, plus 20 minutes divided by 2 is 10. A table lists the rules: minute hand is minute times 6, hour hand is hour times 30 plus minute divided by 2."),
         "cheat": [{"code": "SETH :minute * 6", "say": "Point the minute hand."}, {"code": "SETH :hour * 30 + :minute / 2", "say": "Point the hour hand."}]},
        {"type": "code", "project": True, "title": "Project part 1: the clock face",
         "html": "<p>Make the clock face. <code>SPOT</code> is made for you.</p>"
                 "<ol><li>Use <code>FOR [h 1 12 1]</code> to make 12 dots on a circle of radius 90. Work out the angle with <code>MAKE \"a :h * 30</code>. Use <code>IFELSE MOD :h 3 = 0</code> to make the dots at 3, 6, 9 and 12 red, and the others black.</li>"
                 "<li>Use <code>SETPC black</code>, then a second <code>FOR [h 1 12 1]</code> to write each hour number with <code>LABEL :h</code> on a circle of radius 68. Move 6 left and 6 down so the number is centred: <code>SETXY 68 * SIN :a - 6 68 * COS :a - 6</code>.</li>"
                 "<li>Finish with <code>PU HOME PD</code>.</li></ol>",
         "starter": SPOT + ["; Job 1: twelve dots, red at 3, 6, 9 and 12", "; Job 2: the hour numbers 1 to 12", "PU HOME PD"],
         "trace": SPOT + ["REPEAT 12 [PU FD 90 PD SPOT PU BK 90 RT 30]"],
         "hint": "FOR [h 1 12 1] [MAKE \"a :h * 30 IFELSE MOD :h 3 = 0 [SETPC red] [SETPC black] PU SETXY 90 * SIN :a 90 * COS :a PD SPOT]. Then SETPC black and FOR [h 1 12 1] [MAKE \"a :h * 30 PU SETXY 68 * SIN :a - 6 68 * COS :a - 6 PD LABEL :h].",
         "checks": [VALID, shape("Draws twelve dots round a circle of radius 90", "You need twelve dots, 90 from the centre, one at the top."), loop("FOR", "Uses FOR", "Use FOR [h 1 12 1] [ ... ] to go round the clock."),
                    has(r"(?=[\s\S]*\bSIN\b)(?=[\s\S]*\bCOS\b)", "Uses SIN and COS", "Find each place with SETXY 90 * SIN :a 90 * COS :a."), has(r"\bMOD\b", "Uses MOD for the red dots", "Use IFELSE MOD :h 3 = 0 to pick the dots at 3, 6, 9 and 12."),
                    {"type": "colours", "colour": "red", "label": "Uses red for some dots", "fail": "The dots at 3, 6, 9 and 12 should be red."},
                    {"type": "label", "text": "12", "label": "Writes the number 12", "fail": "Write the hour numbers with LABEL :h. The 12 is at the top."},
                    {"type": "label", "text": "6", "label": "Writes the number 6", "fail": "Write the hour numbers 1 to 12 with LABEL :h."}],
         "solution": SPOT + [FACE_DOTS, "SETPC black", FACE_NUMS, "PU HOME PD"]},
        {"type": "code", "project": True, "title": "Project part 2: show any time",
         "html": "<p>Now add the hands. The face from part 1 is a procedure called <code>FACE</code>, and <code>HAND</code> draws one hand. The program asks for the hour and the minutes, and calls <code>CLOCK</code>. Write the inside of <code>CLOCK</code>:</p>"
                 "<ol><li>Call <code>FACE</code>.</li><li>Work out <code>:hourangle</code> as <code>:hour * 30 + :minute / 2</code> and <code>:minuteangle</code> as <code>:minute * 6</code>.</li>"
                 "<li>Draw the hour hand: <code>HAND :hourangle 45 6</code> (length 45, thick).</li><li>Draw the minute hand: <code>HAND :minuteangle 65 3</code> (length 65, thinner).</li></ol>"
                 "<p>Press ▶ Run and type an hour, then the minutes. Submit tries several times, such as 4:20 and 9:45.</p>",
         "starter": SPOT + FACE_PROC + HAND + ["TO CLOCK :hour :minute", "  FACE", "  ; Work out :hourangle and :minuteangle with MAKE", "  ; HAND for the hour hand", "  ; HAND for the minute hand", "END"] + ASK,
         "inputs": ["4", "20"],
         "hint": "Inside CLOCK: FACE, MAKE \"hourangle :hour * 30 + :minute / 2, MAKE \"minuteangle :minute * 6, HAND :hourangle 45 6, HAND :minuteangle 65 3.",
         "checks": [VALID, {"type": "proc", "name": "CLOCK", "inputs": 2, "used": True, "label": "CLOCK has two inputs and is used", "fail": "Write TO CLOCK :hour :minute ... END and call it with CLOCK :hour :minute."},
                    shape("Draws the right hands for 4:20", "For 4:20 the hour hand points to 130 degrees (length 45) and the minute hand to 120 degrees (length 65).", code=ref_clock(4, 20)),
                    clock_check(9, 45), clock_check(1, 5), clock_check(11, 55),
                    has(r"\bREADWORD\b|\bRW\b", "Reads the time with READWORD", "Keep the lines that read the hour and the minutes with READWORD.")],
         "solution": SPOT + FACE_PROC + HAND + ["TO CLOCK :hour :minute", "  FACE", "  MAKE \"hourangle :hour * 30 + :minute / 2", "  MAKE \"minuteangle :minute * 6", "  HAND :hourangle 45 6", "  HAND :minuteangle 65 3", "END"] + ASK},
        {"type": "learn", "title": "Well done, programmer!",
         "image": img("logo2-clock-finished.svg", "The finished clock face with twelve dots, red at 3, 6, 9 and 12, and two hands showing 10:10. The thick blue hour hand points just past 10 and the thinner red minute hand points at 2."),
         "html": "<p>You built a clock that works for any time:</p>"
                 "<ul><li>You used <strong>POS</strong>, <strong>DISTANCE</strong> and <strong>TOWARDS</strong> to find places and walk straight to them.</li>"
                 "<li>You used <strong>SIN</strong> and <strong>COS</strong> to place points on a circle, and to draw polygons of any size.</li>"
                 "<li>You plotted <strong>graphs</strong> of rules like y = 2x and y = x * x, and used <strong>MOD</strong> to make patterns that repeat.</li></ul>"
                 "<p>Want more? Add a red second hand with <code>:second * 6</code>. Or add a tick for every minute: 60 small dots, 6 degrees apart. In Section 7 you will meet <strong>recursion</strong>: procedures that use themselves to draw fractals.</p>"},
    ],
}

data = {"lessons": [L1, L2, L3, L4, L5, L6]}
for lesson in data["lessons"]:
    for s in lesson["steps"]:
        s.pop("html_after", None)
(ROOT / "section-6.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote section-6.json:", sum(len(l["steps"]) for l in data["lessons"]), "steps")
