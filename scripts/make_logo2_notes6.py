# Source of content/logo-course-2/notes-6.json. Edit the JSON directly for small changes.
"""Writes content/logo-course-2/notes-6.json: the Section 6 notes page of Logo Intermediate (Turtle Geometry and Maths).
One concept per lesson (the sixth is the clock project): what it is, key words, step by step, diagrams, a worked example (Try it),
common mistakes and practice tasks (Easy, Medium, Challenge) with starter code and a hidden solution. Reading level about 11 to 12 years."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content" / "logo-course-2"


def img(name, alt, caption=None):
    d = {"src": f"logo-course-2/{name}", "alt": alt}
    if caption:
        d["caption"] = caption
    return d


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


SPOT = ["TO SPOT", "  SETPENSIZE 10", "  FD 1", "  BK 1", "  SETPENSIZE 1", "END"]
TILE = ["TO TILE", "  REPEAT 4 [FD 30 RT 90]", "  PU RT 45 FD 15 LT 45 PD", "  FILL", "  PU RT 45 BK 15 LT 45 PD", "END"]
POLY = ["TO POLY :n :r", "  LOCAL \"a", "  PU SETXY 0 :r PD", "  REPEAT :n [MAKE \"a REPCOUNT * 360 / :n SETXY :r * SIN :a :r * COS :a]", "END"]
AXES = ["TO AXES", "  PU SETXY -150 0 PD SETXY 150 0", "  PU SETXY 0 -150 PD SETXY 0 150", "  FOR [x -4 4 1] [PU SETXY :x * 25 0 PD SETH 0 FD 5 BK 10 FD 5]", "  PU HOME PD", "END", "MAKE \"sx 25", "MAKE \"sy 10"]
NEXT36 = "PU RT 90 FD 36 LT 90 PD"
HAND = ["TO HAND :angle :len :size", "  SETPENSIZE :size", "  SETH :angle", "  FD :len", "  BK :len", "  SETPENSIZE 1", "END"]

notes = {
    "title": "Section 6 Notes: Turtle Geometry and Maths",
    "summary": "Detailed notes for Section 6 of Logo Intermediate: POS, DISTANCE and TOWARDS, SIN and COS for points on a circle, polygons on a circle, plotting graphs with scale factors, MOD for repeating patterns, and the angles of the hands on a clock, with diagrams, worked examples, common mistakes and practice tasks.",
    "concepts": [
        {
            "id": "pos-distance-towards", "lesson": "pos-distance-towards", "title": "POS, DISTANCE and TOWARDS",
            "intro": "<p>The turtle always stands at a place. <code>POS</code> tells you where it is. <code>DISTANCE</code> and <code>TOWARDS</code> tell you how far away another place is and which way to face to reach it. A place is a list of two numbers, <code>[x y]</code>.</p>",
            "terms": [{"term": "POS", "say": "gives the turtle's place as a list: x first, then y."},
                      {"term": "DISTANCE", "say": "gives how many steps away a place is, in a straight line."},
                      {"term": "TOWARDS", "say": "gives the heading to face a place. Use it with SETH."}],
            "steps": ["Use <code>SHOW POS</code> to see the turtle's place, such as <code>[40 60]</code>.",
                      "Use <code>DISTANCE [x y]</code> to find how far away a place is. The turtle does not move.",
                      "Use <code>SETH TOWARDS [x y]</code> to turn to face the place.",
                      "Use <code>FD DISTANCE [x y]</code> to walk there in a straight line. Both are measured from where the turtle is now."],
            "images": [img("logo2-pos-grid.svg", "The turtle after FD 60, RT 90 and FD 40 stands at 40 across and 60 up. POS gives [40 60]."),
                       img("logo2-distance.svg", "A flag at [30 40] is 50 steps from home, because 30, 40 and 50 are the sides of a right-angled triangle."),
                       img("logo2-towards.svg", "TOWARDS [60 80] gives 36.87 degrees and DISTANCE [60 80] gives 100, so SETH TOWARDS then FD DISTANCE reaches the flag.")],
            "example": {"title": "walk to a flag", "intro": "<p>The turtle finds where the flag is, turns to face it and walks there.</p>",
                        "code": ["PRINT DISTANCE [60 80]", "PRINT TOWARDS [60 80]", "SETH TOWARDS [60 80]", "FD DISTANCE [60 80]", "SHOW POS"],
                        "explain": ["<code>DISTANCE [60 80]</code> gives 100 and <code>TOWARDS [60 80]</code> gives 36.869898. The turtle has not moved yet.", "<code>SETH</code> turns the turtle and <code>FD</code> walks it.", "<code>SHOW POS</code> prints <code>[60 80]</code>: it arrived exactly."]},
            "mistakes": [{"wrong": "SETH DISTANCE [60 80]\nFD TOWARDS [60 80]", "why": "The two are the wrong way round. SETH needs a heading, which TOWARDS gives. FD needs steps, which DISTANCE gives.", "right": "SETH TOWARDS [60 80]\nFD DISTANCE [60 80]"},
                         {"wrong": "PRINT DISTANCE 60 80", "why": "A place must be a list in square brackets, so the two numbers must be together inside [ ].", "right": "PRINT DISTANCE [60 80]"},
                         {"wrong": "SETXY 60 80\nSETH TOWARDS [0 0]\nFD DISTANCE [60 80]", "why": "The turtle is at [60 80] now, so DISTANCE [60 80] is 0. The turtle does not walk home. Use the place you want to reach.", "right": "SETXY 60 80\nSETH TOWARDS [0 0]\nFD DISTANCE [0 0]"}],
            "practice": [
                {"level": "Easy", "title": "Where am I?", "task": "<p>Move the turtle <code>FD 30</code>, then <code>RT 90</code>, then <code>FD 50</code>. Show its place with <code>SHOW POS</code>. You should see <code>[50 30]</code>.</p>",
                 "starter": ["FD 30", "RT 90", "FD 50", "; SHOW POS"], "solution": ["FD 30", "RT 90", "FD 50", "SHOW POS"],
                 "explain": pts("After <code>FD 30</code> the turtle is 30 up. After turning right and going 50, it is 50 across.", "<code>POS</code> gives x first, so the answer is <code>[50 30]</code>.")},
                {"level": "Medium", "title": "Straight to the flag", "task": "<p>Use <code>SETH TOWARDS</code> and <code>FD DISTANCE</code> to walk to <code>[-50 50]</code>.</p>",
                 "starter": ["; face the flag", "; walk to it"], "solution": ["SETH TOWARDS [-50 50]", "FD DISTANCE [-50 50]"],
                 "explain": pts("<code>TOWARDS [-50 50]</code> gives 315 degrees, which is up and to the left.", "<code>DISTANCE [-50 50]</code> is about 70.7 steps.")},
                {"level": "Challenge", "title": "A zig-zag", "task": "<p>Visit <code>[40 40]</code>, then <code>[-40 40]</code>, then <code>[40 -40]</code>. Walk in straight lines with <code>TOWARDS</code> and <code>DISTANCE</code>.</p>",
                 "starter": ["; visit three places in turn"], "solution": ["SETH TOWARDS [40 40]", "FD DISTANCE [40 40]", "SETH TOWARDS [-40 40]", "FD DISTANCE [-40 40]", "SETH TOWARDS [40 -40]", "FD DISTANCE [40 -40]"],
                 "explain": pts("Each leg is measured from where the turtle is now, so each place is the next flag.", "The pattern is the same three times: turn, then walk.")}]
        },
        {
            "id": "sin-and-cos", "lesson": "sin-and-cos", "title": "SIN and COS: Points Round a Circle",
            "intro": "<p>The point at an angle on a circle can be found with <code>SIN</code> and <code>COS</code>. In Logo the angle is a heading, so 0 is straight up and 90 is to the right. Multiply by the <strong>radius</strong> to choose the size of the circle.</p>",
            "terms": [{"term": "Radius", "say": "is the distance from the centre of a circle to its edge."},
                      {"term": "SIN and COS", "say": "turn an angle into a number between -1 and 1. They work in degrees."},
                      {"term": "A heading", "say": "is an angle clockwise from the top, as SETH uses."}],
            "steps": ["Choose the radius and the angle.",
                      "Work out x: <code>:r * SIN :a</code>.",
                      "Work out y: <code>:r * COS :a</code>.",
                      "Go there with <code>SETXY :r * SIN :a :r * COS :a</code>. Use <code>PU</code> and <code>PD</code> to jump without drawing.",
                      "Use <code>FOR [a 0 330 30]</code> to go round a clock, with twelve points."],
            "images": [img("logo2-sin-cos-circle.svg", "The point at 30 degrees on a circle of radius 100 is at x = 50 and y = 86.6."),
                       img("logo2-clock-dots.svg", "Twelve dots round a circle, 30 degrees apart. 330 is the last angle.")],
            "example": {"title": "twelve dots round a clock", "intro": "<p>The turtle jumps to twelve places and makes a dot at each.</p>",
                        "code": SPOT + ["FOR [a 0 330 30] [PU SETXY 90 * SIN :a 90 * COS :a PD SPOT]"],
                        "explain": ["<code>SPOT</code> draws a very short line with a fat pen, which makes a dot.", "<code>FOR</code> counts the twelve angles: 0, 30, 60 and on to 330.", "The first dot is at the top, because the angle 0 is straight up."]},
            "mistakes": [{"wrong": "SETXY :r * COS :a :r * SIN :a", "why": "SIN and COS are the wrong way round. The first dot ends on the right instead of at the top.", "right": "SETXY :r * SIN :a :r * COS :a"},
                         {"wrong": "FOR [a 0 360 30] [ ... ]", "why": "The angle 360 is the same place as 0, so the top dot is drawn twice. Stop at 330.", "right": "FOR [a 0 330 30] [ ... ]"},
                         {"wrong": "SETXY SIN :a COS :a", "why": "Without the radius, the numbers are between -1 and 1, so every point is at almost the same place as home.", "right": "SETXY 90 * SIN :a 90 * COS :a"}],
            "practice": [
                {"level": "Easy", "title": "One dot", "task": "<p>Put one dot at 90 degrees on a circle of radius 80. It should be to the right of home.</p>",
                 "starter": SPOT + ["; jump to the point at 90 degrees, then SPOT"], "solution": SPOT + ["PU SETXY 80 * SIN 90 80 * COS 90 PD", "SPOT"],
                 "explain": pts("SIN 90 is 1 and COS 90 is 0, so the point is at x = 80 and y = 0.")},
                {"level": "Medium", "title": "Four dots", "task": "<p>Make four dots on a circle of radius 100, at 0, 90, 180 and 270 degrees.</p>",
                 "starter": SPOT + ["; FOR the four angles"], "solution": SPOT + ["FOR [a 0 270 90] [PU SETXY 100 * SIN :a 100 * COS :a PD SPOT]"],
                 "explain": pts("The angle goes up in steps of 90.", "The dots are at the top, right, bottom and left.")},
                {"level": "Challenge", "title": "Two rings", "task": "<p>Make an outer ring of twelve dots at radius 100 and an inner ring of six dots at radius 50.</p>",
                 "starter": SPOT + ["; outer ring", "; inner ring"], "solution": SPOT + ["FOR [a 0 330 30] [PU SETXY 100 * SIN :a 100 * COS :a PD SPOT]", "FOR [a 0 300 60] [PU SETXY 50 * SIN :a 50 * COS :a PD SPOT]"],
                 "explain": pts("The outer ring steps by 360 / 12 = 30 degrees. The inner ring steps by 360 / 6 = 60 degrees.", "Only the radius and the step change.")}]
        },
        {
            "id": "polygons-in-a-circle", "lesson": "polygons-in-a-circle", "title": "Polygons Inside a Circle",
            "intro": "<p>The corners of a regular polygon sit on a circle, equally spaced. With <code>n</code> corners, they are <code>360 / n</code> degrees apart. SIN and COS find each corner, so one procedure can draw any polygon of any size.</p>",
            "terms": [{"term": "Corner angle", "say": "is the angle round the circle from one corner to the next: 360 divided by the number of corners."},
                      {"term": "REPCOUNT", "say": "gives the number of the pass of REPEAT, counting from 1."}],
            "steps": ["Decide the number of corners <code>:n</code> and the radius <code>:r</code>.",
                      "Move to the top corner with <code>PU SETXY 0 :r PD</code>.",
                      "On each pass of <code>REPEAT :n</code>, work out the angle: <code>MAKE \"a REPCOUNT * 360 / :n</code>.",
                      "Go to that corner with <code>SETXY :r * SIN :a :r * COS :a</code>. The last corner is the top again, so the polygon closes."],
            "images": [img("logo2-polygon-circle.svg", "A hexagon inside a circle, with its corners 60 degrees apart."),
                       img("logo2-poly-loop.svg", "For POLY 5 100, REPCOUNT counts 1 to 5 and the angles are 72, 144, 216, 288 and 360."),
                       img("logo2-poly-nested.svg", "A triangle, a square, a hexagon and a 12-corner polygon inside the same circle.")],
            "example": {"title": "any polygon", "intro": "<p>One procedure draws four different polygons on the same circle.</p>",
                        "code": POLY + ["ARC 360 100", "SETPC red", "POLY 3 100", "SETPC green", "POLY 6 100", "SETPC blue", "POLY 12 100"],
                        "explain": ["<code>POLY :n :r</code> draws a polygon with <code>:n</code> corners on a circle of radius <code>:r</code>.", "<code>ARC 360 100</code> draws the circle so you can see the corners touch it.", "More corners make a shape that looks more like the circle."]},
            "mistakes": [{"wrong": "REPEAT :n [MAKE \"a 360 / :n SETXY :r * SIN :a :r * COS :a]", "why": "Every pass has the same angle, so the turtle goes to the same corner each time and draws only one line.", "right": "REPEAT :n [MAKE \"a REPCOUNT * 360 / :n SETXY :r * SIN :a :r * COS :a]"},
                         {"wrong": "SETXY 0 :r\nREPEAT :n [ ... ]", "why": "The pen is down, so the first move draws a line from home to the top corner.", "right": "PU SETXY 0 :r PD\nREPEAT :n [ ... ]"},
                         {"wrong": "POLY 100 6", "why": "The inputs are in the wrong order. POLY :n :r wants the number of corners first and then the radius.", "right": "POLY 6 100"}],
            "practice": [
                {"level": "Easy", "title": "A hexagon", "task": "<p>Use <code>POLY</code> to draw a hexagon on a circle of radius 100.</p>",
                 "starter": POLY + ["; draw the hexagon"], "solution": POLY + ["POLY 6 100"],
                 "explain": pts("6 corners and radius 100: <code>POLY 6 100</code>.")},
                {"level": "Medium", "title": "Two sizes", "task": "<p>Draw a pentagon of radius 100 and, inside it, a pentagon of radius 50.</p>",
                 "starter": POLY + ["; two pentagons"], "solution": POLY + ["POLY 5 100", "POLY 5 50"],
                 "explain": pts("Only the second input changes.")},
                {"level": "Challenge", "title": "A polygon flower", "task": "<p>Draw polygons with 3, 4, 5, 6, 7 and 8 corners, all of radius 100, using one loop.</p>",
                 "starter": POLY + ["; FOR n from 3 to 8"], "solution": POLY + ["FOR [n 3 8 1] [POLY :n 100]"],
                 "explain": pts("<code>FOR</code> gives each number of corners in turn.", "All the corners are on the same circle.")}]
        },
        {
            "id": "graphs", "lesson": "graphs", "title": "Graphs: Plot a Rule",
            "intro": "<p>A <strong>graph</strong> shows a rule that links x and y. Pick values of x, work out y with the rule, and <strong>plot</strong> each point on <strong>axes</strong>. Scale factors make the picture big enough to see.</p>",
            "terms": [{"term": "Axes", "say": "are the two number lines of a graph: x goes across and y goes up."},
                      {"term": "A scale factor", "say": "is the number of screen steps for each unit, such as 25 for each x."},
                      {"term": "Plot", "say": "means to mark a point at its place on the graph."},
                      {"term": "A rule", "say": "says how to work out y from x, such as y = 2x."}],
            "steps": ["Draw the axes with <code>AXES</code>, and choose scale factors <code>:sx</code> and <code>:sy</code>.",
                      "Lift the pen with <code>PU</code> before the loop.",
                      "Use <code>FOR [x -4 4 0.5]</code> to count x in small steps.",
                      "Work out y with the rule, such as <code>MAKE \"y 2 * :x</code>.",
                      "Plot with <code>SETXY :x * :sx :y * :sy PD</code>. The <code>PD</code> joins the next point."],
            "images": [img("logo2-axes-scale.svg", "The point x = 2, y = 6 is plotted at 2 * 25 and 6 * 10 on the screen."),
                       img("logo2-graph-table.svg", "A table of values for y = 2x."),
                       img("logo2-graph-2x.svg", "The straight line y = 2x."),
                       img("logo2-graph-xsquared.svg", "The curve y = x * x, with the line y = 2x.")],
            "example": {"title": "a line and a curve", "intro": "<p>Two rules, two graphs, on the same axes.</p>",
                        "code": AXES + ["AXES", "SETPC blue", "PU", "FOR [x -4 4 0.5] [MAKE \"y 2 * :x SETXY :x * :sx :y * :sy PD]", "SETPC red", "PU", "FOR [x -4 4 0.5] [MAKE \"y :x * :x SETXY :x * :sx :y * :sy PD]"],
                        "explain": ["The blue graph follows <code>y = 2x</code>. It is a straight line.", "The red graph follows <code>y = x * x</code>. It is a U-shaped curve.", "Only the line with <code>MAKE \"y</code> is different between the two loops."]},
            "mistakes": [{"wrong": "SETXY :x :y", "why": "Without the scale factors, the graph is only a few steps wide, so it looks like a dot.", "right": "SETXY :x * :sx :y * :sy"},
                         {"wrong": "FOR [x -4 4 0.5] [MAKE \"y 2 * :x SETXY :x * :sx :y * :sy PD]", "why": "The pen starts down, so the first move draws a line from home to the first point.", "right": "PU\nFOR [x -4 4 0.5] [MAKE \"y 2 * :x SETXY :x * :sx :y * :sy PD]"},
                         {"wrong": "MAKE \"y :x * :x", "why": "Using this rule when the task says y = 2x gives a curve, not a line. Check the rule matches the task.", "right": "MAKE \"y 2 * :x"}],
            "practice": [
                {"level": "Easy", "title": "A table", "task": "<p>Print a table of x and y for the rule <code>y = x + 1</code>, with x from 0 to 3. Each line should look like <code>0 1</code>.</p>",
                 "starter": ["; FOR x from 0 to 3", "; MAKE y, then PRINT SE :x :y"], "solution": ["FOR [x 0 3 1] [MAKE \"y :x + 1 PRINT SE :x :y]"],
                 "explain": pts("The rule is the line with <code>MAKE</code>.", "<code>SE</code> joins x and y into one line.")},
                {"level": "Medium", "title": "Plot y = x + 3", "task": "<p>Plot the line <code>y = x + 3</code> in green.</p>",
                 "starter": AXES + ["AXES", "SETPC green", "; PU", "; FOR loop"], "solution": AXES + ["AXES", "SETPC green", "PU", "FOR [x -4 4 0.5] [MAKE \"y :x + 3 SETXY :x * :sx :y * :sy PD]"],
                 "explain": pts("Only the rule changes from the line y = 2x.")},
                {"level": "Challenge", "title": "A steeper curve", "task": "<p>Plot the curve <code>y = x * x / 2</code> in purple.</p>",
                 "starter": AXES + ["AXES", "SETPC purple", "; plot it"], "solution": AXES + ["AXES", "SETPC purple", "PU", "FOR [x -4 4 0.5] [MAKE \"y :x * :x / 2 SETXY :x * :sx :y * :sy PD]"],
                 "explain": pts("The rule halves each x * x, so the U shape is wider.")}]
        },
        {
            "id": "mod-patterns", "lesson": "mod-patterns", "title": "MOD: Patterns That Repeat",
            "intro": "<p><code>MOD</code> gives the number that is left over when you divide. It counts round and round, so it is perfect for patterns that repeat: every third tile, or colours that go round a list. <code>REMAINDER</code> is another name for it.</p>",
            "terms": [{"term": "MOD", "say": "gives the remainder: what is left over after dividing."},
                      {"term": "A multiple", "say": "is a number in a times table. MOD gives 0 for a multiple."}],
            "steps": ["Work out the remainder: <code>MOD 17 5</code> is 2.",
                      "Test for a multiple: <code>MOD :n 3 = 0</code> is true for 3, 6, 9 and so on.",
                      "Use it in <code>IFELSE</code> to treat every third thing differently.",
                      "To go round a list of 3 items, work out <code>MAKE \"pick 1 + MOD :n 3</code>, then use <code>ITEM :pick :list</code>."],
            "images": [img("logo2-mod-jumps.svg", "Three jumps of 5 reach 15, and 2 are left over to reach 17, so MOD 17 5 is 2."),
                       img("logo2-mod-cycle.svg", "MOD :n 3 gives 1, 2, 0 over and over. The tiles where it is 0 are red."),
                       img("logo2-mod-list-cycle.svg", "1 + MOD :n 3 counts 1, 2, 3 over and over, so it picks red, green and blue in turn.")],
            "example": {"title": "every third tile", "intro": "<p>A row of nine tiles, with every third one red.</p>",
                        "code": TILE + ["PU SETXY -160 0 PD", "FOR [n 1 9 1] [IFELSE MOD :n 3 = 0 [SETPC red] [SETPC blue] TILE " + NEXT36 + "]"],
                        "explain": ["<code>MOD :n 3</code> is 0 for n = 3, 6 and 9.", "<code>IFELSE</code> chooses red for those tiles and blue for the others.", "After each tile, the turtle moves 36 to the right."]},
            "mistakes": [{"wrong": "IFELSE MOD :n 3 = 1 [SETPC red] [SETPC blue]", "why": "MOD :n 3 is 1 for tiles 1, 4 and 7, so those are red, not tiles 3, 6 and 9.", "right": "IFELSE MOD :n 3 = 0 [SETPC red] [SETPC blue]"},
                         {"wrong": "SETPC ITEM 1 + MOD :n 3 :colours", "why": "A sum cannot go straight inside ITEM. Logo gets confused by the plus sign.", "right": "MAKE \"pick 1 + MOD :n 3\nSETPC ITEM :pick :colours"},
                         {"wrong": "MAKE \"pick MOD :n 3\nSETPC ITEM :pick :colours", "why": "MOD gives 0 sometimes, and a list has no item 0. Add 1 so the pick is 1, 2 or 3.", "right": "MAKE \"pick 1 + MOD :n 3\nSETPC ITEM :pick :colours"}],
            "practice": [
                {"level": "Easy", "title": "Remainders", "task": "<p>Print <code>MOD 20 6</code> and <code>MOD 20 5</code>. You should see 2 and then 0.</p>",
                 "starter": ["; two PRINT lines"], "solution": ["PRINT MOD 20 6", "PRINT MOD 20 5"],
                 "explain": pts("6 goes into 20 three times (18), and 2 is left.", "5 goes into 20 exactly, so nothing is left.")},
                {"level": "Medium", "title": "Even numbers", "task": "<p>Print the even numbers from 1 to 10. A number is even when <code>MOD :n 2 = 0</code>.</p>",
                 "starter": ["; FOR n from 1 to 10", "; IF MOD :n 2 = 0 ..."], "solution": ["FOR [n 1 10 1] [IF MOD :n 2 = 0 [PRINT :n]]"],
                 "explain": pts("<code>IF</code> prints n only when the remainder is 0.", "You should see 2, 4, 6, 8 and 10.")},
                {"level": "Challenge", "title": "Three colours in turn", "task": "<p>Draw 6 tiles in the colours <code>[red green blue]</code> in turn: red, green, blue, red, green, blue.</p>",
                 "starter": TILE + ["MAKE \"colours [red green blue]", "PU SETXY -90 0 PD", "; FOR n from 0 to 5"], "solution": TILE + ["MAKE \"colours [red green blue]", "PU SETXY -90 0 PD", "FOR [n 0 5 1] [MAKE \"pick 1 + MOD :n 3 SETPC ITEM :pick :colours TILE " + NEXT36 + "]"],
                 "explain": pts("The pick goes 1, 2, 3, 1, 2, 3.", "The tiles take their colours from the list in turn.")}]
        },
        {
            "id": "clock-hands", "lesson": "section-6-quiz-and-project", "title": "Clock Project: the Angles of the Hands",
            "intro": "<p>A clock hand is a line at a heading, so <code>SETH</code> points it. The minute hand turns 6 degrees for each minute. The hour hand turns 30 degrees for each hour, and a little more for each minute. Put the numbers in a procedure and the clock shows any time.</p>",
            "terms": [{"term": "A hand", "say": "is a line drawn from the centre at an angle."},
                      {"term": "Minute angle", "say": "is minutes times 6, because 360 divided by 60 is 6."},
                      {"term": "Hour angle", "say": "is hours times 30, plus minutes divided by 2."}],
            "steps": ["Plan four jobs: dots, numbers, one hand, and the clock.",
                      "Make a <code>HAND :angle :len :size</code> procedure that turns, goes out, and comes back.",
                      "In <code>CLOCK :hour :minute</code>, work out <code>:minuteangle</code> as <code>:minute * 6</code>.",
                      "Work out <code>:hourangle</code> as <code>:hour * 30 + :minute / 2</code>.",
                      "Draw both hands with <code>HAND</code>: a short thick hour hand and a long thin minute hand."],
            "images": [img("logo2-clock-plan.svg", "Four small jobs: dots, numbers, HAND and CLOCK."),
                       img("logo2-clock-angles.svg", "At 4:20 the minute hand is at 120 degrees and the hour hand is at 130 degrees."),
                       img("logo2-clock-finished.svg", "A finished clock showing 10:10.")],
            "example": {"title": "the hands for 4:20", "intro": "<p>These two lines draw the hour and minute hands for 4:20.</p>",
                        "code": HAND + ["MAKE \"hour 4", "MAKE \"minute 20", "HAND :hour * 30 + :minute / 2 45 6", "HAND :minute * 6 65 3"],
                        "explain": ["The hour hand is at 4 * 30 + 20 / 2 = 130 degrees, and is short and thick.", "The minute hand is at 20 * 6 = 120 degrees, and is long and thin.", "<code>HAND</code> returns to the centre each time, so the two hands start from the same place."]},
            "mistakes": [{"wrong": "HAND :hour * 30 45 6", "why": "The hour hand does not move on as the minutes pass. At 4:30 it would point exactly at 4 instead of half way to 5.", "right": "HAND :hour * 30 + :minute / 2 45 6"},
                         {"wrong": "HAND :minute * 30 65 3", "why": "30 is the number for the hours. Each minute is 6 degrees, because 60 minutes make a full turn of 360.", "right": "HAND :minute * 6 65 3"},
                         {"wrong": "TO HAND :angle :len :size\n  SETH :angle\n  FD :len\nEND", "why": "The hand does not come back to the centre, so the second hand starts from the tip of the first.", "right": "TO HAND :angle :len :size\n  SETH :angle\n  FD :len\n  BK :len\nEND"}],
            "practice": [
                {"level": "Easy", "title": "Half past three", "task": "<p>Print the minute angle and the hour angle for 3:30, one after the other. You should see 180 and 105.</p>",
                 "starter": ["MAKE \"hour 3", "MAKE \"minute 30", "; PRINT the minute angle", "; PRINT the hour angle"], "solution": ["MAKE \"hour 3", "MAKE \"minute 30", "PRINT :minute * 6", "PRINT :hour * 30 + :minute / 2"],
                 "explain": pts("30 * 6 = 180, so the minute hand points down.", "3 * 30 + 15 = 105, which is half way between 3 and 4.")},
                {"level": "Medium", "title": "Draw one time", "task": "<p>Draw the hands for 9:00. The minute hand points straight up and the hour hand points left.</p>",
                 "starter": HAND + ["; two HAND lines"], "solution": HAND + ["HAND 0 65 3", "HAND 270 45 6"],
                 "explain": pts("At 9:00 the minute angle is 0 and the hour angle is 9 * 30 = 270.")},
                {"level": "Challenge", "title": "A clock for any time", "task": "<p>Write a procedure <code>CLOCK :hour :minute</code> that draws the two hands, and call it for 2:45.</p>",
                 "starter": HAND + ["; TO CLOCK ... END", "; CLOCK 2 45"], "solution": HAND + ["TO CLOCK :hour :minute", "  HAND :hour * 30 + :minute / 2 45 6", "  HAND :minute * 6 65 3", "END", "CLOCK 2 45"],
                 "explain": pts("The procedure holds the two sums, so you only change the inputs for a new time.", "At 2:45 the hour hand is at 82.5 degrees and the minute hand at 270.")}]
        },
    ],
}

(ROOT / "notes-6.json").write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-6.json:", len(notes["concepts"]), "concepts")
