# Source of content/logo-course/section-2.json. Edit the JSON directly for small changes.
"""Writes content/logo-course/section-2.json (Logo Course, Section 2: Turning). Also sets "file" on section 2 in course.json."""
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


def grownup(text):
    return f'<aside class="lc-grownup"><p class="lc-grownup-title">Grown-up corner</p>{text}</aside>'


SQUARE = ["FD 100", "RT 90", "FD 100", "RT 90", "FD 100", "RT 90", "FD 100", "RT 90"]
TRIANGLE = ["FD 100", "RT 120", "FD 100", "RT 120", "FD 100", "RT 120"]
HOUSE = SQUARE + ["FD 100", "RT 30", "FD 100", "RT 120", "FD 100", "RT 120", "FD 100"]

L1 = {
    "id": "right-and-left",
    "title": "Turn Right and Left",
    "summary": "Turn the turtle on the spot with RT and LT, then walk a new way with FD.",
    "steps": [
        {"type": "learn", "title": "Turn right with RT",
         "html": "<p>The turtle can turn as well as walk. <code>RIGHT</code> turns the turtle to its right, the same way the hands of a clock go.</p><!--term-->"
                 "<p>The turtle turns on the spot. It does not move, and it does not draw a line.</p>"
                 "<p>The number says how much to turn. Try 90 first. You will find out what it means in the next lesson.</p>",
         "image": img("logo-turn-arrows.svg", "Two drawing areas. On the left, RT 90 turns the turtle from facing up to facing right, like the hands of a clock. "
                      "On the right, LT 90 turns the turtle from facing up to facing left, the other way round."),
         "code": ["RT 90"],
         "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>▶ Run</strong>.</li><li>The turtle turns to face the right. No line is drawn.</li></ul>",
         "terms": [{"word": "RIGHT (RT)", "say": "Turns the turtle to the right, on the spot. It does not draw.", "eg": "RT 90", "mark": "RT"}],
         "cheat": [{"code": "RT 90", "say": "Turns the turtle right, on the spot. RIGHT is the long name."}]},
        {"type": "learn", "title": "Turn left with LT",
         "html": "<p><code>LEFT</code> turns the turtle the other way, to its left.</p><!--term-->"
                 "<p>It turns on the spot too. A bigger number makes a bigger turn.</p>",
         "code": ["LT 90"],
         "after": "<ul><li>Try it. The turtle turns to face the left.</li><li>Now change <code>LT</code> to <code>RT</code> and run it again.</li></ul>",
         "terms": [{"word": "LEFT (LT)", "say": "Turns the turtle to the left, on the spot. It does not draw.", "eg": "LT 90", "mark": "LT"}],
         "cheat": [{"code": "LT 90", "say": "Turns the turtle left, on the spot. LEFT is the long name."}]},
        {"type": "learn", "title": "Turn first, then walk",
         "html": "<p>Turning does not draw a line. To draw in a new direction, turn first, then walk with <code>FD</code>.</p>"
                 "<p>The turtle always walks the way it is facing.</p>",
         "image": img("logo-turn-then-walk.svg", "The code FD 80, RT 90, FD 80. 1: the turtle walks up. 2: it turns right on the spot. 3: it walks to the right. The two lines meet at a corner."),
         "code": ["FD 80", "RT 90", "FD 80"],
         "after": "<ul><li>Try it. The turtle walks up, turns right, then walks to the right.</li><li>The two lines meet at a corner.</li></ul>",
         "remember": ["<strong>RT</strong> turns the turtle right. <strong>LT</strong> turns it left.", "The turtle turns on the spot. It does not draw.",
                      "Turn first, then use <code>FD</code> to walk the new way."]},
        {"type": "quiz", "ask": "Which command turns the turtle to the left?", "options": ["LT 90", "RT 90", "FD 90", "BK 90"], "answer": 0,
         "explain": "LT turns the turtle left. RT turns it right. FD and BK make it walk."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["FD 100", "RT 90", "FD 100"],
         "options": ["A corner: up, then to the right", "A corner: up, then to the left", "A straight line 200 steps long", "Two lines side by side"], "answer": 0,
         "explain": "The turtle walks up, turns right on the spot, then walks to the right."},
        {"type": "quiz", "ask": "RT 90 makes the turtle walk to the right.", "options": ["True", "False"], "answer": 1,
         "explain": "False. RT only turns the turtle on the spot. It needs FD to walk."},
        {"type": "fill", "ask": "Make the turtle turn left, then walk.", "code": ["FD 60", "[[LT]] 90", "FD 60"], "extra": ["RT", "BK"],
         "explain": "LT turns the turtle left. Then FD 60 walks the new way."},
        {"type": "code", "title": "Spot the bug: a missing number",
         "html": "<p>This code should draw a corner. Press ▶ Run, read the yellow box, then fix line 2.</p>",
         "starter": ["FD 100", "RT", "FD 100"], "trace": ["FD 100", "RT 90", "FD 100"],
         "hint": "RT needs a number after it, to say how much to turn. Try 90.",
         "checks": [VALID, shape()],
         "solution": ["FD 100", "RT 90", "FD 100"]},
        {"type": "code", "title": "Your turn: a backwards L",
         "html": "<p>Draw a backwards L. Walk <strong>up 120</strong>, turn <strong>left</strong>, then walk <strong>80</strong> more. Draw over the dotted lines.</p>",
         "starter": [""], "trace": ["FD 120", "LT 90", "FD 80"],
         "hint": "Three commands: FD 120, then LT 90, then FD 80.",
         "checks": [VALID, has(r"\b(LT|LEFT)\b", "Uses LT to turn left", "Use LT to turn the turtle left."),
                    shape("Draws a backwards L", "Your drawing is not the same as the dotted lines. Walk 120 up, turn left, then walk 80."),
                    {"type": "ends_at", "x": -80, "y": 120, "label": "The turtle stops at the end of the short line", "fail": "The turtle should stop 80 steps to the left of the top of the first line."}],
         "solution": ["FD 120", "LT 90", "FD 80"]},
    ],
}

