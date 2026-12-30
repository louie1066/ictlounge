# Source of content/logo-course/section-3.json. Edit the JSON directly for small changes.
"""Writes content/logo-course/section-3.json (Logo Course, Section 3: The Pen). Also sets "file" on section 3 in course.json."""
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


def colour(name, label, fail, fills=False):
    c = {"type": "colours", "colour": name, "label": label, "fail": fail}
    if fills:
        c["fills"] = True
    return c


def grownup(text):
    return f'<aside class="lc-grownup"><p class="lc-grownup-title">Grown-up corner</p>{text}</aside>'


SQUARE = ["FD 100", "RT 90", "FD 100", "RT 90", "FD 100", "RT 90", "FD 100", "RT 90"]
TRIANGLE = ["FD 100", "RT 120", "FD 100", "RT 120", "FD 100", "RT 120"]
DASHES = ["FD 30", "PU", "FD 20", "PD", "FD 30", "PU", "FD 20", "PD", "FD 30"]

L1 = {
    "id": "pen-up-and-pen-down",
    "title": "Pen Up and Pen Down",
    "summary": "Lift the pen to move the turtle without drawing, then put it down again to draw a dashed line.",
    "steps": [
        {"type": "learn", "title": "Lift the pen with PU",
         "html": "<p>So far the turtle has drawn a line every time it walked. That is because its pen is <strong>down</strong>.</p>"
                 "<p><code>PENUP</code> lifts the pen. Now the turtle can walk without drawing.</p><!--term-->"
                 "<p>Look at the dot in the turtle's shell. When the pen is down, the dot is filled. When the pen is up, the dot is an empty ring.</p>",
         "image": img("logo-pen-up-down.svg", "Two drawing areas. With the pen down, the turtle walks up and draws a line, and the dot in its shell is filled. "
                      "With the pen up, the turtle walks up the same way but no line is drawn, and the dot in its shell is an empty ring."),
         "code": ["FD 50", "PU", "FD 50"],
         "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>▶ Run</strong>.</li><li>The turtle draws one short line. Then it lifts its pen and walks on, with no line.</li></ul>",
         "terms": [{"word": "PENUP (PU)", "say": "Lifts the pen. The turtle can move without drawing.", "eg": "PU", "mark": "PU"}],
         "cheat": [{"code": "PU", "say": "Pen up. The turtle moves without drawing. PENUP is the long name."}]},
        {"type": "learn", "title": "Put the pen down with PD",
         "html": "<p><code>PENDOWN</code> puts the pen back down. The turtle draws again.</p><!--term-->"
                 "<p>A space in a line, where the turtle did not draw, is called a <strong>gap</strong>.</p><!--term-->"
                 "<p>To make a gap: use <code>PU</code>, walk, then use <code>PD</code>.</p>",
         "code": ["FD 40", "PU", "FD 40", "PD", "FD 40"],
         "after": "<ul><li>Try it. The turtle draws, leaves a gap, then draws again.</li><li>Change the second <code>FD 40</code> to make the gap bigger.</li></ul>",
         "terms": [{"word": "PENDOWN (PD)", "say": "Puts the pen down. The turtle draws again.", "eg": "PD", "mark": "PD"},
                   {"word": "Gap", "say": "A space in a line, made by walking with the pen up.", "eg": "PU FD 20", "mark": "FD 20"}],
         "cheat": [{"code": "PD", "say": "Pen down. The turtle draws again. PENDOWN is the long name."}]},
        {"type": "learn", "title": "Draw a dashed line",
         "html": "<p>A dashed line is a line, a gap, a line, a gap, and so on.</p>"
                 "<p>The turtle does the same two jobs again and again: draw a little, then lift the pen and walk a little.</p>"
                 "<p>Remember to put the pen down again. If you forget <code>PD</code>, the turtle stops drawing for good.</p>",
         "image": img("logo-dashed-line.svg", "The code FD 30, PU, FD 20, PD, FD 30. The turtle draws a line, then leaves a gap while the pen is up, then draws a line again."),
         "code": DASHES,
         "after": "<ul><li>Try it. The line has three dashes and two gaps.</li><li>Every <code>PU</code> has a <code>PD</code> to match it.</li></ul>",
         "remember": ["<strong>PU</strong> lifts the pen. The turtle moves with no line.", "<strong>PD</strong> puts the pen down. The turtle draws again.",
                      "A gap is made with <code>PU</code>, a walk, then <code>PD</code>."]},
        {"type": "quiz", "ask": "Which command lifts the pen, so the turtle walks without drawing?", "options": ["PU", "PD", "HOME", "CS"], "answer": 0,
         "explain": "PU is pen up. PD is pen down."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["FD 40", "PU", "FD 40", "PD", "FD 40"],
         "options": ["A line, a gap, then another line", "One long line", "Only one short line", "A corner"], "answer": 0,
         "explain": "The turtle draws 40, walks 40 with the pen up, then draws 40 more."},
        {"type": "quiz", "ask": "When the pen is up, the turtle cannot move.", "options": ["True", "False"], "answer": 1,
         "explain": "False. The turtle still moves with the pen up. It just does not draw."},
        {"type": "fill", "ask": "Draw a line, a gap, then another line.", "code": ["FD 30", "[[PU]]", "FD 30", "[[PD]]", "FD 30"], "extra": ["HOME", "CS"],
         "explain": "PU lifts the pen to make the gap. PD puts it down to draw again."},
        {"type": "code", "title": "Spot the bug: the pen stays up",
         "html": "<p>This code should draw a line, a gap, then a second line. But the second line is missing. Press ▶ Run, then fix the code.</p>",
         "starter": ["FD 40", "PU", "FD 40", "FD 40"], "trace": ["FD 40", "PU", "FD 40", "PD", "FD 40"],
         "hint": "The turtle lifted its pen but never put it down. Add a command before the last line.",
         "checks": [VALID, has(r"\bPD\b|\bPENDOWN\b", "Puts the pen down again", "Use PD to put the pen down before the last line."),
                    shape("Draws a line, a gap, then a line", "Your drawing is not the same as the dotted lines. Put the pen down after the gap.")],
         "solution": ["FD 40", "PU", "FD 40", "PD", "FD 40"]},
        {"type": "code", "title": "Your turn: a dashed line",
         "html": "<p>Draw a dashed line going up. Draw <strong>3 dashes</strong> of <strong>30</strong> steps, with a gap of <strong>20</strong> steps between them. Draw over the dotted lines.</p>",
         "starter": [""], "trace": DASHES,
         "hint": "FD 30, PU, FD 20, PD. Do that twice, then end with one more FD 30.",
         "checks": [VALID, has(r"\bPU\b|\bPENUP\b", "Lifts the pen for the gaps", "Use PU to lift the pen for each gap.", 2),
                    has(r"\bPD\b|\bPENDOWN\b", "Puts the pen down after each gap", "Use PD after each gap.", 2),
                    shape("Draws three dashes", "Your drawing is not the same as the dotted dashes. Dashes are 30, gaps are 20.")],
         "solution": DASHES},
    ],
}

