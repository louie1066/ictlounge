# Source of content/logo-course/section-7.json. Edit the JSON directly for small changes.
"""Writes content/logo-course/section-7.json (Logo Course, Section 7: Numbers, Variables and Random). Also sets "file" on section 7 in course.json.
The dotted outline is OFF by default ("outline": "off") on every task with a trace; the Show outline button turns it on.
Random drawings cannot be checked by shape, so the RANDOM tasks use valid, code_has, lines, colours and ends_at checks and have no trace."""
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


def ends(x, y, label, fail, heading=None):
    c = {"type": "ends_at", "x": x, "y": y, "label": label, "fail": fail}
    if heading is not None:
        c["heading"] = heading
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


def task(step):
    """A code task with a dotted target: the outline starts hidden (Section 5 on)."""
    step["outline"] = "off"
    return step


PREDICT = "Predict what the turtle draws. Choose your answer, then run it to check."

# ---------------------------------------------------------------- Lesson 1: maths in commands
L1 = {
    "id": "maths-in-commands",
    "title": "Maths in Your Commands",
    "summary": "Let Logo do the sums. Use plus, minus, times and divide in your commands, and learn which sum Logo does first.",
    "steps": [
        {"type": "learn", "title": "Logo can do sums",
         "html": "<p>Logo can do <strong>sums</strong> for you. Write a sum where a number goes.</p><!--term-->"
                 "<p>The sign <code>*</code> means <strong>times</strong>. <code>FD 20 * 3</code> goes forward 60.</p><!--term-->"
                 "<p>The sign <code>/</code> means <strong>divide</strong>. <code>FD 80 / 2</code> goes forward 40.</p><!--term-->"
                 "<p>Plus is <code>+</code> and minus is <code>-</code>. Put a space on each side of every sign.</p>",
         "image": img("logo-maths-signs.svg", "The four maths signs in Logo. Plus: FD 40 + 10 goes 50 steps. Minus: FD 40 - 10 goes 30 steps. Times is a star: FD 40 * 2 goes 80 steps. Divide is a slash: FD 40 / 2 goes 20 steps."),
         "code": ["FD 20 * 3", "RT 90", "FD 80 / 2", "RT 90", "FD 40 + 10", "RT 90", "FD 100 - 30"],
         "after": "<ul><li>Try it. The turtle draws four lines: 60, 40, 50 and 70 long.</li><li>Change some numbers and run it again.</li></ul>",
         "terms": [{"word": "Sum", "say": "A little piece of maths. Logo works out the answer first.", "eg": "FD 20 * 3", "mark": "20 * 3"},
                   {"word": "*", "say": "Times. 20 * 3 means 20 times 3.", "eg": "FD 20 * 3", "mark": "*"},
                   {"word": "/", "say": "Divide. 80 / 2 means 80 shared into 2 equal parts.", "eg": "FD 80 / 2", "mark": "/"}],
         "cheat": [{"code": "FD 20 * 3", "say": "Logo works out 20 times 3, so the turtle goes 60."}, {"code": "FD 80 / 2", "say": "Logo works out 80 divided by 2, so the turtle goes 40."}]},
        {"type": "learn", "title": "Sums for turning",
         "html": "<p>Sums work for turns too. In Section 4 you learned that the turn for a shape is 360 divided by the number of sides.</p>"
                 "<p>Now Logo can do that sum for you: <code>RT 360 / 7</code>.</p>"
                 "<p>360 / 7 is not a whole number. It is about 51.4. Logo does not mind. It keeps every digit, so the shape still closes.</p>"
                 + grownup("<p>A shape with 7 sides has no whole-number turn, so it is hard to draw with plain numbers. Letting Logo divide means any number of sides works.</p>"),
         "image": img("logo-maths-turn.svg", "The code REPEAT 7 [FD 60 RT 360 / 7] draws a seven sided shape. 360 divided by 7 is about 51.4, and seven turns of 51.4 make one full turn, so the shape closes."),
         "code": ["REPEAT 7 [FD 60 RT 360 / 7]"],
         "after": "<ul><li>Try it. A shape with 7 sides closes up.</li><li>Change both 7s to 9. Now the shape has 9 sides.</li></ul>",
         "cheat": [{"code": "RT 360 / 7", "say": "Turns by 360 divided by 7. Use it for a shape with 7 sides."}]},
        {"type": "learn", "title": "Which sum goes first?",
         "html": "<p>What is <code>FD 20 + 10 * 4</code>? Logo does <strong>times</strong> and <strong>divide</strong> before plus and minus.</p>"
                 "<p>So Logo works out 10 * 4 = 40 first. Then it adds 20. The turtle goes 60.</p>"
                 "<p>You can change the order with <strong>round brackets</strong>. Logo does the sum inside the brackets first.</p><!--term-->"
                 "<p><code>FD (20 + 10) * 4</code> works out 20 + 10 = 30 first. Then 30 * 4 = 120.</p>",
         "image": img("logo-maths-order.svg", "FD 20 + 10 * 4 does the times first: 10 times 4 is 40, then 20 plus 40 is 60. FD (20 + 10) * 4 does the brackets first: 30 times 4 is 120."),
         "code": ["FD 20 + 10 * 4", "RT 90", "FD (20 + 10) * 4"],
         "after": "<ul><li>Try it. The first line is 60 long. The second line is 120 long.</li><li>Take the brackets away from the last line. How long is it now?</li></ul>",
         "terms": [{"word": "Brackets", "say": "Round brackets ( ) make Logo do the sum inside them first.", "eg": "FD (20 + 10) * 4", "mark": "(20 + 10)"}],
         "cheat": [{"code": "FD (20 + 10) * 4", "say": "Brackets first: 20 + 10 is 30, then 30 * 4 is 120."}],
         "remember": ["Logo can do sums where a number goes: <code>+</code> <code>-</code> <code>*</code> <code>/</code>.", "Put a space on each side of the sign.",
                      "Times and divide go <strong>before</strong> plus and minus. Round brackets go first of all.", "<code>RT 360 / 7</code> lets Logo work out the turn for any shape."]},
        {"type": "quiz", "ask": "What does FD 20 * 3 do?", "options": ["Goes forward 60", "Goes forward 23", "Goes forward 17", "Goes forward 20, three times"], "answer": 0,
         "explain": "The * sign means times. 20 times 3 is 60."},
        {"type": "quiz", "ask": "Which sign means divide?", "options": ["/", "*", "+", "-"], "answer": 0,
         "explain": "The / sign means divide. The * sign means times."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["REPEAT 4 [FD 30 + 10 * 3 RT 90]"],
         "options": ["A square with sides of 60", "A square with sides of 120", "A square with sides of 70", "Logo shows a mistake"], "answer": 0,
         "explain": "Logo does 10 * 3 = 30 first. Then it adds 30 + 30. The sides are 60 long."},
        {"type": "quiz", "ask": "RT 360 / 6 turns the turtle 360 degrees.", "options": ["True", "False"], "answer": 1,
         "explain": "False. 360 / 6 is 60, so the turtle turns 60 degrees."},
        {"type": "quiz", "ask": "How far does RT 360 / 8 turn the turtle?", "options": ["45 degrees", "8 degrees", "360 degrees", "2880 degrees"], "answer": 0,
         "explain": "360 divided by 8 is 45."},
        {"type": "quiz", "ask": "Which one makes Logo add 10 and 5 first, and then times the answer by 2?", "options": ["FD (10 + 5) * 2", "FD 10 + 5 * 2", "FD 10 + (5 * 2)", "FD 10 * 2 + 5"], "answer": 0,
         "explain": "The brackets make Logo do 10 + 5 first. That is 15. Then 15 * 2 is 30."},
        {"type": "fill", "ask": "Draw an octagon. Let Logo work out the turn.", "code": ["REPEAT 8 [FD 40 RT [[360]] [[/]] 8]"], "extra": ["*", "45"],
         "explain": "The turn is 360 divided by the number of sides. An octagon has 8 sides."},
        task({"type": "code", "title": "Spot the bug: no corners",
              "html": "<p>This code should draw a pentagon, but the turtle only draws one long line. Press ▶ Run, then fix the code.</p>",
              "starter": ["REPEAT 5 [FD 35 RT 360 * 5]"], "trace": ["REPEAT 5 [FD 35 RT 72]"],
              "hint": "The turn should be 360 divided by 5. Which sign means divide?",
              "checks": [VALID, has(r"360\s*/\s*5", "Divides 360 by 5 for the turn", "Use the divide sign: RT 360 / 5."), shape("Draws a pentagon", "Your drawing is not a pentagon with sides of 35 yet.")],
              "solution": ["REPEAT 5 [FD 35 RT 360 / 5]"]}),
        task({"type": "code", "title": "Your turn: nine sides",
              "html": "<p>Draw a shape with <strong>9</strong> sides. Each side is <code>15 * 4</code> long. Let Logo work out the turn with a sum.</p>",
              "starter": [""], "trace": ["REPEAT 9 [FD 60 RT 40]"],
              "hint": "REPEAT 9 [FD 15 * 4 RT 360 / 9]",
              "checks": [VALID, has(r"360\s*/\s*9", "Uses 360 / 9 for the turn", "Use RT 360 / 9 so that Logo works out the turn."),
                         has(r"\b(15\s*\*\s*4|4\s*\*\s*15)\b", "Uses 15 * 4 for the side", "Write the side as a sum: FD 15 * 4."), shape("Draws a shape with 9 sides of 60", "Your drawing is not a 9-sided shape with sides of 60 yet.")],
              "solution": ["REPEAT 9 [FD 15 * 4 RT 360 / 9]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 2: variables
L2 = {
    "id": "variables",
    "title": "Variables: Boxes with Names",
    "summary": "Keep a number in a box with a name. Use MAKE to fill the box, and use the number again and again.",
    "steps": [
        {"type": "learn", "title": "A box with a name",
         "html": "<p>A <strong>variable</strong> is a box with a name. It keeps a number safe for you.</p><!--term-->"
                 "<p><code>MAKE</code> makes the box and puts a number in it. Put a quote mark <code>\"</code> before the name.</p><!--term-->"
                 "<p>To use the number, write a colon <code>:</code> before the name. <code>:size</code> means the number in the box called size.</p><!--term-->"
                 "<p>You met <code>:size</code> in procedures. A <code>MAKE</code> box is one that you make yourself. It works in your whole program.</p>",
         "image": img("logo-variable-box.svg", "MAKE \"size 50 makes a box called size that holds the number 50. FD :size takes the number out of the box, so the turtle goes forward 50."),
         "code": ["MAKE \"size 50", "REPEAT 4 [FD :size RT 90]", "REPEAT 3 [FD :size RT 120]"],
         "after": "<ul><li>Try it. A square and a triangle, both with sides of 50.</li><li>Change 50 to 100 in the first line. Both shapes grow!</li></ul>",
         "terms": [{"word": "Variable", "say": "A box with a name that keeps a number.", "eg": "MAKE \"size 50", "mark": "\"size"},
                   {"word": "MAKE", "say": "Makes a variable and puts a number in it. Put a quote mark before the name.", "eg": "MAKE \"size 50", "mark": "MAKE"},
                   {"word": ":size", "say": "A colon and a name gives you the number in the box.", "eg": "FD :size", "mark": ":size"}],
         "cheat": [{"code": "MAKE \"size 50", "say": "Makes a variable called size and puts 50 in it."}, {"code": "FD :size", "say": "Goes forward by the number in size."}]},
        {"type": "learn", "title": "Change what is in the box",
         "html": "<p>You can change the number in a box. Use <code>MAKE</code> again with the same name.</p>"
                 "<p><code>MAKE \"size :size + 10</code> takes the number out, adds 10 and puts the new number back.</p><!--term-->"
                 "<p>Put this inside a <code>REPEAT</code>, and the number grows every time round.</p>",
         "image": img("logo-variable-change.svg", "MAKE \"size :size + 10 takes the number 50 out of the box called size, adds 10 and puts 60 back in the box."),
         "code": ["MAKE \"size 20", "REPEAT 5 [REPEAT 4 [FD :size RT 90] MAKE \"size :size + 10]"],
         "after": "<ul><li>Try it. Five squares, each 10 bigger than the one before.</li><li>Change <code>+ 10</code> to <code>+ 20</code>. The squares are further apart.</li></ul>",
         "terms": [{"word": "Change a variable", "say": "Takes the number out, adds 10, and puts the new number back.", "eg": "MAKE \"size :size + 10", "mark": ":size + 10"}],
         "cheat": [{"code": "MAKE \"size :size + 10", "say": "Adds 10 to the number in size."}]},
        {"type": "learn", "title": "Two variables",
         "html": "<p>You can have as many variables as you like. Give each one a name that says what it keeps.</p>"
                 "<p>This code uses <code>sides</code> and <code>size</code>. To draw a different shape, you change only two numbers.</p>"
                 "<p>Names are made of letters, with no spaces. Capital letters do not matter: <code>:Size</code> and <code>:size</code> are the same box.</p>",
         "image": img("logo-two-variables.svg", "The same code with two variables draws a hexagon when sides is 6 and size is 50, and an octagon when sides is 8 and size is 36."),
         "code": ["MAKE \"sides 6", "MAKE \"size 50", "REPEAT :sides [FD :size RT 360 / :sides]"],
         "after": "<ul><li>Try it. A hexagon.</li><li>Change 6 to 8 and 50 to 36. Now it is an octagon.</li></ul>",
         "remember": ["A <strong>variable</strong> is a box with a name. <code>MAKE \"size 50</code> puts 50 in it.", "Write a colon to use the number: <code>:size</code>.",
                      "<code>MAKE \"size :size + 10</code> changes the number in the box.", "Choose names that say what the number is."]},
        {"type": "quiz", "ask": "Which command puts 30 in a variable called speed?", "options": ["MAKE \"speed 30", "MAKE :speed 30", "MAKE speed 30", "SET \"speed 30"], "answer": 0,
         "explain": "The name has a quote mark before it. The colon is only for taking the number out."},
        {"type": "quiz", "ask": "The variable size holds 70. What does FD :size do?", "options": ["Goes forward 70", "Goes forward 0", "Writes the word size", "Shows a mistake"], "answer": 0,
         "explain": ":size gives the number in the box, which is 70."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle does. Choose your answer, then run it to check.", "code": ["MAKE \"n 30", "MAKE \"n :n * 2", "FD :n", "LABEL :n"],
         "options": ["Draws a line of 60 and writes 60", "Draws a line of 30 and writes 30", "Draws a line of 32 and writes 32", "Draws a line of 60 and writes the word n"], "answer": 0,
         "explain": "n starts as 30. Then 30 * 2 is 60, and 60 goes back in the box. FD :n goes 60, and LABEL :n writes the number 60."},
        {"type": "quiz", "ask": "You write MAKE :size 50 to make a variable.", "options": ["True", "False"], "answer": 1,
         "explain": "False. MAKE needs a quote mark: MAKE \"size 50. The colon is for using the number."},
        {"type": "quiz", "ask": "After MAKE \"n 5 and then MAKE \"n :n + 1, what is in the box n?", "options": ["6", "5", "1", "51"], "answer": 0,
         "explain": "Logo takes out 5, adds 1 and puts 6 back in the box."},
        {"type": "quiz", "ask": "Why is a variable good for the size of a drawing?", "options": ["You change one number and the whole drawing changes", "You type one number and the turtle picks the colour for you", "The number saves itself, so you never need to save your code", "The turtle draws faster because it has less code to read"], "answer": 0,
         "explain": "Every :size in your code uses the same box. Change the number in the box once, and they all change."},
        {"type": "fill", "ask": "Draw a square with sides of 80. Keep the size in a variable.", "code": ["[[MAKE]] \"size 80", "REPEAT 4 [FD [[:size]] RT 90]"], "extra": ["SET", ":side"],
         "explain": "MAKE puts 80 in the box called size. :size takes the number out again."},
        task({"type": "code", "title": "Spot the bug: the missing quote mark",
              "html": "<p>This code should draw a square with sides of 70, but Logo shows a mistake. Press ▶ Run, read the yellow Fix this box, then fix the code.</p>",
              "starter": ["MAKE size 70", "REPEAT 4 [FD :size RT 90]"], "trace": ["REPEAT 4 [FD 70 RT 90]"],
              "hint": "MAKE needs a quote mark before the name: MAKE \"size 70.",
              "checks": [VALID, has(r"\bMAKE\s+\"size\b", "Makes the variable with a quote mark", "Write MAKE \"size 70 with a quote mark before the name."), shape("Draws a square with sides of 70", "Your drawing is not a square with sides of 70 yet.")],
              "solution": ["MAKE \"size 70", "REPEAT 4 [FD :size RT 90]"]}),
        task({"type": "code", "title": "Your turn: a pentagon from two variables",
              "html": "<p>Make two variables: <code>sides</code> with 5 in it, and <code>size</code> with 60 in it. Use them to draw a pentagon.</p>"
                      "<p>Remember: the turn is <code>360 / :sides</code>.</p>",
              "starter": [""], "trace": ["REPEAT 5 [FD 60 RT 72]"],
              "hint": "MAKE \"sides 5, then MAKE \"size 60, then REPEAT :sides [FD :size RT 360 / :sides].",
              "checks": [VALID, has(r"\bMAKE\s+\"", "Makes two variables with MAKE", "Use MAKE two times: one for sides and one for size.", 2),
                         has(r"\bREPEAT\s+:", "Uses the sides variable after REPEAT", "Write REPEAT :sides so the number of sides comes from the box."),
                         has(r"\bFD\s+:", "Uses the size variable with FD", "Write FD :size so the length comes from the box."), shape("Draws a pentagon with sides of 60", "Your drawing is not a pentagon with sides of 60 yet.")],
              "solution": ["MAKE \"sides 5", "MAKE \"size 60", "REPEAT :sides [FD :size RT 360 / :sides]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 3: REPCOUNT
L3 = {
    "id": "repcount",
    "title": "REPCOUNT: Counting the Loops",
    "summary": "Find out which time round a REPEAT you are on, and use the number to make steps grow and colours change.",
    "steps": [
        {"type": "learn", "title": "Which time round is it?",
         "html": "<p>A <code>REPEAT</code> goes round and round. <code>REPCOUNT</code> tells you which time round it is.</p><!--term-->"
                 "<p>The first time round, REPCOUNT is 1. The second time, it is 2. And so on.</p>"
                 "<p>REPCOUNT only works inside the <code>[ ]</code> of a REPEAT.</p>",
         "image": img("logo-repcount-counter.svg", "REPEAT 4 [LABEL REPCOUNT FD 40]: REPCOUNT is 1 the first time round, 2 the second time, 3 the third time and 4 the fourth time."),
         "code": ["REPEAT 4 [LABEL REPCOUNT FD 40]"],
         "after": "<ul><li>Try it. The turtle writes 1, 2, 3 and 4 as it walks up.</li><li>Change <code>FD 40</code> to <code>FD 30</code>.</li></ul>",
         "terms": [{"word": "REPCOUNT", "say": "The number of the time round the loop. It starts at 1.", "eg": "FD REPCOUNT * 10", "mark": "REPCOUNT"}],
         "cheat": [{"code": "REPCOUNT", "say": "The number of the time round the loop: 1, then 2, then 3 ..."}]},
        {"type": "learn", "title": "Growing steps",
         "html": "<p>Use REPCOUNT in a sum, and every time round is different.</p>"
                 "<p><code>FD REPCOUNT * 8</code> goes 8, then 16, then 24 ... Each step is longer, so the turtle spirals out.</p>",
         "image": img("logo-repcount-spiral.svg", "REPEAT 20 [FD REPCOUNT * 8 RT 90]: the first step is 8, then 16, then 24 and so on up to 160, so the turtle draws a square spiral that grows."),
         "code": ["REPEAT 20 [FD REPCOUNT * 8 RT 90]"],
         "after": "<ul><li>Try it. A square spiral.</li><li>Change <code>RT 90</code> to <code>RT 120</code>. The spiral has three corners now.</li></ul>",
         "cheat": [{"code": "FD REPCOUNT * 8", "say": "Each time round the step is longer: 8, 16, 24 ..."}]},
        {"type": "learn", "title": "Colours with REPCOUNT",
         "html": "<p>REPCOUNT can be a colour number too.</p>"
                 "<p><code>SETPC REPCOUNT</code> uses colour 1 the first time, colour 2 the second time, and so on.</p>"
                 + grownup("<p>REPCOUNT is a loop counter, like <code>i</code> in a for loop in Python. When one REPEAT is inside another, REPCOUNT counts the inside one.</p>"),
         "image": img("logo-repcount-colours.svg", "REPEAT 5 [SETPC REPCOUNT FD 100 BK 100 RT 72] draws five spokes. The first time the colour number is 1, which is blue, then 2 green, 3 cyan, 4 red and 5 magenta."),
         "code": ["REPEAT 5 [SETPC REPCOUNT FD 100 BK 100 RT 72]"],
         "after": "<ul><li>Try it. Five spokes, each a different colour.</li><li>Make the spokes thicker. Add <code>SETPENSIZE 5</code> at the start.</li></ul>",
         "cheat": [{"code": "SETPC REPCOUNT", "say": "Uses colour number 1, then 2, then 3 ... each time round."}],
         "remember": ["<code>REPCOUNT</code> is the number of the time round a REPEAT. It starts at 1.", "It only works inside the <code>[ ]</code> of a REPEAT.",
                      "Use it in sums, like <code>FD REPCOUNT * 8</code>, so every time round is different.", "<code>SETPC REPCOUNT</code> uses a different colour each time round."]},
        {"type": "quiz", "ask": "What is REPCOUNT the first time round a REPEAT?", "options": ["1", "0", "The number after REPEAT", "10"], "answer": 0,
         "explain": "REPCOUNT starts at 1. It goes up by 1 each time round."},
        {"type": "quiz", "ask": "In REPEAT 6 [FD REPCOUNT * 10 RT 60], how far does the turtle go the third time round?", "options": ["30", "10", "60", "3"], "answer": 0,
         "explain": "REPCOUNT is 3 the third time round. 3 * 10 is 30."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["REPEAT 4 [FD REPCOUNT * 20 RT 90]"],
         "options": ["Four lines that get longer", "A square", "Four lines of the same length", "One long line"], "answer": 0,
         "explain": "REPCOUNT is 1, 2, 3 and then 4. The steps are 20, 40, 60 and 80. The lines get longer, so the turtle does not come back to the start."},
        {"type": "quiz", "ask": "You can use REPCOUNT outside a REPEAT.", "options": ["True", "False"], "answer": 1,
         "explain": "False. REPCOUNT only works inside the [ ] of a REPEAT."},
        {"type": "quiz", "ask": "In REPEAT 5 [SETPC REPCOUNT FD 50 RT 72], which pen colour is used the second time round?", "options": ["Colour number 2", "Colour number 5", "Red", "The same colour as the first time"], "answer": 0,
         "explain": "REPCOUNT is 2 the second time round, so SETPC 2 is used. Colour 2 is green."},
        {"type": "quiz", "ask": "Why is REPCOUNT useful?", "options": ["It lets each time round the loop be a little different", "It lets you choose how many times the loop is going to repeat", "It makes each time round the loop run faster than the last one", "It lets the loop stop early when the drawing reaches the edge"], "answer": 0,
         "explain": "Use REPCOUNT in a sum, and every time round changes a little."},
        {"type": "fill", "ask": "Draw a spiral that grows.", "code": ["REPEAT 15 [FD [[REPCOUNT]] * 8 RT [[90]]]"], "extra": ["FD", "120"],
         "explain": "REPCOUNT gets bigger each time round, so the steps get longer."},
        task({"type": "code", "title": "Spot the bug: the same square again",
              "html": "<p>This code should draw a spiral that grows. But it only draws the same small square again and again. Press ▶ Run, then fix the code.</p>",
              "starter": ["REPEAT 15 [FD 8 RT 90]"], "trace": ["REPEAT 15 [FD REPCOUNT * 8 RT 90]"],
              "hint": "Each step should be longer than the one before. Use REPCOUNT in a sum with FD.",
              "checks": [VALID, has(r"\bREPCOUNT\b", "Uses REPCOUNT", "Use REPCOUNT in a sum, like FD REPCOUNT * 8."), shape("Draws a growing spiral", "Your drawing is not the growing spiral yet. Each step should be 8 times the time round.")],
              "solution": ["REPEAT 15 [FD REPCOUNT * 8 RT 90]"]}),
        task({"type": "code", "title": "Your turn: a colour fan",
              "html": "<p>Draw <strong>5 spokes</strong> from the middle. Make each spoke a different colour with <code>SETPC REPCOUNT</code>.</p>"
                      "<p>Each spoke goes out 100 and comes back. Use <code>RT 360 / 5</code> to turn between the spokes.</p>",
              "starter": [""], "trace": ["REPEAT 5 [SETPC REPCOUNT FD 100 BK 100 RT 72]"],
              "hint": "REPEAT 5 [SETPC REPCOUNT FD 100 BK 100 RT 360 / 5]",
              "checks": [VALID, has(r"\bSETPC\s+REPCOUNT\b", "Uses SETPC REPCOUNT", "Write SETPC REPCOUNT inside the REPEAT."), colours_min(5, "Draws 5 different colours", "Each spoke needs its own colour. Use SETPC REPCOUNT."),
                         shape("Draws five spokes of 100", "Your drawing is not five spokes of 100 yet. Go out 100, come back 100, then turn 72.")],
              "solution": ["REPEAT 5 [SETPC REPCOUNT FD 100 BK 100 RT 360 / 5]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 4: RANDOM
DOTS = ["SETPENSIZE 8", "REPEAT 12 [", "  MAKE \"x RANDOM 300", "  MAKE \"x :x - 150", "  MAKE \"y RANDOM 300", "  MAKE \"y :y - 150", "  PU", "  SETXY :x :y", "  PD", "  FD 1", "]"]
BAD_DOTS = ["SETPENSIZE 8", "REPEAT 15 [", "  PU", "  SETXY RANDOM 300 RANDOM 300", "  PD", "  FD 1", "]"]
GOOD_DOTS = ["SETPENSIZE 8", "REPEAT 15 [", "  PU", "  SETXY RANDOM 300 - 150 RANDOM 300 - 150", "  PD", "  FD 1", "]"]
BURST = ["REPEAT 12 [", "  SETH RANDOM 360", "  SETPC 8 + RANDOM 8", "  MAKE \"len RANDOM 100", "  FD :len", "  BK :len", "]"]

L4 = {
    "id": "random",
    "title": "RANDOM: Let Logo Choose",
    "summary": "Let Logo pick numbers for you. Use RANDOM for lengths, colours, places and directions, so every drawing is a surprise.",
    "steps": [
        {"type": "learn", "title": "Let Logo choose",
         "html": "<p><code>RANDOM</code> picks a number for you. You do not know which one it will pick!</p><!--term-->"
                 "<p><code>RANDOM 10</code> picks a whole number from <strong>0 up to 9</strong>. It never picks 10.</p><!--term-->"
                 "<p>Press ▶ Run again and again. The drawing is different each time.</p>",
         "image": img("logo-random-pick.svg", "RANDOM 10 picks one number from 0 up to 9. It never picks 10. Each time you press Run it may pick a different number, like 7 the first time and 2 the second time."),
         "code": ["REPEAT 6 [FD RANDOM 100 RT 60]"],
         "after": "<ul><li>Try it. Press ▶ Run three times. Is the drawing the same?</li><li>The lines are different lengths every time, from 0 to 99.</li></ul>",
         "terms": [{"word": "RANDOM", "say": "Picks a number for you. You cannot know which one.", "eg": "FD RANDOM 100", "mark": "RANDOM"},
                   {"word": "Range", "say": "All the numbers that RANDOM can pick, from the smallest to the biggest.", "eg": "RANDOM 10", "mark": "RANDOM 10"}],
         "cheat": [{"code": "RANDOM 10", "say": "Picks a number from 0 up to 9."}, {"code": "FD RANDOM 100", "say": "Goes forward by a random number of steps."}]},
        {"type": "learn", "title": "Random colours",
         "html": "<p>There are 16 pen colours, numbered 0 to 15. <code>SETPC RANDOM 16</code> picks one of them.</p>"
                 "<p>Watch out! Colour 7 is <strong>white</strong>. A white line on a white screen cannot be seen, so a side may look missing.</p>",
         "image": img("logo-random-colours.svg", "The sixteen pen colours numbered 0 to 15. SETPC RANDOM 16 picks one of them. Colour 7 is white, so it cannot be seen on a white screen."),
         "code": ["REPEAT 8 [SETPC RANDOM 16 FD 60 RT 45]"],
         "after": "<ul><li>Try it. An octagon with random colours. Run it again.</li><li>Sometimes a side is missing. That side was colour 7, white.</li>"
                  "<li>Try <code>SETPC 8 + RANDOM 8</code>. It picks only colours 8 to 15, so there is no white and no black.</li></ul>",
         "cheat": [{"code": "SETPC RANDOM 16", "say": "Picks a random pen colour from 0 to 15."}]},
        {"type": "learn", "title": "Random places",
         "html": "<p>The screen goes from about -200 to 200. But RANDOM never gives a minus number.</p>"
                 "<p>Here is a trick. Pick a number from 0 to 299. Then take away 150. Now the number is from -150 to 149.</p>"
                 "<p>Do the same for y. Then jump to the place with <code>SETXY</code>.</p>",
         "image": img("logo-random-range.svg", "MAKE \"x RANDOM 300 picks a number from 0 to 299. MAKE \"x :x - 150 takes away 150, so x is now from -150 to 149 and places can be left or right of the middle."),
         "code": DOTS,
         "after": "<ul><li>Try it. Twelve fat dots land in random places.</li><li>Run it again. The dots move.</li></ul>",
         "cheat": [{"code": "MAKE \"x RANDOM 300", "say": "Picks x from 0 to 299."}, {"code": "MAKE \"x :x - 150", "say": "Takes away 150, so x is from -150 to 149."}]},
        {"type": "learn", "title": "Keep a random number",
         "html": "<p>Each time you write <code>RANDOM</code>, Logo picks a <strong>new</strong> number.</p>"
                 "<p><code>FD RANDOM 100</code> and then <code>BK RANDOM 100</code> would go out and back by two different numbers. The turtle would not get home!</p>"
                 "<p>Keep the number in a variable and use it twice. And <code>SETH RANDOM 360</code> points the turtle a random way.</p>",
         "image": img("logo-random-keep.svg", "Two separate RANDOM numbers go out and back different distances, so the turtle does not get home. One RANDOM kept in a variable called len and used twice takes the turtle out and back home."),
         "code": ["REPEAT 10 [SETH RANDOM 360 MAKE \"len RANDOM 100 FD :len BK :len]"],
         "after": "<ul><li>Try it. Ten spokes, each pointing a random way and a random length.</li><li>The turtle comes back to the middle each time, because both steps use <code>:len</code>.</li></ul>",
         "cheat": [{"code": "SETH RANDOM 360", "say": "Points the turtle a random way."}],
         "remember": ["<code>RANDOM 10</code> picks a whole number from 0 up to 9. It is different each time you run.", "<code>SETPC RANDOM 16</code> picks any of the 16 colours. Colour 7 is white!",
                      "Take away to move the numbers: <code>RANDOM 300</code> then <code>- 150</code> gives -150 to 149.", "To use a random number twice, keep it in a variable."]},
        {"type": "quiz", "ask": "Which numbers can RANDOM 5 pick?", "options": ["0, 1, 2, 3 and 4", "1, 2, 3, 4 and 5", "0 to 5", "Only 5"], "answer": 0,
         "explain": "RANDOM 5 picks a whole number from 0 up to 4. It never picks 5."},
        {"type": "quiz", "ask": "Which command gives the pen a random colour?", "options": ["SETPC RANDOM 16", "SETPC RANDOM", "RANDOM SETPC 16", "SETPC 16 RANDOM"], "answer": 0,
         "explain": "RANDOM 16 picks a number from 0 to 15, and SETPC uses it as the colour number."},
        {"type": "quiz", "predict": True, "ask": "Predict what you will see if you press Run two times. Choose your answer, then run it to check.", "code": ["REPEAT 5 [FD RANDOM 100 RT 72]"],
         "options": ["A different drawing each time", "The same drawing each time", "A perfect pentagon each time", "Nothing at all"], "answer": 0,
         "explain": "The lengths are random, so Logo picks new lengths every time you press Run."},
        {"type": "quiz", "ask": "RANDOM 10 can give the number 10.", "options": ["True", "False"], "answer": 1,
         "explain": "False. RANDOM 10 picks from 0 up to 9."},
        {"type": "quiz", "ask": "RANDOM 300 gives 0 to 299. What do you do to make x go from -150 to 149?", "options": ["Take away 150", "Add 150", "Times it by 150", "Divide it by 150"], "answer": 0,
         "explain": "Taking away 150 moves the numbers down. 0 becomes -150, and 299 becomes 149."},
        {"type": "quiz", "ask": "Why can a line vanish when you use SETPC RANDOM 16 on a white screen?", "options": ["Colour 7 is white", "Colour 0 is invisible", "RANDOM is broken", "The pen runs out"], "answer": 0,
         "explain": "RANDOM 16 can pick 7, which is white. A white line on a white screen cannot be seen."},
        {"type": "fill", "ask": "Draw six sides. Each side is a random length up to 80.", "code": ["REPEAT 6 [FD [[RANDOM]] 80 RT [[60]]]"], "extra": ["REPCOUNT", "90"],
         "explain": "RANDOM 80 picks a length from 0 to 79. Six turns of 60 make a full turn."},
        task({"type": "code", "title": "Spot the bug: all in one corner",
              "html": "<p>This code should put 15 dots all over the screen. But the dots are all in the top right corner, and some are off the screen. Press ▶ Run, then fix the code.</p>"
                      "<p>Remember: RANDOM never gives a minus number.</p>",
              "starter": BAD_DOTS,
              "hint": "Take 150 away from both RANDOM numbers: SETXY RANDOM 300 - 150 RANDOM 300 - 150.",
              "checks": [VALID, has(r"-\s*\d", "Takes a number away from x and from y", "Take 150 away from the x number and from the y number, so that dots can be left of and below the middle.", 2),
                         lines_min(10, "Draws the dots", "The code should draw 15 dots. Keep the REPEAT 15 and the FD 1.")],
              "solution": GOOD_DOTS}),
        task({"type": "code", "title": "Your turn: a starburst",
              "html": "<p>Make a <strong>starburst</strong>. Draw <strong>12</strong> spokes from the middle. Each spoke:</p>"
                      "<ul><li>points a random way with <code>SETH RANDOM 360</code></li><li>has a random length up to 100, kept in a variable</li>"
                      "<li>goes out, and comes back to the middle</li><li>has a random colour from <code>SETPC 8 + RANDOM 8</code></li></ul>",
              "starter": [""],
              "hint": "REPEAT 12 [SETH RANDOM 360, SETPC 8 + RANDOM 8, MAKE \"len RANDOM 100, FD :len, BK :len]. Put each command on its own line inside the brackets.",
              "checks": [VALID, has(r"\bREPEAT\b", "Uses REPEAT", "Use REPEAT 12 to draw 12 spokes."), has(r"\bSETH\s+RANDOM\s+360\b", "Points each spoke a random way", "Use SETH RANDOM 360 to point the turtle a random way."),
                         has(r"\bSETPC\b[^\n]*\bRANDOM\b", "Picks a random colour", "Use SETPC with RANDOM to pick a colour, like SETPC 8 + RANDOM 8."),
                         ends(0, 0, "Comes back to the middle", "The turtle should finish in the middle. Keep the random length in a variable, and use it for FD and for BK."),
                         lines_min(8, "Draws the spokes", "Draw 12 spokes. Some may be very short, but most should show.")],
              "solution": BURST}),
    ],
}

# ---------------------------------------------------------------- Lesson 5: IF and IFELSE
L5 = {
    "id": "if",
    "title": "Make a Choice: IF and IFELSE",
    "summary": "Ask a question with IF, choose between two things with IFELSE, and toss a coin with RANDOM 2.",
    "steps": [
        {"type": "learn", "title": "Ask a question",
         "html": "<p><code>IF</code> asks a question. If the answer is yes, Logo runs the commands inside <code>[ ]</code>. If the answer is no, Logo skips them.</p><!--term-->"
                 "<p>To ask a question, use one of these signs: <code>&gt;</code> means <strong>bigger than</strong>, <code>&lt;</code> means <strong>smaller than</strong>, and <code>=</code> means <strong>the same as</strong>.</p><!--term-->",
         "image": img("logo-if-question.svg", "IF asks a question. In IF :size > 50 [SETPC red], if the answer to is :size more than 50 is yes, SETPC red runs. If the answer is no, the commands in the square brackets are skipped."),
         "code": ["MAKE \"size 80", "IF :size > 50 [SETPC red]", "REPEAT 4 [FD :size RT 90]"],
         "after": "<ul><li>Try it. The square is red, because 80 is more than 50.</li><li>Change 80 to 30. The answer is now no, so the pen stays black.</li></ul>",
         "terms": [{"word": "IF", "say": "Asks a question. It runs the commands in [ ] only if the answer is yes.", "eg": "IF :size > 50 [SETPC red]", "mark": "IF"},
                   {"word": "> < =", "say": "Signs that ask a question. &gt; is bigger than. &lt; is smaller than. = is the same as.", "eg": "IF :size > 50", "mark": ">"}],
         "cheat": [{"code": "IF :size > 50 [SETPC red]", "say": "Runs the commands in [ ] only if size is more than 50."}, {"code": "> < =", "say": "Bigger than, smaller than, the same as. They ask a question."}]},
        {"type": "learn", "title": "Two choices",
         "html": "<p><code>IFELSE</code> has <strong>two</strong> lists. Logo runs the first list if the answer is yes. It runs the second list if the answer is no.</p><!--term-->"
                 "<p>Only one of the two lists runs. Never both.</p>"
                 "<p>In this code, REPCOUNT is in the question. The first 4 sides are red, and the last 4 sides are blue.</p>",
         "image": img("logo-ifelse-fork.svg", "IFELSE chooses one of two lists. If the answer to is :size more than 50 is yes, SETPC red runs. If it is no, SETPC blue runs. Then the program carries on with the next command."),
         "code": ["REPEAT 8 [IFELSE REPCOUNT < 5 [SETPC red] [SETPC blue] FD 40 RT 45]"],
         "after": "<ul><li>Try it. The first 4 sides are red and the last 4 sides are blue.</li><li>Change 5 to 3. How many red sides are there now?</li></ul>",
         "terms": [{"word": "IFELSE", "say": "Chooses between two lists. The first runs if yes. The second runs if no.", "eg": "IFELSE :size > 50 [SETPC red] [SETPC blue]", "mark": "IFELSE"}],
         "cheat": [{"code": "IFELSE :size > 50 [SETPC red] [SETPC blue]", "say": "Runs the first list if yes, and the second list if no."}]},
        {"type": "learn", "title": "Toss a coin",
         "html": "<p>Logo can toss a coin. <code>RANDOM 2</code> picks 0 or 1.</p>"
                 "<p>Ask if it is 0. If yes, do one thing. If no, do another thing.</p>"
                 "<p>Now your drawing makes its own choices!</p>"
                 + grownup("<p>In Logo, one equals sign asks &ldquo;are these the same?&rdquo; In many other languages, such as Python, that question is written with two: <code>==</code>. A single <code>=</code> there puts a value in a variable.</p>"),
         "image": img("logo-coin-toss.svg", "A coin toss in Logo. RANDOM 2 picks 0 or 1. If it picks 0 the pen turns red. If it picks 1 the pen turns blue."),
         "code": ["REPEAT 10 [IFELSE RANDOM 2 = 0 [SETPC red] [SETPC blue] FD 30 RT 36]"],
         "after": "<ul><li>Try it. Each side is red or blue, chosen by the coin.</li><li>Press ▶ Run again and again. The colours change every time.</li></ul>",
         "cheat": [{"code": "IFELSE RANDOM 2 = 0 [SETPC red] [SETPC blue]", "say": "Tosses a coin: red for 0, blue for 1."}],
         "remember": ["<code>IF</code> runs the commands in [ ] only when the answer is yes.", "<code>&gt;</code> is bigger than, <code>&lt;</code> is smaller than and <code>=</code> is the same as.",
                      "<code>IFELSE</code> has two lists. Only one of them runs.", "<code>RANDOM 2</code> picks 0 or 1, so it can toss a coin."]},
        {"type": "quiz", "ask": "The variable n holds 3. What does IF :n > 5 [FD 50] do?", "options": ["Nothing. The commands in [ ] are skipped", "The turtle moves forward 50 because n is a number", "The turtle moves forward 3, the value held in n", "Logo shows a message because n is less than 5"], "answer": 0,
         "explain": "Is 3 more than 5? No. So Logo skips the commands in [ ]."},
        {"type": "quiz", "ask": "Which sign means smaller than?", "options": ["<", ">", "=", "*"], "answer": 0,
         "explain": "< means smaller than. > means bigger than, and = means the same as."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"n 10", "IFELSE :n > 5 [SETPC red] [SETPC blue]", "REPEAT 4 [FD 60 RT 90]"],
         "options": ["A red square", "A blue square", "A black square", "No square at all"], "answer": 0,
         "explain": "Is 10 more than 5? Yes. So the first list runs and the pen turns red."},
        {"type": "quiz", "ask": "IFELSE runs both of its lists every time.", "options": ["True", "False"], "answer": 1,
         "explain": "False. IFELSE runs only one list. The first list runs for yes, and the second list runs for no."},
        {"type": "quiz", "ask": "Which numbers can RANDOM 2 pick?", "options": ["0 and 1", "1 and 2", "0, 1 and 2", "Only 2"], "answer": 0,
         "explain": "RANDOM 2 picks from 0 up to 1. That makes it good for tossing a coin."},
        {"type": "quiz", "ask": "In REPEAT 6 [IFELSE REPCOUNT < 4 [SETPC red] [SETPC blue] FD 50 RT 60], how many sides are red?", "options": ["3", "4", "6", "2"], "answer": 0,
         "explain": "REPCOUNT is 1, 2 and 3 for the first three sides. Each of those is smaller than 4, so they are red."},
        {"type": "fill", "ask": "Draw a red square if the size is more than 50.", "code": ["MAKE \"size 70", "IF :size [[>]] 50 [SETPC [[red]]]", "REPEAT 4 [FD :size RT 90]"], "extra": ["<", "blue"],
         "explain": "70 is more than 50, so the pen turns red."},
        task({"type": "code", "title": "Spot the bug: the square should be red",
              "html": "<p>This code should draw a <strong>red</strong> square, because the size is <strong>smaller</strong> than 50. But the square is black. Press ▶ Run, then fix the code.</p>",
              "starter": ["MAKE \"size 30", "IF :size > 50 [SETPC red]", "REPEAT 4 [FD :size RT 90]"], "trace": ["REPEAT 4 [FD 30 RT 90]"],
              "hint": "Is 30 more than 50? No. Change the sign so the question is: is size smaller than 50?",
              "checks": [VALID, has(r"\bIF(ELSE)?\s+:size\s*<=?\s*\d+", "Asks if size is smaller than a number", "Change the sign so the question is :size < 50."), colour("red", "Draws the square in red", "The pen should turn red. Is the question answered yes?"),
                         shape("Draws a square with sides of 30", "Your drawing is not a square with sides of 30 yet.")],
              "solution": ["MAKE \"size 30", "IF :size < 50 [SETPC red]", "REPEAT 4 [FD :size RT 90]"]}),
        task({"type": "code", "title": "Your turn: a half and half hexagon",
              "html": "<p>Draw a hexagon with sides of 60. Use <code>IFELSE</code> and <code>REPCOUNT</code> to make the first <strong>3</strong> sides red and the last <strong>3</strong> sides blue.</p>",
              "starter": [""], "trace": ["REPEAT 6 [FD 60 RT 60]"],
              "hint": "REPEAT 6 [IFELSE REPCOUNT < 4 [SETPC red] [SETPC blue] FD 60 RT 60]",
              "checks": [VALID, has(r"\bIFELSE\b", "Uses IFELSE", "Use IFELSE to choose between red and blue."), has(r"\bREPCOUNT\b", "Uses REPCOUNT in the question", "Ask a question with REPCOUNT, like REPCOUNT < 4."),
                         colour("red", "Has red sides", "The first 3 sides should be red."), colour("blue", "Has blue sides", "The last 3 sides should be blue."),
                         shape("Draws a hexagon with sides of 60", "Your drawing is not a hexagon with sides of 60 yet.")],
              "solution": ["REPEAT 6 [IFELSE REPCOUNT < 4 [SETPC red] [SETPC blue] FD 60 RT 60]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 6: quiz and project
PIECE = ["TO PIECE", "  PD", "  SETH RANDOM 360", "  FD 12", "  PU", "END"]
LOOP_START = ["SETBG black", "SETPENSIZE 8", "PU", "REPEAT 30 ["]
PLACE = ["  MAKE \"x RANDOM 300", "  MAKE \"x :x - 150", "  MAKE \"y RANDOM 300", "  MAKE \"y :y - 150", "  SETXY :x :y", "  PIECE", "]"]
PART1 = PIECE + LOOP_START + ["  SETPC 8 + RANDOM 8"] + PLACE
PART2 = PIECE + LOOP_START + ["  SETPENSIZE 2 + REPCOUNT / 3", "  SETPC 8 + RANDOM 8", "  IF RANDOM 5 = 0 [SETPC white]"] + PLACE

L6 = {
    "id": "section-7-quiz-and-project",
    "title": "Section 7 Quiz and Project",
    "summary": "Check what you know about sums, variables, REPCOUNT, RANDOM and IF, then make a burst of confetti.",
    "steps": [
        {"type": "learn", "title": "Section 7 review",
         "html": "<p>Time to check what you have learned in Section 7.</p><ol><li>Answer six quiz questions.</li>"
                 "<li>Fill in the gaps in two pieces of code.</li><li>Build the section project in two parts: Confetti.</li></ol>"
                 "<p>If you get stuck, go back to the lesson and read it again.</p>"},
        {"type": "quiz", "ask": "What is FD 12 * 5 the same as?", "options": ["FD 60", "FD 17", "FD 7", "FD 125"], "answer": 0,
         "explain": "The * sign means times. 12 times 5 is 60."},
        {"type": "quiz", "ask": "Which command puts 40 in a variable called side?", "options": ["MAKE \"side 40", "MAKE :side 40", "MAKE side 40", "SET \"side 40"], "answer": 0,
         "explain": "MAKE needs a quote mark before the name."},
        {"type": "quiz", "ask": "In REPEAT 4 [FD REPCOUNT * 10 RT 90], how far does the turtle go the second time round?", "options": ["20", "10", "40", "2"], "answer": 0,
         "explain": "REPCOUNT is 2 the second time round. 2 * 10 is 20."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["MAKE \"a 10", "MAKE \"a :a + 20", "FD :a * 2"],
         "options": ["A line of 60", "A line of 20", "A line of 40", "A line of 30"], "answer": 0,
         "explain": "a starts as 10. Then 10 + 20 makes 30. :a * 2 is 60, so the turtle goes forward 60."},
        {"type": "quiz", "ask": "What can RANDOM 8 pick?", "options": ["0 up to 7", "1 up to 8", "0 up to 8", "Only 8"], "answer": 0,
         "explain": "RANDOM 8 picks a whole number from 0 up to 7."},
        {"type": "quiz", "ask": "IFELSE runs only one of its two lists.", "options": ["True", "False"], "answer": 0,
         "explain": "True. The first list runs for yes. The second list runs for no."},
        {"type": "fill", "ask": "Draw a hexagon. Let Logo work out the turn.", "code": ["REPEAT [[6]] [FD 50 RT 360 [[/]] 6]"], "extra": ["*", "60"],
         "explain": "A hexagon has 6 sides. The turn is 360 divided by 6."},
        {"type": "fill", "ask": "Make the pen a random colour from 8 to 15.", "code": ["SETPC [[8]] + [[RANDOM]] 8", "FD 60"], "extra": ["16", "REPCOUNT"],
         "explain": "RANDOM 8 picks 0 to 7. Adding 8 makes it 8 to 15."},
        {"type": "learn", "title": "The project plan",
         "html": "<p>You will make a burst of <strong>Confetti</strong>: many little coloured pieces on a dark screen.</p>"
                 "<ol><li><strong>Part 1:</strong> place 30 pieces in random places, with random colours and random directions.</li>"
                 "<li><strong>Part 2:</strong> make the pieces grow fatter with <code>REPCOUNT</code>, and turn about one piece in five white with <code>IF</code>.</li></ol>",
         "image": img("logo-confetti.svg", "The Confetti project: many short coloured strips scattered over a black screen, each in a random place, a random colour and pointing a random way. About one in five strips is white.")},
        task({"type": "code", "title": "Project part 1: random confetti", "project": True,
              "html": "<p>The helper <code>PIECE</code> is ready in the box. It draws one short piece of confetti pointing a random way, and then lifts the pen.</p>"
                      "<p>Write your code <strong>under</strong> the helper:</p>"
                      "<ol><li>Set a black background with <code>SETBG black</code>, and a fat pen with <code>SETPENSIZE 8</code>.</li><li>Lift the pen with <code>PU</code>.</li>"
                      "<li>Use <code>REPEAT 30 [ ... ]</code> to make 30 pieces. Each time round:</li></ol>"
                      "<ul><li>pick a colour with <code>SETPC 8 + RANDOM 8</code></li><li>pick x with <code>MAKE \"x RANDOM 300</code>, then take away 150 with <code>MAKE \"x :x - 150</code></li>"
                      "<li>do the same for y</li><li>jump with <code>SETXY :x :y</code>, then call <code>PIECE</code></li></ul>",
              "starter": PIECE,
              "hint": "SETBG black, SETPENSIZE 8, PU, then REPEAT 30 [ SETPC 8 + RANDOM 8, MAKE \"x RANDOM 300, MAKE \"x :x - 150, the same for y, SETXY :x :y, PIECE ].",
              "checks": [VALID, bg("Sets a background colour", "Use SETBG black to make the dark screen."), has(r"\bREPEAT\b", "Uses REPEAT", "Use REPEAT 30 to make 30 pieces."),
                         has(r"\bRANDOM\b", "Uses RANDOM for the colour, x and y", "Use RANDOM for the colour, for x and for y.", 4),
                         has(r"-\s*\d", "Takes numbers away so pieces can be anywhere", "Take 150 away from x and from y, so that pieces can be left of and below the middle.", 2),
                         has(r"\bSETXY\b", "Uses SETXY to jump to each place", "Use SETXY :x :y to jump to each place."),
                         proc("PIECE", "Calls PIECE for every piece", "Call PIECE inside the REPEAT, once for each piece.", inputs=0, used=20),
                         lines_min(20, "Draws many pieces", "Draw at least 20 pieces. Use REPEAT 30."), colours_min(3, "Uses at least 3 colours", "The pieces should have different colours. Use SETPC 8 + RANDOM 8 inside the REPEAT, and press Run again.")],
              "solution": PART1}),
        task({"type": "code", "title": "Project part 2: growing pieces and lucky white ones", "project": True,
              "html": "<p>Your confetti from part 1 is in the box. Make two changes <strong>inside the REPEAT</strong>:</p>"
                      "<ol><li><strong>Growing pieces:</strong> on the first line inside the REPEAT, add <code>SETPENSIZE 2 + REPCOUNT / 3</code>. The first pieces are thin and the last pieces are fat.</li>"
                      "<li><strong>Lucky white pieces:</strong> on the line after <code>SETPC 8 + RANDOM 8</code>, add <code>IF RANDOM 5 = 0 [SETPC white]</code>. About one piece in five turns white.</li></ol>"
                      "<p><strong>Extra challenge:</strong> change <code>30</code> to <code>60</code> for more confetti.</p>",
              "starter": PART1,
              "hint": "Inside the REPEAT: SETPENSIZE 2 + REPCOUNT / 3 first. After the SETPC line: IF RANDOM 5 = 0 [SETPC white].",
              "checks": [VALID, has(r"\bSETPENSIZE\b[^\n]*\bREPCOUNT\b", "Sets the pen size with REPCOUNT", "Inside the REPEAT, write SETPENSIZE 2 + REPCOUNT / 3 so the pieces grow."),
                         has(r"\bIF\s+RANDOM\s+5\s*=\s*0\s*\[\s*SETPC\s+(white|7)\s*\]", "Turns about one piece in five white", "Write IF RANDOM 5 = 0 [SETPC white] after the line that picks the colour."),
                         proc("PIECE", "Calls PIECE for every piece", "Call PIECE inside the REPEAT, once for each piece.", inputs=0, used=20),
                         lines_min(20, "Draws many pieces", "Draw at least 20 pieces. Use REPEAT 30."), colours_min(3, "Uses at least 3 colours", "The pieces should have different colours. Press Run again if you were unlucky.")],
              "solution": PART2}),
    ],
}

(ROOT / "section-7.json").write_text(json.dumps({"lessons": [L1, L2, L3, L4, L5, L6]}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

course = json.loads((ROOT / "course.json").read_text(encoding="utf-8"))
for sec in course["sections"]:
    if sec["number"] == 7:
        sec["file"] = "section-7.json"
(ROOT / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("written")