L2 = {
    "id": "degrees",
    "title": "Degrees: Quarter, Half and Full Turns",
    "summary": "Find out how turns are measured in degrees, and use quarter, half and full turns.",
    "steps": [
        {"type": "learn", "title": "Turns are measured in degrees",
         "html": "<p>The number after <code>RT</code> and <code>LT</code> says how big the turn is. It is measured in <strong>degrees</strong>.</p><!--term-->"
                 "<p>A whole circle is <strong>360 degrees</strong>. A bigger number makes a bigger turn.</p>"
                 + grownup("<p>The number 360 can be shared out evenly in many ways: by 2, 3, 4, 5, 6, 8, 9, 10, 12 and more. "
                           "That makes it a handy number for turns and for shapes. You will see why in Section 4.</p>"),
         "image": img("logo-degree-circle.svg", "A circle with the turtle in the middle, facing up. Going round to the right: 90 degrees is to the right, 180 is down, "
                      "270 is to the left, and 360 is all the way round, back to the start."),
         "code": ["FD 80", "RT 90", "FD 80", "RT 90", "FD 80"],
         "after": "<ul><li>Try it. Each <code>RT 90</code> turns the turtle a quarter of the way round.</li></ul>",
         "terms": [{"word": "Degree", "say": "How a turn is measured. A whole circle is 360 degrees.", "eg": "RT 90", "mark": "90"}],
         "cheat": [{"code": "RT 90", "say": "Turns right 90 degrees, a quarter of a circle."}]},
        {"type": "learn", "title": "Quarter, half and full turns",
         "html": "<p>Three turns are used all the time.</p>"
                 "<p>A quarter of a circle is 90 degrees. It makes a corner, like the corner of a book.</p><!--term-->"
                 "<p>Half a circle is 180 degrees. It makes the turtle face the opposite way.</p><!--term-->"
                 "<p>A whole circle is 360 degrees. The turtle turns all the way round and faces the way it did before.</p><!--term-->",
         "image": img("logo-quarter-half-full.svg", "Three turns from facing up. A quarter turn, RT 90, ends facing right. A half turn, RT 180, ends facing down. "
                      "A full turn, RT 360, goes all the way round and ends facing up again."),
         "code": ["FD 100", "RT 180", "FD 50"],
         "after": "<ul><li>Try it. After the half turn, the turtle walks back down the line it drew.</li><li>It ends 50 steps up, facing down.</li></ul>",
         "terms": [{"word": "Quarter turn", "say": "A turn of 90 degrees. It makes a corner.", "eg": "RT 90", "mark": "90"},
                   {"word": "Half turn", "say": "A turn of 180 degrees. The turtle faces the opposite way.", "eg": "RT 180", "mark": "180"},
                   {"word": "Full turn", "say": "A turn of 360 degrees. The turtle ends up facing the same way.", "eg": "RT 360", "mark": "360"}],
         "cheat": [{"code": "RT 180", "say": "A half turn. The turtle faces the opposite way."},
                   {"code": "RT 360", "say": "A full turn. The turtle faces the same way as before."}]},
        {"type": "learn", "title": "Other turns",
         "html": "<p>You can turn any number of degrees, not just 90, 180 and 360.</p><p>A small number makes a small turn. <code>RT 45</code> is half of a quarter turn.</p>",
         "image": img("logo-small-turns.svg", "Lines going out from the turtle, which faces up. RT 30 is a small turn to the right. RT 45 is a bit bigger. RT 90 is a quarter turn, to the right."),
         "code": ["FD 80", "RT 45", "FD 80"],
         "after": "<ul><li>Try it. The second line goes up and to the right.</li><li>Change 45 to 30, then to 60, and run it again.</li></ul>",
         "remember": ["The number after <strong>RT</strong> or <strong>LT</strong> is the turn, in <strong>degrees</strong>.",
                      "<strong>90</strong> is a quarter turn, <strong>180</strong> is a half turn and <strong>360</strong> is a full turn.",
                      "A small number makes a small turn."]},
        {"type": "quiz", "ask": "How many degrees are in a full turn?", "options": ["360", "90", "180", "100"], "answer": 0,
         "explain": "A full turn is 360 degrees, all the way round the circle."},
        {"type": "quiz", "ask": "Which turn makes the turtle face the opposite way?", "options": ["RT 180", "RT 90", "RT 360", "RT 30"], "answer": 0,
         "explain": "A half turn is 180 degrees. The turtle faces the opposite way."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["FD 100", "RT 180", "FD 50"],
         "options": ["One line 100 steps long, with the turtle facing down", "One line 150 steps long", "A corner, like an L", "Two lines side by side"], "answer": 0,
         "explain": "After the half turn, the turtle walks back down the line it drew. The line is still 100 steps long, and the turtle faces down."},
        {"type": "quiz", "ask": "RT 360 turns the turtle all the way round, so it faces the way it started.", "options": ["True", "False"], "answer": 0,
         "explain": "True. A full turn is 360 degrees, so the turtle ends up facing the same way."},
        {"type": "fill", "ask": "Make a quarter turn to the right, then walk.", "code": ["FD 100", "RT [[90]]", "FD 100"], "extra": ["180", "45"],
         "explain": "A quarter turn is 90 degrees."},
        {"type": "code", "title": "Spot the bug: the wrong turn",
         "html": "<p>This code should draw a corner, but the line goes straight on. Press ▶ Run, then fix line 2.</p>",
         "starter": ["FD 100", "RT 360", "FD 100"], "trace": ["FD 100", "RT 90", "FD 100"],
         "hint": "A turn of 360 goes all the way round. Which number is a quarter turn?",
         "checks": [VALID, shape("Draws a corner", "Your drawing is not a corner yet. Use a quarter turn on line 2.")],
         "solution": ["FD 100", "RT 90", "FD 100"]},
        {"type": "code", "title": "Your turn: the letter T",
         "html": "<p>Draw a letter T. Walk up <strong>100</strong>. Turn a <strong>quarter turn</strong> to the right and walk <strong>100</strong>. "
                 "Then turn a <strong>half turn</strong> and walk <strong>200</strong>.</p>",
         "starter": [""], "trace": ["FD 100", "RT 90", "FD 100", "RT 180", "FD 200"],
         "hint": "Use RT 90, then RT 180. The long line across the top is 200 steps.",
         "checks": [VALID, has(r"\b(RT|RIGHT|LT|LEFT)\s+180\b", "Uses a half turn (180)", "Use a half turn, 180, before the long line across the top."),
                    shape("Draws a letter T", "Your drawing is not the same as the dotted letter T. Check your turns.")],
         "solution": ["FD 100", "RT 90", "FD 100", "RT 180", "FD 200"]},
    ],
}