L2 = {
    "id": "pen-colours",
    "title": "Pen Colours",
    "summary": "Change the colour of the pen with SETPC, using a name, a number from 0 to 15, or a mix of red, green and blue.",
    "steps": [
        {"type": "learn", "title": "Choose a colour by name",
         "html": "<p>The turtle's pen is black, but you can change it. <code>SETPENCOLOR</code> sets the colour of the pen.</p><!--term-->"
                 "<p>Type the name of a colour after it, like <code>red</code> or <code>blue</code>.</p>"
                 "<p>The new colour is used for every line that comes after it. Lines that are already drawn do not change.</p>",
         "image": img("logo-colour-names.svg", "Eight colours and their names: red, orange, yellow, green, blue, purple, pink and brown. The code SETPC red gives a red pen."),
         "code": ["SETPC red", "FD 80", "SETPC blue", "RT 90", "FD 80"],
         "after": "<ul><li>Try it. The first line is red. The second line is blue.</li><li>Change <code>red</code> to <code>green</code> and run it again.</li></ul>",
         "terms": [{"word": "SETPENCOLOR (SETPC)", "say": "Sets the colour of the pen for the lines that come next.", "eg": "SETPC red", "mark": "red"}],
         "cheat": [{"code": "SETPC red", "say": "Sets the pen colour. SETPENCOLOR is the long name."}]},
        {"type": "learn", "title": "Choose a colour by number",
         "html": "<p>Each colour also has a number from 0 to 15.</p><!--term-->"
                 "<p>For example, 4 is red and 1 is blue. Look at the chart.</p><p>Only the numbers 0 to 15 work.</p>",
         "image": img("logo-colour-numbers.svg", "A chart of the colour numbers 0 to 15. 0 is black, 1 is blue, 2 is green, 3 is cyan, 4 is red, 5 is magenta, 6 is yellow and 7 is white. "
                      "Numbers 8 to 15 are brown, gold, olive green, grey-blue, salmon pink, purple, orange and grey."),
         "code": ["SETPC 4", "FD 60", "SETPC 2", "RT 90", "FD 60", "SETPC 1", "RT 90", "FD 60"],
         "after": "<ul><li>Try it. The lines are red, green and blue.</li><li>Change the numbers and see what colours you can find.</li></ul>",
         "terms": [{"word": "Colour number", "say": "A number from 0 to 15 that stands for a colour.", "eg": "SETPC 4", "mark": "4"}],
         "cheat": [{"code": "SETPC 4", "say": "A colour number from 0 to 15. 4 is red."}]},
        {"type": "learn", "title": "Mix your own colour",
         "html": "<p>You can mix your own colour from red, green and blue. Put three numbers in square brackets. This is called an <strong>RGB list</strong>.</p><!--term-->"
                 "<p>Each number is from 0 to 255. Zero means none of that colour. 255 means the most.</p>"
                 "<p>Red 255, green 128 and blue 0 make orange.</p>"
                 + grownup("<p>Screens make every colour by mixing light from red, green and blue. 256 steps of each gives more than 16 million colours. "
                           "Web pages use the same idea with codes like #FF8000.</p>"),
         "image": img("logo-colour-rgb.svg", "A list of three numbers in square brackets mixes colour. Red 255, green 128 and blue 0 make orange."),
         "code": ["SETPC [255 128 0]", "FD 80", "SETPC [128 0 255]", "RT 90", "FD 80"],
         "after": "<ul><li>Try it. The first line is orange and the second is purple.</li><li>Change the numbers to mix a colour of your own.</li></ul>",
         "terms": [{"word": "RGB list", "say": "Three numbers in [ ] for red, green and blue. Each is from 0 to 255.", "eg": "SETPC [255 128 0]", "mark": "[255 128 0]"}],
         "cheat": [{"code": "SETPC [255 128 0]", "say": "Mix a colour: red, green and blue, each 0 to 255."}],
         "remember": ["<strong>SETPC</strong> changes the pen colour for the lines that come next.", "Use a <strong>name</strong>, a <strong>number</strong> from 0 to 15, or a list like <code>[255 128 0]</code>.",
                      "Lines that are already drawn do not change colour."]},
        {"type": "quiz", "ask": "Which command makes the pen green?", "options": ["SETPC green", "SETPENSIZE green", "FD green", "PU green"], "answer": 0,
         "explain": "SETPC sets the pen colour. Put the colour name after it."},
        {"type": "quiz", "ask": "What is the biggest colour number you can use?", "options": ["15", "10", "16", "255"], "answer": 0,
         "explain": "Colour numbers go from 0 to 15. 255 is the biggest number inside an RGB list."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["SETPC blue", "FD 50", "SETPC red", "RT 90", "FD 50"],
         "options": ["A blue line up, then a red line to the right", "A red line up, then a blue line to the right", "Two blue lines", "Two red lines"], "answer": 0,
         "explain": "The pen is blue for the first line. Then SETPC red changes it, so the second line is red."},
        {"type": "quiz", "ask": "SETPC red turns the lines you have already drawn red.", "options": ["True", "False"], "answer": 1,
         "explain": "False. SETPC only changes the lines that come after it."},
        {"type": "fill", "ask": "Draw a red line, then a blue line.", "code": ["SETPC [[red]]", "FD 80", "SETPC [[blue]]", "RT 90", "FD 80"], "extra": ["green", "pink"],
         "explain": "Each SETPC changes the colour of the next line."},
        {"type": "code", "title": "Spot the bug: a colour that is too big",
         "html": "<p>This code should draw a red line, but Logo finds a mistake. Press ▶ Run, read the yellow box, then fix line 1.</p>",
         "starter": ["SETPC 16", "FD 100"], "trace": ["FD 100"],
         "hint": "Colour numbers go from 0 to 15. Which number is red?",
         "checks": [VALID, colour("red", "Draws a red line", "The line should be red. Use SETPC 4, or SETPC red."), shape("Draws a line 100 steps long", "Draw one line, 100 steps long.")],
         "solution": ["SETPC 4", "FD 100"]},
        {"type": "code", "title": "Your turn: a red and blue corner",
         "html": "<p>Draw a corner. Walk up <strong>100</strong> with a <strong>red</strong> pen. Turn right, then walk <strong>100</strong> with a <strong>blue</strong> pen.</p>",
         "starter": [""], "trace": ["FD 100", "RT 90", "FD 100"],
         "hint": "SETPC red, FD 100, RT 90, SETPC blue, FD 100.",
         "checks": [VALID, colour("red", "Has a red line", "Use a red pen for the first line."), colour("blue", "Has a blue line", "Use a blue pen for the second line."),
                    shape("Draws a corner", "Your drawing is not a corner yet. Walk up 100, turn right, then walk 100.")],
         "solution": ["SETPC red", "FD 100", "RT 90", "SETPC blue", "FD 100"]},
    ],
}