L3 = {
    "id": "squares-and-rectangles",
    "title": "Squares and Rectangles",
    "summary": "Draw a square with four sides and four quarter turns, then change the sides to draw a rectangle.",
    "steps": [
        {"type": "learn", "title": "One side and one corner",
         "html": "<p>A shape is made of straight lines called <strong>sides</strong>.</p><!--term-->"
                 "<p>Where two sides meet is a <strong>corner</strong>. The turtle turns at each corner.</p><!--term-->"
                 "<p>A square has 4 sides that are all the same length. Every corner is a quarter turn, 90 degrees.</p>",
         "code": ["FD 100", "RT 90"],
         "after": "<ul><li>Try it. This is one side and one corner.</li><li>A square needs four of them.</li></ul>",
         "terms": [{"word": "Side", "say": "One straight line of a shape.", "eg": "FD 100", "mark": "FD 100"},
                   {"word": "Corner", "say": "Where two sides meet. The turtle turns here.", "eg": "RT 90", "mark": "RT 90"}],
         "cheat": [{"code": "FD 100 RT 90", "say": "One side and one corner. Do this four times to draw a square."}]},
        {"type": "learn", "title": "Draw a square",
         "html": "<p>Do the same thing four times: walk one side, then turn right 90.</p>"
                 "<p>The last turn is not needed to draw the square. But it makes the turtle face up again, just like at the start.</p>",
         "image": img("logo-square-steps.svg", "The code for a square is FD 100 then RT 90, four times. Side 1 goes up, side 2 goes right, side 3 goes down and side 4 goes left. There is a turn of 90 at every corner."),
         "code": SQUARE,
         "after": "<ul><li>Try it on <strong>Slow</strong> speed.</li><li>Watch the turtle walk each side and turn at each corner.</li></ul>"},
        {"type": "learn", "title": "Draw a rectangle",
         "html": "<p>A rectangle has 4 sides too. It can have two long sides and two short sides.</p>"
                 "<p>The corners are still quarter turns. Only the numbers after <code>FD</code> change.</p>",
         "image": img("logo-rectangle.svg", "A square with four sides of 100, next to a rectangle with two long sides of 150 and two short sides of 80. Every corner is a turn of 90."),
         "code": ["FD 150", "RT 90", "FD 80", "RT 90", "FD 150", "RT 90", "FD 80", "RT 90"],
         "after": "<ul><li>Try it. Then change 150 and 80 to draw a different rectangle.</li></ul>",
         "remember": ["A square has 4 sides the same length and 4 turns of <strong>90</strong>.", "A rectangle can have 2 long sides and 2 short sides. It also has 4 turns of 90.",
                      "Walk a side, then turn a corner. Do it 4 times."]},
        {"type": "quiz", "ask": "How many turns of 90 does the turtle need to draw a square?", "options": ["4", "2", "3", "8"], "answer": 0,
         "explain": "A square has 4 corners, so the turtle turns 90 four times."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["FD 100", "RT 90", "FD 100", "RT 90", "FD 100"],
         "options": ["Three sides of a square, with one side missing", "A whole square", "A straight line 300 steps long", "A corner, like an L"], "answer": 0,
         "explain": "The turtle draws three sides of a square. It needs one more turn and one more FD 100 to finish."},
        {"type": "quiz", "ask": "In a rectangle, all four sides must be the same length.", "options": ["True", "False"], "answer": 1,
         "explain": "False. A rectangle can have two long sides and two short sides, like the one in this lesson."},
        {"type": "fill", "ask": "Finish the square. Every corner is a quarter turn.", "code": ["FD 90", "RT 90", "FD 90", "RT [[90]]", "FD [[90]]", "RT 90", "FD 90", "RT 90"],
         "extra": ["45", "180"], "explain": "All four sides are 90 steps long, and every corner is a turn of 90."},
        {"type": "code", "title": "Spot the bug: a wrong corner",
         "html": "<p>This square does not close up. Press ▶ Run, find the corner that is wrong, then fix it.</p>",
         "starter": ["FD 100", "RT 90", "FD 100", "RT 60", "FD 100", "RT 90", "FD 100", "RT 90"], "trace": SQUARE,
         "hint": "Every corner of a square is 90 degrees. One turn is not 90.",
         "checks": [VALID, shape("Draws a square", "Your drawing is not a square yet. Check every turn.")],
         "solution": SQUARE},
        {"type": "code", "title": "Your turn: a tall rectangle",
         "html": "<p>Draw a rectangle. The two long sides are <strong>160</strong> steps and the two short sides are <strong>70</strong> steps. "
                 "Start by walking up a long side.</p>",
         "starter": [""], "trace": ["FD 160", "RT 90", "FD 70", "RT 90", "FD 160", "RT 90", "FD 70", "RT 90"],
         "hint": "Walk 160, turn 90, walk 70, turn 90. Then do both sides again.",
         "checks": [VALID, has(r"\b(RT|RIGHT)\s+90\b", "Turns a quarter turn at the corners", "Turn RT 90 at the corners.", 3),
                    shape("Draws a tall rectangle", "Your drawing is not the same as the dotted rectangle. Long sides are 160, short sides are 70."),
                    {"type": "closed", "label": "The turtle ends where it started", "fail": "The last side should bring the turtle back to the start."}],
         "solution": ["FD 160", "RT 90", "FD 70", "RT 90", "FD 160", "RT 90", "FD 70", "RT 90"]},
    ],
}