L3 = {
    "id": "pen-size",
    "title": "Pen Size",
    "summary": "Make lines thin or thick with SETPENSIZE.",
    "steps": [
        {"type": "learn", "title": "Thick and thin lines",
         "html": "<p>The pen starts with size 1, a thin line. <code>SETPENSIZE</code> makes the line thicker or thinner.</p><!--term-->"
                 "<p>A bigger number makes a thicker line. You can use numbers from 1 to 50.</p>",
         "image": img("logo-pen-size.svg", "Five lines, one above the other. SETPENSIZE 1 is very thin, 3 is thin, 6 is medium, 10 is thick and 20 is very thick."),
         "code": ["SETPENSIZE 6", "FD 100"],
         "after": "<ul><li>Try it. The line is thick.</li><li>Change 6 to 15 and run it again.</li></ul>",
         "terms": [{"word": "SETPENSIZE", "say": "Sets how thick the lines are. 1 is thin.", "eg": "SETPENSIZE 5", "mark": "5"}],
         "cheat": [{"code": "SETPENSIZE 5", "say": "Sets the thickness of the lines. 1 is thin, a bigger number is thicker."}]},
        {"type": "learn", "title": "Change the size as you go",
         "html": "<p>Like colour, the pen size is used for every line that comes after it.</p>"
                 "<p>You can use a thin pen and a thick pen in the same drawing.</p>",
         "code": ["SETPENSIZE 1", "FD 50", "SETPENSIZE 5", "RT 90", "FD 50", "SETPENSIZE 12", "RT 90", "FD 50"],
         "after": "<ul><li>Try it. The lines get thicker and thicker.</li><li>Colour and size work together. Add a <code>SETPC</code> line and try it.</li></ul>",
         "remember": ["<strong>SETPENSIZE</strong> sets how thick the lines are.", "Use a number from 1 (thin) to 50 (very thick).",
                      "The size stays the same until you change it."]},
        {"type": "quiz", "ask": "Which command makes a very thick line?", "options": ["SETPENSIZE 20", "SETPENSIZE 1", "SETPC 20", "FD 20"], "answer": 0,
         "explain": "SETPENSIZE sets the thickness. A big number makes a thick line."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["SETPENSIZE 1", "FD 60", "SETPENSIZE 10", "RT 90", "FD 60"],
         "options": ["A thin line up, then a thick line to the right", "A thick line up, then a thin line to the right", "Two thin lines", "Two thick lines"], "answer": 0,
         "explain": "The pen is size 1 for the first line. Then it is size 10, so the second line is thick."},
        {"type": "quiz", "ask": "SETPENSIZE 1 makes the thickest line.", "options": ["True", "False"], "answer": 1,
         "explain": "False. Size 1 is the thinnest line. A bigger number is thicker."},
        {"type": "fill", "ask": "Draw a very thick line, size 10.", "code": ["SETPENSIZE [[10]]", "FD 80"], "extra": ["1", "100"],
         "explain": "SETPENSIZE 10 makes a thick line."},
        {"type": "code", "title": "Spot the bug: no number",
         "html": "<p>This code should draw a thick line. Press ▶ Run, read the yellow box, then fix line 1.</p>",
         "starter": ["SETPENSIZE", "FD 100"], "trace": ["FD 100"],
         "hint": "SETPENSIZE needs a number after it. Try 5.",
         "checks": [VALID, {"type": "pen_size", "min": 4, "label": "Uses a thick pen", "fail": "Use a pen size of 4 or more."}, shape("Draws a line 100 steps long", "Draw one line, 100 steps long.")],
         "solution": ["SETPENSIZE 5", "FD 100"]},
        {"type": "code", "title": "Your turn: thin then thick",
         "html": "<p>Draw a corner. Walk up <strong>80</strong> with a <strong>thin</strong> pen (size 1). Turn right, then walk <strong>80</strong> with a <strong>thick</strong> pen (size 10).</p>",
         "starter": [""], "trace": ["FD 80", "RT 90", "FD 80"],
         "hint": "SETPENSIZE 1, FD 80, RT 90, SETPENSIZE 10, FD 80.",
         "checks": [VALID, {"type": "pen_size", "min": 8, "label": "Has a thick line", "fail": "Use SETPENSIZE 10 before the second line."},
                    has(r"\bSET(PENSIZE|WIDTH|PW)\b", "Changes the pen size twice", "Use SETPENSIZE once for the thin line and once for the thick line.", 2),
                    shape("Draws a corner", "Your drawing is not a corner yet. Walk up 80, turn right, then walk 80.")],
         "solution": ["SETPENSIZE 1", "FD 80", "RT 90", "SETPENSIZE 10", "FD 80"]},
    ],
}