L4 = {
    "id": "the-triangle-trick",
    "title": "The Triangle Trick",
    "summary": "Draw a triangle by turning 120 degrees at each corner, and see why the turns of a shape add up to 360.",
    "steps": [
        {"type": "learn", "title": "Why not turn 60?",
         "html": "<p>A triangle with 3 equal sides has 3 equal corners. Inside each corner, the angle is 60 degrees.</p>"
                 "<p>So you might think the turtle should turn 60 at each corner. Try it and see what happens.</p>",
         "code": ["FD 100", "RT 60", "FD 100", "RT 60", "FD 100", "RT 60"],
         "after": "<ul><li>Try it. The lines do not make a triangle.</li><li>The turtle does not turn the inside of the corner.</li></ul>"},
        {"type": "learn", "title": "Turn 120 instead",
         "html": "<p>The turtle turns just enough to face along the next side.</p><!--term-->"
                 "<p>Look at the picture. The turtle walks up one side. Then it turns <strong>120</strong> to face along the next side.</p>"
                 "<p>So for a triangle with 3 equal sides, use <code>RT 120</code> at every corner.</p>",
         "image": img("logo-triangle-trick.svg", "A triangle with three equal sides. The turtle walks up one side. At the corner, the angle inside is 60 degrees, but the turtle turns 120 degrees to face along the next side. "
                      "The turtle turns 120, not 60."),
         "code": TRIANGLE,
         "after": "<ul><li>Try it. Now the three lines make a triangle.</li><li>All three sides are 100 steps long.</li></ul>",
         "terms": [{"word": "Outside turn", "say": "How far the turtle turns at a corner, from straight on. For an equal triangle it is 120.", "eg": "RT 120", "mark": "120"}],
         "cheat": [{"code": "RT 120", "say": "The turn at each corner of a triangle with three equal sides."}]},
        {"type": "learn", "title": "The turns add up to 360",
         "html": "<p>The turtle turns 120 three times. That is 120 + 120 + 120 = 360, one full turn.</p>"
                 "<p>A square works the same way: 90 four times is 360.</p>"
                 "<p>That is why the turtle faces up again at the end. It has turned all the way round.</p>"
                 + grownup("<p>When the turtle goes once round a shape with equal sides, always turning the same way, its turns add up to 360 degrees. "
                           "So for a shape with some number of equal sides, each turn is 360 divided by that number. For a triangle that is 360 ÷ 3 = 120. "
                           "You will use this rule in Section 4.</p>"),
         "image": img("logo-turns-add-up.svg", "A triangle has three turns of 120, and 120 plus 120 plus 120 is 360. A square has four turns of 90, and 90 plus 90 plus 90 plus 90 is 360. All the turns make one full turn."),
         "code": TRIANGLE + ["FD 50"],
         "after": "<ul><li>Try it. After the three turns, the turtle faces up again.</li><li>The last <code>FD 50</code> walks up along the first side.</li></ul>",
         "remember": ["For a triangle with 3 equal sides, turn <strong>120</strong> at each corner.", "The turtle turns the outside of the corner, not the inside.",
                      "The turns add up to <strong>360</strong>, so the turtle ends facing the way it started."]},
        {"type": "quiz", "ask": "How many degrees does the turtle turn at each corner of a triangle with 3 equal sides?", "options": ["120", "60", "90", "180"], "answer": 0,
         "explain": "The turtle turns 120 at each corner. The angle inside the corner is 60, but the turtle does not turn that."},
        {"type": "quiz", "ask": "What do the three turns of a triangle add up to?", "options": ["360", "180", "90", "120"], "answer": 0,
         "explain": "120 + 120 + 120 = 360, one full turn."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["FD 100", "RT 120", "FD 100", "RT 120", "FD 100"],
         "options": ["A triangle with three equal sides", "Only two sides of a triangle", "A square", "A straight line"], "answer": 0,
         "explain": "Three sides are drawn, so the triangle is finished. The last turn is only needed to make the turtle face up again."},
        {"type": "fill", "ask": "Draw a triangle with three equal sides.", "code": ["FD 100", "RT [[120]]", "FD 100", "RT [[120]]", "FD 100"], "extra": ["60", "90"],
         "explain": "The turtle turns 120 at each corner of a triangle with 3 equal sides."},
        {"type": "code", "title": "Spot the bug: one wrong turn",
         "html": "<p>This triangle does not close up. Press ▶ Run, find the turn that is wrong, then fix it.</p>",
         "starter": ["FD 100", "RT 120", "FD 100", "RT 60", "FD 100", "RT 120"], "trace": TRIANGLE,
         "hint": "Every corner needs the same turn. One turn is not 120.",
         "checks": [VALID, shape("Draws a triangle", "Your drawing is not a triangle yet. Check every turn.")],
         "solution": TRIANGLE},
        {"type": "code", "title": "Your turn: a triangle turning left",
         "html": "<p>Draw a triangle with 3 sides of <strong>150</strong> steps. This time, turn <strong>left</strong>.</p>",
         "starter": [""], "trace": ["FD 150", "LT 120", "FD 150", "LT 120", "FD 150", "LT 120"],
         "hint": "Use LT 120 at every corner.",
         "checks": [VALID, has(r"\b(LT|LEFT)\s+120\b", "Turns left 120 at the corners", "Use LT 120 at the corners.", 2),
                    shape("Draws a triangle that turns left", "Your drawing is not the same as the dotted triangle. Sides are 150, and turns are LT 120.")],
         "solution": ["FD 150", "LT 120", "FD 150", "LT 120", "FD 150", "LT 120"]},
    ],
}