L4 = {
    "id": "hide-and-show-the-turtle",
    "title": "Hide and Show the Turtle",
    "summary": "Hide the turtle so you can see your drawing clearly, then show it again.",
    "steps": [
        {"type": "learn", "title": "Hide the turtle with HT",
         "html": "<p>Sometimes the turtle is in the way of your picture. <code>HIDETURTLE</code> hides it.</p><!--term-->"
                 "<p>The turtle is still there, and it still draws lines. You just cannot see it.</p>",
         "image": img("logo-hide-show.svg", "Two drawing areas with the same L-shaped line. In the first, the turtle is shown at the end of the line. In the second, HT has hidden the turtle, but the line is still drawn."),
         "code": ["HT", "FD 80", "RT 90", "FD 80"],
         "after": "<ul><li>Try it. The lines appear, but there is no turtle.</li></ul>",
         "terms": [{"word": "HIDETURTLE (HT)", "say": "Hides the turtle. It still draws.", "eg": "HT", "mark": "HT"}],
         "cheat": [{"code": "HT", "say": "Hides the turtle. It still draws. HIDETURTLE is the long name."}]},
        {"type": "learn", "title": "Show the turtle with ST",
         "html": "<p><code>SHOWTURTLE</code> brings the turtle back.</p><!--term-->"
                 "<p>A good plan is to hide the turtle while it draws, then show it at the end.</p>",
         "code": ["HT", "FD 60", "RT 90", "FD 60", "ST"],
         "after": "<ul><li>Try it. The turtle is hidden while it draws. It appears at the end.</li></ul>",
         "terms": [{"word": "SHOWTURTLE (ST)", "say": "Shows the turtle again.", "eg": "ST", "mark": "ST"}],
         "cheat": [{"code": "ST", "say": "Shows the turtle again. SHOWTURTLE is the long name."}],
         "remember": ["<strong>HT</strong> hides the turtle. <strong>ST</strong> shows it again.", "A hidden turtle still draws lines.",
                      "Hide the turtle to see your picture clearly."]},
        {"type": "quiz", "ask": "Which command shows the turtle again?", "options": ["ST", "HT", "PD", "HOME"], "answer": 0,
         "explain": "ST is show turtle. HT is hide turtle."},
        {"type": "quiz", "predict": True, "ask": "Predict what you will see. Choose your answer, then run it to check.", "code": ["HT", "FD 100", "RT 90", "FD 100"],
         "options": ["A corner, with no turtle", "A corner, with the turtle at the end", "Nothing at all", "A straight line"], "answer": 0,
         "explain": "The hidden turtle still draws. You see the corner, but not the turtle."},
        {"type": "quiz", "ask": "A hidden turtle cannot draw lines.", "options": ["True", "False"], "answer": 1,
         "explain": "False. A hidden turtle still draws. Only the pen being up stops the drawing."},
        {"type": "fill", "ask": "Hide the turtle to draw, then show it at the end.", "code": ["FD 80", "[[HT]]", "RT 90", "FD 80", "[[ST]]"], "extra": ["PU", "PD"],
         "explain": "HT hides the turtle, and ST shows it again."},
        {"type": "code", "title": "Spot the bug: the turtle is lost",
         "html": "<p>This code draws a corner, but the turtle is hidden at the end, so you cannot see where it stopped. Add a command so the turtle shows again.</p>",
         "starter": ["HT", "FD 100", "RT 90", "FD 100"], "trace": ["FD 100", "RT 90", "FD 100"],
         "hint": "Add ST on a new last line.",
         "checks": [VALID, has(r"\bST\b|\bSHOWTURTLE\b", "Shows the turtle at the end", "Use ST at the end to show the turtle again."), shape("Draws a corner", "Your drawing is not a corner yet.")],
         "solution": ["HT", "FD 100", "RT 90", "FD 100", "ST"]},
        {"type": "code", "title": "Your turn: a flag with a hidden turtle",
         "html": "<p>Hide the turtle, then draw a flag: walk up <strong>120</strong>, turn right and walk <strong>70</strong>, turn right and walk <strong>50</strong>. Show the turtle at the end.</p>",
         "starter": [""], "trace": ["FD 120", "RT 90", "FD 70", "RT 90", "FD 50"],
         "hint": "HT first, then FD 120, RT 90, FD 70, RT 90, FD 50, then ST.",
         "checks": [VALID, has(r"\bHT\b|\bHIDETURTLE\b", "Hides the turtle", "Use HT to hide the turtle."), has(r"\bST\b|\bSHOWTURTLE\b", "Shows the turtle at the end", "Use ST at the end."),
                    shape("Draws a flag", "Your drawing is not the same as the dotted lines. Go up 120, right 70, then down 50.")],
         "solution": ["HT", "FD 120", "RT 90", "FD 70", "RT 90", "FD 50", "ST"]},
    ],
}

SQ_FILL = ["SETFC yellow"] + SQUARE + ["PU", "RT 45", "FD 50", "FILL"]

L5 = {
    "id": "fill-a-shape",
    "title": "Fill a Shape",
    "summary": "Colour in a closed shape with SETFC and FILL.",
    "steps": [
        {"type": "learn", "title": "Pick a fill colour",
         "html": "<p>You can colour in a shape. First choose the colour with <code>SETFILLCOLOR</code>.</p><!--term-->"
                 "<p>It takes a colour the same way as <code>SETPC</code>: a name, a number or a list.</p>"
                 "<p>If you do not choose a fill colour, Logo uses the pen colour.</p>",
         "code": ["SETFC yellow"],
         "after": "<ul><li>Run it. Nothing is drawn yet. The colour is only chosen.</li><li>The next step uses it.</li></ul>",
         "terms": [{"word": "SETFILLCOLOR (SETFC)", "say": "Sets the colour that FILL uses.", "eg": "SETFC yellow", "mark": "yellow"}],
         "cheat": [{"code": "SETFC yellow", "say": "Chooses the fill colour. SETFILLCOLOR is the long name."}]},
        {"type": "learn", "title": "Step inside and FILL",
         "html": "<p><code>FILL</code> colours the space round the turtle, up to the lines.</p><!--term-->"
                 "<p>So the turtle must stand <strong>inside</strong> the shape. Follow the three steps in the picture.</p>"
                 "<ol><li>Draw the whole shape.</li><li>Lift the pen and step inside. Here, <code>PU</code>, <code>RT 45</code> and <code>FD 50</code> walk to the middle.</li><li>Use <code>FILL</code>.</li></ol>",
         "image": img("logo-fill-steps.svg", "Three drawing areas. 1: a square is drawn and the turtle is on its corner. 2: the turtle steps inside the square with PU, RT 45 and FD 50. 3: FILL colours the inside of the square yellow."),
         "code": SQ_FILL,
         "after": "<ul><li>Try it. The square is filled with yellow.</li><li>Change <code>yellow</code> to another colour and run it again.</li></ul>",
         "terms": [{"word": "FILL", "say": "Colours in the space round the turtle, up to the lines.", "eg": "FILL", "mark": "FILL"}],
         "cheat": [{"code": "PU RT 45 FD 50 FILL", "say": "Step inside a square of 100, then colour it in."}]},
        {"type": "learn", "title": "Close the shape first",
         "html": "<p>The colour spreads until it meets a line. If the shape has a gap, the colour leaks out through it.</p>"
                 "<p>This drawing has only three sides. See what happens.</p>",
         "image": img("logo-fill-leak.svg", "On the left, a closed square is filled yellow and the colour stays inside. On the right, a square with a gap in one side is filled, and the colour leaks out over the whole drawing area."),
         "code": ["SETFC orange", "FD 100", "RT 90", "FD 100", "RT 90", "FD 100", "PU", "RT 135", "FD 50", "FILL"],
         "after": "<ul><li>Try it. The colour leaks out of the gap and covers everything.</li><li>Add the missing side, then run it again.</li></ul>",
         "remember": ["<strong>SETFC</strong> chooses the fill colour. <strong>FILL</strong> colours the space round the turtle.", "Draw every side first. A gap lets the colour leak out.",
                      "Lift the pen and step <strong>inside</strong> the shape before you use FILL."]},
        {"type": "quiz", "ask": "Which command chooses the colour that FILL uses?", "options": ["SETFC", "SETPC", "SETPENSIZE", "SETBG"], "answer": 0,
         "explain": "SETFC sets the fill colour. SETPC sets the pen colour."},
        {"type": "quiz", "ask": "Why did the colour spread all over the screen?", "options": ["The shape had a gap", "The pen was too thin", "The turtle was hidden", "The fill colour was orange"], "answer": 0,
         "explain": "Colour spreads until it meets a line. A gap in the shape lets it leak out."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["SETFC blue"] + SQUARE + ["PU", "RT 45", "FD 50", "FILL"],
         "options": ["A filled blue square", "An empty square", "The whole screen blue", "A blue line"], "answer": 0,
         "explain": "The square is closed and the turtle is inside it, so the inside of the square turns blue."},
        {"type": "quiz", "ask": "The turtle can stand anywhere when it uses FILL.", "options": ["True", "False"], "answer": 1,
         "explain": "False. FILL colours the space round the turtle, so the turtle must be inside the shape."},
        {"type": "fill", "ask": "Fill the square with red.", "code": ["[[SETFC]] red"] + SQUARE + ["PU", "RT 45", "FD 50", "[[FILL]]"], "extra": ["SETPC", "PD"],
         "explain": "SETFC chooses red. FILL colours in the square."},
        {"type": "code", "title": "Spot the bug: the turtle is on the line",
         "html": "<p>This square should be filled with green, but nothing inside changes. Press ▶ Run, then fix the code. Where is the turtle when it uses FILL?</p>",
         "starter": ["SETFC green"] + SQUARE + ["FILL"], "trace": SQUARE,
         "hint": "Lift the pen and step inside the square before you use FILL. Try PU, RT 45, FD 50.",
         "checks": [VALID, {"type": "fills", "min": 1, "inside": [10, 10, 90, 90], "label": "Fills the inside of the square", "fail": "The turtle must be inside the square when it uses FILL."},
                    colour("green", "Fills with green", "Use SETFC green.", fills=True), shape("Draws a square", "Draw a square with sides of 100.")],
         "solution": ["SETFC green"] + SQUARE + ["PU", "RT 45", "FD 50", "FILL"]},
        {"type": "code", "title": "Your turn: a filled triangle",
         "html": "<p>Draw a triangle with three sides of <strong>100</strong>, turning right. Then fill it with <strong>orange</strong>. Tip: after the last turn, <code>PU</code>, <code>RT 30</code> and <code>FD 50</code> take the turtle inside.</p>",
         "starter": [""], "trace": TRIANGLE,
         "hint": "SETFC orange, then the triangle: FD 100, RT 120 three times. Then PU, RT 30, FD 50, FILL.",
         "checks": [VALID, shape("Draws a triangle", "Your drawing is not a triangle yet. Sides are 100, and each turn is RT 120."),
                    {"type": "fills", "min": 1, "inside": [0, 0, 90, 100], "label": "Fills the inside of the triangle", "fail": "Use FILL with the turtle inside the triangle."},
                    colour("orange", "Fills with orange", "Use SETFC orange.", fills=True)],
         "solution": ["SETFC orange"] + TRIANGLE + ["PU", "RT 30", "FD 50", "FILL"]},
    ],
}