L5 = {
    "id": "which-way-is-the-turtle-facing",
    "title": "Which Way Is the Turtle Facing?",
    "summary": "Use the heading to know which way the turtle faces, and see how each turn changes it.",
    "steps": [
        {"type": "learn", "title": "Heading",
         "html": "<p>The way the turtle faces is called its <strong>heading</strong>. It is a number of degrees.</p><!--term-->"
                 "<p>Heading 0 is up. Going round like a clock, 90 is right, 180 is down, and 270 is left.</p><p>The turtle starts with heading 0.</p>",
         "image": img("logo-heading-compass.svg", "The turtle in the middle. Heading 0 is up, 90 is right, 180 is down and 270 is left. RT 90 turns to 90, RT 180 turns to 180, and LT 90 turns to 270."),
         "code": ["RT 270", "FD 100"],
         "after": "<ul><li>Try it. The turtle turns to heading 270, so it walks to the left.</li><li><code>LT 90</code> makes the turtle face the same way.</li></ul>",
         "terms": [{"word": "Heading", "say": "The way the turtle faces, as a number of degrees. 0 is up.", "eg": "RT 90", "mark": "90"}],
         "cheat": [{"code": "RT 270", "say": "Turns the turtle to face left (heading 270). LT 90 does the same."}]},
        {"type": "learn", "title": "Turns change the heading",
         "html": "<p>Every <code>RT</code> adds to the heading. Every <code>LT</code> takes away from it.</p>"
                 "<p>When the heading goes past 360, it starts again at 0. When it goes below 0, it counts down from 360, so <code>LT 90</code> from heading 0 makes heading 270.</p>",
         "image": img("logo-heading-adds.svg", "The turtle starts with heading 0. RT 90 makes the heading 90, so it faces right. Another RT 90 makes the heading 180, so it faces down. LT 90 takes the heading back to 90."),
         "code": ["RT 90", "FD 60", "RT 90", "FD 60", "LT 90", "FD 60"],
         "after": "<ul><li>Try it. The turtle goes right, then down, then right again.</li><li>Its heading is 90, then 180, then 90.</li></ul>",
         "remember": ["<strong>Heading</strong> is the way the turtle faces. 0 is up, 90 is right, 180 is down and 270 is left.", "RT adds to the heading. LT takes away.",
                      "<code>FD</code> always walks the way the turtle faces."]},
        {"type": "quiz", "ask": "The turtle faces up. After RT 90, which way does it face?", "options": ["To the right", "To the left", "Down", "Up"], "answer": 0,
         "explain": "RT 90 turns the turtle a quarter turn to the right."},
        {"type": "quiz", "ask": "Which command makes the turtle face left?", "options": ["LT 90", "RT 90", "RT 180", "LT 180"], "answer": 0,
         "explain": "LT 90 turns the turtle a quarter turn to the left. RT 90 faces right, and both 180 turns face down."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["RT 90", "FD 100", "RT 90", "FD 100"],
         "options": ["A line to the right, then a line going down", "A line going up, then a line to the right", "Two lines going to the right", "A line to the left, then a line going down"], "answer": 0,
         "explain": "RT 90 makes the turtle face right, so it walks right. The second RT 90 makes it face down, so it walks down."},
        {"type": "quiz", "ask": "RT 270 makes the turtle face the same way as LT 90.", "options": ["True", "False"], "answer": 0,
         "explain": "True. Both end with the turtle facing left, heading 270."},
        {"type": "fill", "ask": "Make the turtle face down, then walk.", "code": ["[[RT]] [[180]]", "FD 100"], "extra": ["BK", "90"],
         "explain": "A half turn, RT 180, makes the turtle face down."},
        {"type": "code", "title": "Spot the bug: the wrong way",
         "html": "<p>This code should walk left 100 steps, then down 100 steps. But the turtle goes the wrong way first. Press ▶ Run, then fix line 1.</p>",
         "starter": ["RT 90", "FD 100", "LT 90", "FD 100"], "trace": ["LT 90", "FD 100", "LT 90", "FD 100"],
         "hint": "Which turn makes the turtle face left?",
         "checks": [VALID, shape("Walks left, then down", "The turtle should walk left first, then down. Check line 1.")],
         "solution": ["LT 90", "FD 100", "LT 90", "FD 100"]},
        {"type": "code", "title": "Your turn: three sides of a box",
         "html": "<p>Start at home. Walk <strong>right 150</strong>, then <strong>down 100</strong>, then <strong>left 150</strong>.</p>"
                 "<p>Tip: the turtle starts facing up, so turn first.</p>",
         "starter": [""], "trace": ["RT 90", "FD 150", "RT 90", "FD 100", "RT 90", "FD 150"],
         "hint": "RT 90 and FD 150. Then RT 90 and FD 100. Then RT 90 and FD 150.",
         "checks": [VALID, shape("Draws three sides of a box", "Your drawing is not the same as the dotted lines. Go right 150, down 100, then left 150."),
                    {"type": "ends_at", "x": 0, "y": -100, "label": "The turtle stops below the middle", "fail": "The turtle should stop 100 steps below the middle."}],
         "solution": ["RT 90", "FD 150", "RT 90", "FD 100", "RT 90", "FD 150"]},
    ],
}