PART1 = ["SETPC blue", "SETPENSIZE 5", "RT 90", "FD 30", "PU", "FD 20", "PD", "FD 30", "PU", "FD 20", "PD", "FD 30", "PU", "FD 20", "PD", "FD 30"]
PART1_TRACE = ["RT 90", "FD 30", "PU", "FD 20", "PD", "FD 30", "PU", "FD 20", "PD", "FD 30", "PU", "FD 20", "PD", "FD 30"]
WINDOW = ["SETPC brown", "SETPENSIZE 6", "SETFC skyblue"] + SQUARE + ["PU", "RT 45", "FD 50", "FILL"]

L6 = {
    "id": "section-3-quiz-and-project",
    "title": "Section 3 Quiz and Project",
    "summary": "Check what you know about the pen, then draw a coloured dashed line and a filled window.",
    "steps": [
        {"type": "learn", "title": "Section 3 review",
         "html": "<p>Time to check what you have learned in Section 3.</p><ol><li>Answer six quiz questions.</li>"
                 "<li>Fill in the gaps in two pieces of code.</li><li>Build the section project in two parts: a dashed line and a window.</li></ol>"
                 "<p>If you get stuck, go back to the lesson and read it again.</p>"},
        {"type": "quiz", "ask": "What does PU do?",
         "options": ["Lifts the pen, so the turtle does not draw", "Puts the pen down, so the turtle draws a line", "Moves the turtle up the screen without turning", "Rubs out lines as the turtle moves over them"], "answer": 0,
         "explain": "PU is pen up. The turtle can move, but it does not draw."},
        {"type": "quiz", "ask": "Which command makes the pen purple?", "options": ["SETPC purple", "SETFC purple", "PU purple", "HT purple"], "answer": 0,
         "explain": "SETPC sets the pen colour. SETFC sets the colour that FILL uses."},
        {"type": "quiz", "ask": "Which pen size draws the thickest line?", "options": ["10", "1", "3", "5"], "answer": 0,
         "explain": "A bigger number is a thicker line, so 10 is the thickest here."},
        {"type": "quiz", "predict": True, "ask": "Predict the drawing. Choose your answer, then run it to check.", "code": ["SETPC red", "FD 50", "PU", "FD 30", "PD", "SETPC blue", "FD 50"],
         "options": ["A red line, a gap, then a blue line", "A red line, then a blue line with no gap", "Two red lines", "Only a red line"], "answer": 0,
         "explain": "The turtle draws red, lifts the pen for the gap, then puts it down and draws blue."},
        {"type": "quiz", "ask": "Where should the turtle be when you use FILL?", "options": ["Inside a closed shape", "Outside the shape", "Hidden", "At the top of the screen"], "answer": 0,
         "explain": "FILL colours the space round the turtle, so it must be inside a closed shape."},
        {"type": "quiz", "ask": "SETFC changes the colour of lines that are already drawn.", "options": ["True", "False"], "answer": 1,
         "explain": "False. SETFC only chooses the colour for the next FILL."},
        {"type": "fill", "ask": "Draw a line, a gap, then a line.", "code": ["FD 40", "[[PU]]", "FD 20", "[[PD]]", "FD 40"], "extra": ["HT", "ST"],
         "explain": "PU makes the gap, and PD starts drawing again."},
        {"type": "fill", "ask": "Make the pen red, then draw a thick line.", "code": ["[[SETPC]] red", "[[SETPENSIZE]] 8", "FD 80"], "extra": ["SETFC", "HT"],
         "explain": "SETPC changes the pen colour. SETPENSIZE makes the line thick."},
        {"type": "learn", "title": "The project plan",
         "html": "<p>You will draw two things using everything from this section.</p>"
                 "<ol><li><strong>A dashed line</strong> with a thick blue pen.</li><li><strong>A window</strong> with a thick brown frame and a sky blue fill.</li></ol>"
                 "<p>Take your time and run your code often.</p>"},
        {"type": "code", "title": "Project part 1: a blue dashed line", "project": True,
         "html": "<p>Draw a dashed line going to the <strong>right</strong>.</p>"
                 "<ol><li>Set the pen to <strong>blue</strong> and the size to <strong>5</strong>.</li><li>Turn right.</li>"
                 "<li>Draw <strong>4 dashes</strong> of <strong>30</strong> steps, with gaps of <strong>20</strong> steps between them.</li></ol>"
                 "<p>Draw over the dotted lines.</p>",
         "starter": [""], "trace": PART1_TRACE,
         "hint": "SETPC blue, SETPENSIZE 5, RT 90. Then FD 30, PU, FD 20, PD, three times, and end with FD 30.",
         "checks": [VALID, colour("blue", "Uses a blue pen", "Use SETPC blue."), {"type": "pen_size", "min": 4, "label": "Uses a thick pen", "fail": "Use SETPENSIZE 5."},
                    has(r"\bPU\b|\bPENUP\b", "Lifts the pen for the gaps", "Use PU for every gap.", 3), has(r"\bPD\b|\bPENDOWN\b", "Puts the pen down after the gaps", "Use PD after every gap.", 3),
                    shape("Draws four dashes", "Your drawing is not the same as the dotted dashes. Dashes are 30, gaps are 20.")],
         "solution": PART1},
        {"type": "code", "title": "Project part 2: a filled window", "project": True,
         "html": "<p>Draw a window.</p>"
                 "<ol><li>Set the pen to <strong>brown</strong>, the size to <strong>6</strong>, and the fill colour to <strong>skyblue</strong>.</li>"
                 "<li>Draw a square with sides of <strong>100</strong>.</li><li>Lift the pen and step inside: <code>PU</code>, <code>RT 45</code>, <code>FD 50</code>.</li>"
                 "<li>Use <code>FILL</code>.</li></ol><p><strong>Extra challenge:</strong> change the colours to make a different window.</p>",
         "starter": [""], "trace": SQUARE,
         "hint": "SETPC brown, SETPENSIZE 6, SETFC skyblue. Then FD 100 RT 90 four times, then PU, RT 45, FD 50, FILL.",
         "checks": [VALID, colour("brown", "Has a brown frame", "Use SETPC brown."), {"type": "pen_size", "min": 5, "label": "Has a thick frame", "fail": "Use SETPENSIZE 6."},
                    shape("Draws a square frame", "Your drawing is not a square. Sides are 100, and every corner is RT 90."),
                    {"type": "fills", "min": 1, "inside": [10, 10, 90, 90], "label": "Fills the inside of the window", "fail": "Step inside the square and use FILL."},
                    colour("skyblue", "Fills with sky blue", "Use SETFC skyblue before FILL.", fills=True)],
         "solution": WINDOW},
    ],
}

(ROOT / "section-3.json").write_text(json.dumps({"lessons": [L1, L2, L3, L4, L5, L6]}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

course = json.loads((ROOT / "course.json").read_text(encoding="utf-8"))
for sec in course["sections"]:
    if sec["number"] == 3:
        sec["file"] = "section-3.json"
(ROOT / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("written")