L6 = {
    "id": "section-2-quiz-and-project",
    "title": "Section 2 Quiz and Project",
    "summary": "Check what you know about turning, then draw a house with a square and a triangle roof.",
    "steps": [
        {"type": "learn", "title": "Section 2 review",
         "html": "<p>Time to check what you have learned in Section 2.</p><ol><li>Answer six quiz questions.</li>"
                 "<li>Fill in the gaps in two pieces of code.</li><li>Build the section project: a house.</li></ol>"
                 "<p>If you get stuck, go back to the lesson and read it again.</p>"},
        {"type": "quiz", "ask": "What does RT 90 do?",
         "options": ["Turns the turtle right a quarter turn, on the spot", "Walks the turtle 90 steps to the right", "Turns the turtle left a quarter turn", "Turns the turtle all the way round"],
         "answer": 0, "explain": "RT turns the turtle to the right. 90 degrees is a quarter turn. The turtle does not walk."},
        {"type": "quiz", "ask": "How many degrees are in a half turn?", "options": ["180", "90", "360", "120"], "answer": 0,
         "explain": "A half turn is 180 degrees. The turtle faces the opposite way."},
        {"type": "quiz", "ask": "How many degrees does the turtle turn at each corner of a square?", "options": ["90", "45", "60", "120"], "answer": 0,
         "explain": "A square has four corners, and every corner is a quarter turn: 90 degrees."},
        {"type": "quiz", "ask": "Which turn goes at each corner of a triangle with three equal sides?", "options": ["120", "60", "90", "30"], "answer": 0,
         "explain": "The turtle turns 120 at each corner. 120 + 120 + 120 = 360."},
        {"type": "quiz", "predict": True, "ask": "Predict the drawing. Choose your answer, then run it to check.", "code": ["FD 100", "RT 90", "FD 50", "RT 90", "FD 100"],
         "options": ["Up, across, then down, like an upside-down U", "A whole square", "A straight line", "Up, across, then up again"], "answer": 0,
         "explain": "The turtle walks up 100, turns right and walks 50, then turns right again and walks down 100."},
        {"type": "quiz", "ask": "A triangle with three equal sides needs a turn of 60 at each corner.", "options": ["True", "False"], "answer": 1,
         "explain": "False. The turtle turns 120 at each corner. 60 is the angle inside the corner."},
        {"type": "fill", "ask": "Draw a triangle with three equal sides.", "code": ["FD 100", "RT [[120]]", "FD 100", "RT [[120]]", "FD 100"], "extra": ["60", "90"],
         "explain": "120 is the turn at each corner of a triangle with three equal sides."},
        {"type": "fill", "ask": "Draw a letter L: up, then to the right.", "code": ["FD 100", "[[RT]] 90", "FD 60"], "extra": ["LT", "BK"],
         "explain": "RT 90 turns the turtle right, so the second line goes to the right."},
        {"type": "learn", "title": "The house plan",
         "html": "<p>A house is a <strong>square</strong> for the walls and a <strong>triangle</strong> for the roof.</p>"
                 "<p>The roof sits on top of the walls, so its bottom side must be flat. To make that happen, the turtle turns <code>RT 30</code> before it draws the roof.</p>"
                 "<p>Here is the roof on its own. Look at its flat bottom side.</p>",
         "image": img("logo-house-plan.svg", "A house plan. The walls are a square of 100 steps. The roof is a triangle on top. After the square, the turtle walks up the left wall, turns right 30 degrees, then draws the triangle with turns of 120."),
         "code": ["RT 30", "FD 100", "RT 120", "FD 100", "RT 120", "FD 100"],
         "after": "<ul><li>Try it. The roof leans to the right, and its bottom side is flat.</li></ul>"},
        {"type": "code", "title": "Project: draw a house", "project": True,
         "html": "<p>Draw a house with a square for the walls and a triangle for the roof.</p>"
                 "<ol><li>Draw the square. Each side is <strong>100</strong> steps.</li>"
                 "<li>Walk up the left wall again with <code>FD 100</code>.</li>"
                 "<li>Tilt the roof with <code>RT 30</code>.</li>"
                 "<li>Draw the roof: <code>FD 100</code>, <code>RT 120</code>, <code>FD 100</code>, <code>RT 120</code>, <code>FD 100</code>.</li></ol>"
                 "<p>Draw over the dotted lines. <strong>Extra challenge:</strong> draw a smaller house. Change every 100 to 60.</p>",
         "starter": [""], "trace": HOUSE,
         "hint": "First the square: FD 100 then RT 90, four times. Then FD 100, RT 30, and the roof.",
         "checks": [VALID, has(r"\b(RT|RIGHT)\s+90\b", "Draws the walls with turns of 90", "The walls are a square. Turn RT 90 at its corners.", 3),
                    has(r"\b(RT|RIGHT)\s+30\b", "Tilts the roof with RT 30", "Turn RT 30 before you draw the roof."),
                    has(r"\b(RT|RIGHT)\s+120\b", "Draws the roof with turns of 120", "The roof is a triangle. Turn RT 120 at its corners.", 2),
                    shape("Draws the whole house", "Your drawing is not the same as the dotted house yet. Check the square, then the roof.")],
         "solution": HOUSE},
    ],
}

(ROOT / "section-2.json").write_text(json.dumps({"lessons": [L1, L2, L3, L4, L5, L6]}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

course = json.loads((ROOT / "course.json").read_text(encoding="utf-8"))
for sec in course["sections"]:
    if sec["number"] == 2:
        sec["file"] = "section-2.json"
(ROOT / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("written")
