# Source of content/logo-course/section-5.json. Edit the JSON directly for small changes.
"""Writes content/logo-course/section-5.json (Logo Course, Section 5: Procedures). Also sets "file" on section 5 in course.json.
From Section 5 on the dotted outline is OFF by default ("outline": "off") on every task with a trace; the Show outline button turns it on."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content" / "logo-course"


def img(name, alt):
    return {"src": f"logo-course/{name}", "alt": alt, "width": 640, "height": 480}


VALID = {"type": "valid", "label": "Runs with no mistakes", "fail": "Logo found a mistake. Read the yellow Fix this box under the drawing."}


def shape(label="Draws the picture you were asked for", fail="Your drawing is not the same as the picture yet. Check your numbers and turns. You can press Show outline to see the target."):
    return {"type": "shape", "label": label, "fail": fail}


def has(pattern, label, fail, n=None):
    c = {"type": "code_has", "pattern": pattern, "label": label, "fail": fail}
    if n:
        c["min"] = n
    return c


def proc(name, label, fail, inputs=None, used=None):
    c = {"type": "proc", "name": name, "label": label, "fail": fail}
    if inputs is not None:
        c["inputs"] = inputs
    if used:
        c["used"] = used
    return c


def back_home(label="Puts the turtle back where it started", fail="Tidy up at the end of the procedure, so the turtle finishes where it began, facing up."):
    return {"type": "ends_at", "x": 0, "y": 0, "heading": 0, "label": label, "fail": fail}


def grownup(text):
    return f'<aside class="lc-grownup"><p class="lc-grownup-title">Grown-up corner</p>{text}</aside>'


def task(step):
    """A code task with a dotted target: the outline starts hidden (Section 5 on)."""
    step["outline"] = "off"
    return step


SQ_DEF = ["TO SQUARE", "  REPEAT 4 [FD 50 RT 90]", "END"]
TRI80 = ["TO TRIANGLE", "  REPEAT 3 [FD 80 RT 120]", "END", "TRIANGLE"]
SQ40 = ["TO SQUARE", "  REPEAT 4 [FD 40 RT 90]", "END"]
HOP60 = ["TO HOP", "  PU RT 90 FD 60 LT 90 PD", "END"]

L1 = {
    "id": "to-and-end",
    "title": "TO and END",
    "summary": "Teach the turtle a new word with TO and END, then use your new word to draw a square.",
    "steps": [
        {"type": "learn", "title": "Your own new word",
         "html": "<p>Logo knows lots of words, like <code>FD</code>, <code>RT</code> and <code>REPEAT</code>.</p>"
                 "<p>You can teach the turtle a <strong>new word</strong> of your own. A new word is called a <strong>procedure</strong>.</p><!--term-->"
                 "<p><code>TO</code> starts the new word. The name comes next.</p><!--term-->"
                 "<p>Then write the commands. Finish with <code>END</code> on its own line.</p><!--term-->",
         "image": img("logo-procedure-parts.svg", "A procedure in four parts. TO starts the new word. SQUARE is its name. REPEAT 4 [FD 50 RT 90] is the commands. END finishes the procedure."),
         "code": SQ_DEF,
         "after": "<ul><li>Try it. Nothing is drawn!</li><li>The turtle has only <strong>learned</strong> the word. You have not <strong>used</strong> it yet.</li></ul>",
         "terms": [{"word": "Procedure", "say": "A new word that you teach the turtle.", "eg": "TO SQUARE", "mark": "SQUARE"},
                   {"word": "TO", "say": "Starts a procedure. The name of the new word comes next.", "eg": "TO SQUARE", "mark": "TO"},
                   {"word": "END", "say": "Finishes a procedure. It goes on its own line.", "eg": "END", "mark": "END"}],
         "cheat": [{"code": "TO SQUARE", "say": "Starts a new word called SQUARE. Write its commands on the next lines."}, {"code": "END", "say": "Finishes the new word."}]},
        {"type": "learn", "title": "Now use the word",
         "html": "<p>To make the turtle <strong>do</strong> your word, write its name. This is called <strong>calling</strong> the procedure.</p><!--term-->"
                 "<p>Write <code>SQUARE</code> on a new line after <code>END</code>.</p>",
         "image": img("logo-procedure-learn-use.svg", "Step 1, teach the word: TO SQUARE, REPEAT 4 [FD 50 RT 90], END. The paper is empty, because nothing is drawn yet. Step 2, use the word: SQUARE. The turtle draws a square."),
         "code": SQ_DEF + ["SQUARE"],
         "after": "<ul><li>Try it. The turtle draws a square.</li><li>SQUARE is not a word Logo knew before. You taught it!</li></ul>",
         "terms": [{"word": "Call", "say": "Use the name of a procedure to make the turtle do it.", "eg": "SQUARE", "mark": "SQUARE"}],
         "cheat": [{"code": "SQUARE", "say": "Calls your procedure. The turtle does what you taught it."}]},
        {"type": "learn", "title": "Choose a good name",
         "html": "<p>A name can have letters and numbers. It cannot have spaces or signs.</p>"
                 "<p>You cannot use a word that Logo already knows, like <code>FD</code>.</p>"
                 "<p>Choose a name that says what the procedure draws.</p>",
         "image": img("logo-procedure-names.svg", "Names that work: SQUARE, BIGBOX and HOUSE2. Names that do not work: FD, because Logo knows it already, MY HOUSE, because it has a space, and HOUSE!, because it has a sign."),
         "code": TRI80,
         "after": "<ul><li>Try it. The turtle uses your word <code>TRIANGLE</code>.</li><li>Change the name to <code>TRI</code> in both places. It still works.</li></ul>",
         "remember": ["A <strong>procedure</strong> is a new word that you teach the turtle.", "<code>TO</code> starts it and <code>END</code> finishes it.",
                      "<strong>Call</strong> a procedure by writing its name.", "Write <code>TO ... END</code> first. Then call it."]},
        {"type": "quiz", "ask": "Which word starts a new procedure?", "options": ["TO", "END", "REPEAT", "CALL"], "answer": 0,
         "explain": "TO starts a procedure, and the name of your new word comes next."},
        {"type": "quiz", "ask": "What does the turtle do when it reads TO SQUARE ... END?", "options": ["Learns the word SQUARE, but draws nothing yet", "Draws a square straight away and then stops", "Writes the word SQUARE on the drawing screen", "Runs a SQUARE command that was saved before"], "answer": 0,
         "explain": "TO ... END only teaches the word. The turtle draws when you call it by writing SQUARE."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["TO TRIANGLE", "  REPEAT 3 [FD 60 RT 120]", "END", "TRIANGLE"],
         "options": ["A triangle", "A square", "Nothing", "A mistake"], "answer": 0,
         "explain": "The last line calls TRIANGLE, so the turtle draws what it was taught: a triangle."},
        {"type": "quiz", "ask": "After you write TO SQUARE ... END, the turtle draws a square straight away.", "options": ["True", "False"], "answer": 1,
         "explain": "False. TO ... END only teaches the word. The turtle draws when you call SQUARE."},
        {"type": "fill", "ask": "Teach the turtle the word BOX, then use it.", "code": ["[[TO]] BOX", "  REPEAT 4 [FD 60 RT 90]", "[[END]]", "BOX"], "extra": ["REPEAT", "BEGIN"],
         "explain": "TO starts the new word and END finishes it. The last line calls BOX."},
        task({"type": "code", "title": "Spot the bug: no END",
              "html": "<p>This code should teach the word <code>SQUARE</code> and then draw a square, but Logo finds a mistake. Press ▶ Run, read the yellow box, then fix the code.</p>",
              "starter": ["TO SQUARE", "  REPEAT 4 [FD 50 RT 90]", "", "SQUARE"], "trace": SQ_DEF + ["SQUARE"],
              "hint": "Every TO needs an END on its own line, after the commands.",
              "checks": [VALID, proc("SQUARE", "Teaches SQUARE and calls it", "Teach the word with TO and END, then call it by writing SQUARE.", used=True), shape("Draws a square", "Your drawing is not a square yet.")],
              "solution": SQ_DEF + ["SQUARE"]}),
        task({"type": "code", "title": "Your turn: teach TRIANGLE",
              "html": "<p>Teach the turtle the word <code>TRIANGLE</code>. It draws a triangle with sides of <strong>80</strong>, turning right with <code>RT 120</code>.</p>"
                      "<p>Then call <code>TRIANGLE</code> once, to draw it.</p>",
              "starter": [""], "trace": TRI80,
              "hint": "TO TRIANGLE, then REPEAT 3 [FD 80 RT 120], then END. Write TRIANGLE on the last line.",
              "checks": [VALID, proc("TRIANGLE", "Teaches TRIANGLE and calls it", "Write TO TRIANGLE ... END, then call it by writing TRIANGLE on its own line.", used=True),
                         shape("Draws a triangle", "Your drawing is not the same as the triangle. Sides are 80, and each turn is RT 120.")],
              "solution": TRI80}),
    ],
}

L2 = {
    "id": "use-it-again",
    "title": "Use It Again and Again",
    "summary": "Call your procedure as often as you like, use it inside REPEAT, and change it in one place to change every picture.",
    "steps": [
        {"type": "learn", "title": "Call it again and again",
         "html": "<p>Once the turtle knows a word, you can use it as many times as you like.</p>"
                 "<p>Here the turtle knows two words. <code>SQUARE</code> draws a square. <code>HOP</code> lifts the pen, jumps to the right and puts the pen down.</p>"
                 "<p>Using the same procedure again and again is called <strong>reusing</strong> it.</p><!--term-->",
         "image": img("logo-squares-in-row.svg", "The code SQUARE, HOP, SQUARE, HOP, SQUARE draws three squares in a row. HOP lifts the pen, jumps to the right and puts the pen down, so nothing is drawn between the squares."),
         "code": SQ40 + HOP60 + ["SQUARE", "HOP", "SQUARE", "HOP", "SQUARE"],
         "after": "<ul><li>Try it. The turtle draws three squares in a row.</li><li><code>HOP</code> is a procedure too. It moves the turtle, but it draws nothing.</li></ul>",
         "terms": [{"word": "Reuse", "say": "Use the same procedure again and again.", "eg": "SQUARE HOP SQUARE HOP SQUARE", "mark": "SQUARE HOP SQUARE"}],
         "cheat": [{"code": "SQUARE HOP SQUARE", "say": "Words you teach can be used one after another, again and again."}]},
        {"type": "learn", "title": "A procedure inside REPEAT",
         "html": "<p>Your own word works inside <code>REPEAT</code>, just like <code>FD</code> or <code>RT</code>.</p>"
                 "<p>This is the ring of squares from Section 4. Now the code is short and easy to read.</p>",
         "image": img("logo-procedure-in-repeat.svg", "Two ways to draw a ring of 8 squares. On the left, a REPEAT 4 inside a REPEAT 8 is hard to read. On the right, REPEAT 8 [SQUARE RT 45] is easy to read. Both draw the same ring."),
         "code": SQ_DEF + ["REPEAT 8 [SQUARE RT 45]"],
         "after": "<ul><li>Try it. 8 squares make a ring.</li><li>Change the code to draw a ring of 6 squares. What turn do you need?</li></ul>",
         "cheat": [{"code": "REPEAT 8 [SQUARE RT 45]", "say": "Your own word works inside REPEAT: a ring of 8 squares."}]},
        {"type": "learn", "title": "Change it in one place",
         "html": "<p>Here is the best thing about procedures.</p>"
                 "<p>If you change the commands inside <code>TO SQUARE</code>, <strong>every</strong> SQUARE changes at once.</p>"
                 "<p>You change one number in one place, not lots of numbers in lots of places.</p>"
                 + grownup("<p>Writing an idea once, then using it by name, is a big idea in programming. It saves typing, and it makes mistakes easier to find and fix, "
                           "because there is only one place to look.</p>"),
         "image": img("logo-change-once.svg", "Before: TO SQUARE has FD 50, and three squares are drawn. After: FD 50 is changed to FD 30 in one place, and all three squares get smaller."),
         "code": ["TO SQUARE", "  REPEAT 4 [FD 30 RT 90]", "END"] + HOP60 + ["SQUARE", "HOP", "SQUARE", "HOP", "SQUARE"],
         "after": "<ul><li>Try it. The three squares are small.</li><li>Change <code>FD 30</code> to <code>FD 45</code> and run it again. All three squares get bigger.</li></ul>",
         "remember": ["Once taught, a procedure can be used <strong>again and again</strong>.", "A procedure works inside <code>REPEAT</code>.",
                      "Change a procedure in <strong>one place</strong>, and every call changes."]},
        {"type": "quiz", "ask": "Why do programmers use procedures?", "options": ["They write the commands once and use them many times", "They make the turtle draw faster", "They make the drawing screen bigger", "They stop the turtle turning"], "answer": 0,
         "explain": "A procedure saves typing. You write the commands once, then call the word whenever you need it."},
        {"type": "quiz", "ask": "Which line draws a ring of 6 squares with the SQUARE procedure?", "options": ["REPEAT 6 [SQUARE RT 60]", "REPEAT 6 [SQUARE] RT 60", "REPEAT 60 [SQUARE RT 6]", "SQUARE 6 RT 60"], "answer": 0,
         "explain": "6 squares, and the turn between them is 360 ÷ 6 = 60. The turn must be inside the brackets."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["TO SQUARE", "  REPEAT 4 [FD 40 RT 90]", "END", "TO HOP", "  PU RT 90 FD 70 LT 90 PD", "END", "SQUARE", "HOP", "SQUARE"],
         "options": ["Two squares side by side", "Two squares on top of each other", "One square", "Two squares joined by a line"], "answer": 0,
         "explain": "HOP jumps the turtle to the right without drawing, so the second square is drawn next to the first one."},
        {"type": "quiz", "ask": "To use SQUARE three times, you must write TO SQUARE three times.", "options": ["True", "False"], "answer": 1,
         "explain": "False. Write TO SQUARE once. Then call SQUARE as many times as you like."},
        {"type": "fill", "ask": "Draw a ring of 6 squares.", "code": SQ_DEF + ["REPEAT [[6]] [SQUARE RT [[60]]]"], "extra": ["8", "45"],
         "explain": "6 squares, and 360 ÷ 6 = 60."},
        task({"type": "code", "title": "Spot the bug: only one square",
              "html": "<p>This code should draw three squares in a row, but only one square shows. Press ▶ Run, then fix the code.</p>",
              "starter": SQ40 + HOP60 + ["SQUARE", "SQUARE", "SQUARE"], "trace": SQ40 + HOP60 + ["SQUARE", "HOP", "SQUARE", "HOP", "SQUARE"],
              "hint": "The squares are drawn on top of each other. Put HOP between the squares.",
              "checks": [VALID, proc("HOP", "Uses HOP between the squares", "Put HOP between the squares, so the turtle jumps to a new place.", used=2),
                         shape("Draws three squares in a row", "Your drawing is not three squares in a row yet.")],
              "solution": SQ40 + HOP60 + ["SQUARE", "HOP", "SQUARE", "HOP", "SQUARE"]}),
        task({"type": "code", "title": "Your turn: a ring of triangles",
              "html": "<p>Teach the turtle the word <code>TRIANGLE</code>, with sides of <strong>60</strong> and turns of <code>RT 120</code>.</p>"
                      "<p>Then use it inside <code>REPEAT</code> to draw a ring of <strong>6</strong> triangles. Turn <strong>60</strong> after each triangle.</p>",
              "starter": [""], "trace": ["TO TRIANGLE", "  REPEAT 3 [FD 60 RT 120]", "END", "REPEAT 6 [TRIANGLE RT 60]"],
              "hint": "Write TO TRIANGLE ... END first. Then REPEAT 6 [TRIANGLE RT 60].",
              "checks": [VALID, proc("TRIANGLE", "Calls TRIANGLE 6 times", "Teach TRIANGLE with TO and END, then call it inside REPEAT 6.", used=6),
                         has(r"\bREPEAT\b", "Uses REPEAT in the procedure and for the ring", "Use REPEAT to draw the triangle, and REPEAT again for the ring.", 2),
                         shape("Draws a ring of 6 triangles", "Your drawing is not the same as the ring of triangles. Triangles of 60, and a turn of 60 between them.")],
              "solution": ["TO TRIANGLE", "  REPEAT 3 [FD 60 RT 120]", "END", "REPEAT 6 [TRIANGLE RT 60]"]}),
    ],
}

SQ60 = ["TO SQUARE", "  REPEAT 4 [FD 60 RT 90]", "END"]
TRI60 = ["TO TRIANGLE", "  REPEAT 3 [FD 60 RT 120]", "END"]
HOUSE_UNTIDY = ["TO HOUSE", "  SQUARE", "  FD 60", "  RT 30", "  TRIANGLE", "END"]
HOUSE_TIDY = ["TO HOUSE", "  SQUARE", "  FD 60", "  RT 30", "  TRIANGLE", "  LT 30", "  BK 60", "END"]
HOP80 = ["TO HOP", "  PU RT 90 FD 80 LT 90 PD", "END"]
TOWER = SQ_DEF + ["TO TOWER", "  SQUARE", "  FD 50", "  SQUARE", "  FD 50", "  SQUARE", "  BK 100", "END", "TOWER"]

L3 = {
    "id": "procedures-inside-procedures",
    "title": "Procedures Inside Procedures",
    "summary": "Build a bigger procedure from smaller ones: HOUSE uses SQUARE and TRIANGLE, then tidies up so the turtle is back where it began.",
    "steps": [
        {"type": "learn", "title": "Build big from small",
         "html": "<p>A procedure can use other procedures.</p>"
                 "<p>A small procedure that a bigger one uses is called a <strong>helper</strong>.</p><!--term-->"
                 "<p><code>HOUSE</code> has two helpers. <code>SQUARE</code> draws the walls and <code>TRIANGLE</code> draws the roof.</p>"
                 "<p>Write the helpers first. Then write <code>HOUSE</code>.</p>",
         "image": img("logo-house-parts.svg", "The procedure HOUSE uses two helper procedures. SQUARE draws the walls and TRIANGLE draws the roof, with FD 60 and RT 30 in between. Together they draw a house."),
         "code": SQ60 + TRI60 + HOUSE_UNTIDY + ["HOUSE"],
         "after": "<ul><li>Try it. The turtle draws a house.</li><li><code>HOUSE</code> is short, because its helpers do the hard work.</li></ul>",
         "terms": [{"word": "Helper", "say": "A small procedure that a bigger procedure uses.", "eg": "SQUARE FD 60 RT 30 TRIANGLE", "mark": "SQUARE"}],
         "cheat": [{"code": "SQUARE FD 60 RT 30 TRIANGLE", "say": "Inside HOUSE: call the helpers. FD 60 and RT 30 put the turtle in place for the roof."}]},
        {"type": "learn", "title": "Follow HOUSE line by line",
         "html": "<p>Follow the turtle through <code>HOUSE</code>.</p>"
                 "<ol><li><code>SQUARE</code> draws the walls. The turtle ends where it began.</li><li><code>FD 60</code> moves up the left wall, to the top.</li>"
                 "<li><code>RT 30</code> tilts the turtle, ready for the roof.</li><li><code>TRIANGLE</code> draws the roof.</li></ol>"
                 "<p>The order matters.</p>"
                 + grownup("<p>The roof is a triangle with equal sides, so each corner inside it is 60 degrees. The top of the wall is flat, so the first sloping side leans 90 − 60 = 30 degrees "
                           "away from straight up. That is why the turtle turns <code>RT 30</code>.</p>"),
         "image": img("logo-house-steps.svg", "The four lines of HOUSE. 1: SQUARE draws the walls. 2: FD 60 moves the turtle up to the top of the left wall. 3: RT 30 tilts the turtle. 4: TRIANGLE draws the roof."),
         "code": SQ60 + TRI60 + HOUSE_UNTIDY + ["HOUSE"],
         "after": "<ul><li>Try it. Then swap the lines <code>FD 60</code> and <code>RT 30</code> and run it again.</li><li>What changes?</li></ul>"},
        {"type": "learn", "title": "Tidy up: put the turtle back",
         "html": "<p>After <code>HOUSE</code>, the turtle is left on the roof, facing a tilted way.</p>"
                 "<p>It is kind to <strong>tidy up</strong>. End the procedure where the turtle began, facing the same way.</p><!--term-->"
                 "<p>Add <code>LT 30</code> to turn back, then <code>BK 60</code> to walk back down the wall.</p>"
                 "<p>Now the next house can start in the right place.</p>",
         "image": img("logo-tidy-up.svg", "Without tidy up, the turtle is left on the roof, facing a tilted way. With tidy up, LT 30 and BK 60 put the turtle back at the start of the house, facing up, ready for the next one."),
         "code": SQ60 + TRI60 + HOUSE_TIDY + HOP80 + ["HOUSE", "HOP", "HOUSE"],
         "after": "<ul><li>Try it. Two houses stand side by side.</li><li>Take out <code>LT 30</code> and <code>BK 60</code> and run it again. Where does the second house go?</li></ul>",
         "terms": [{"word": "Tidy up", "say": "End a procedure with the turtle back where it began, facing the same way.", "eg": "LT 30 BK 60", "mark": "BK 60"}],
         "cheat": [{"code": "LT 30 BK 60", "say": "Tidy up at the end of HOUSE: turn back, then walk back to the start."}],
         "remember": ["A procedure can <strong>call other procedures</strong>. They are its <strong>helpers</strong>.", "Write the helpers <strong>first</strong>.",
                      "<strong>Tidy up</strong>: end where you began, facing the same way."]},
        {"type": "quiz", "ask": "In HOUSE, which procedures are the helpers?", "options": ["SQUARE and TRIANGLE", "FD and RT", "TO and END", "HOP and HOUSE"], "answer": 0,
         "explain": "HOUSE calls SQUARE for the walls and TRIANGLE for the roof. They are its helpers."},
        {"type": "quiz", "ask": "Why does HOUSE end with LT 30 and BK 60?", "options": ["To put the turtle back where it began", "To draw the last two sides of the roof", "To move the turtle to start a new house", "To rub out the lines that are not needed"], "answer": 0,
         "explain": "LT 30 and BK 60 undo the tilt and the walk up the wall. This is tidying up."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.",
         "code": ["TO SQUARE", "  REPEAT 4 [FD 50 RT 90]", "END", "TO TOWER", "  SQUARE", "  FD 50", "  SQUARE", "END", "TOWER"],
         "options": ["Two squares, one on top of the other", "Two squares side by side", "One big square", "A house"], "answer": 0,
         "explain": "FD 50 moves the turtle up to the top of the first square, so the second square sits on top of it."},
        {"type": "quiz", "ask": "A procedure cannot use another procedure.", "options": ["True", "False"], "answer": 1,
         "explain": "False. A procedure can call other procedures. HOUSE calls SQUARE and TRIANGLE."},
        {"type": "fill", "ask": "Finish HOUSE.", "code": SQ60 + TRI60 + ["TO HOUSE", "  [[SQUARE]]", "  FD 60", "  RT [[30]]", "  TRIANGLE", "  LT 30", "  BK 60", "END", "HOUSE"], "extra": ["TRIANGLE", "90"],
         "explain": "SQUARE draws the walls, and RT 30 tilts the turtle ready for the roof."},
        task({"type": "code", "title": "Spot the bug: the roof is not tilted",
              "html": "<p>This code should draw a house with a sloping roof, but the roof stands up straight. Press ▶ Run, then fix the code.</p>",
              "starter": SQ60 + TRI60 + ["TO HOUSE", "  SQUARE", "  FD 60", "  TRIANGLE", "  BK 60", "END", "HOUSE"], "trace": SQ60 + TRI60 + HOUSE_TIDY + ["HOUSE"],
              "hint": "Add RT 30 before TRIANGLE, to tilt the roof. Add LT 30 after it, to tidy up.",
              "checks": [VALID, proc("HOUSE", "Teaches HOUSE and calls it", "Write TO HOUSE ... END, then call HOUSE.", used=True),
                         shape("Draws a house with a sloping roof", "Your house is not the same as the target yet. Tilt the roof with RT 30 before TRIANGLE."), back_home()],
              "solution": SQ60 + TRI60 + HOUSE_TIDY + ["HOUSE"]}),
        task({"type": "code", "title": "Your turn: a tower",
              "html": "<p>The helper <code>SQUARE</code> is ready in the box. Teach the turtle a new word, <code>TOWER</code>.</p>"
                      "<ol><li>Draw a square with <code>SQUARE</code>.</li><li>Move up <strong>50</strong>, and draw another square. Do this three times in all.</li>"
                      "<li>Tidy up: <code>BK 100</code>, so the turtle ends where it began.</li></ol><p>Then call <code>TOWER</code>.</p>",
              "starter": SQ_DEF + [""], "trace": TOWER,
              "hint": "TO TOWER, then SQUARE, FD 50, SQUARE, FD 50, SQUARE, BK 100, then END. Write TOWER on the last line.",
              "checks": [VALID, proc("TOWER", "Teaches TOWER and calls it", "Write TO TOWER ... END, then call TOWER.", used=True),
                         proc("SQUARE", "Uses SQUARE three times", "Call SQUARE three times inside TOWER.", used=3),
                         shape("Draws a tower of three squares", "Your drawing is not the same as the tower. Squares of 50, moving up 50 between them."), back_home()],
              "solution": TOWER}),
    ],
}

SQI = ["TO SQUARE :size", "  REPEAT 4 [FD :size RT 90]", "END"]
TRII = ["TO TRIANGLE :size", "  REPEAT 3 [FD :size RT 120]", "END"]
TRI3 = TRII + ["TRIANGLE 40", "TRIANGLE 70", "TRIANGLE 100"]

L4 = {
    "id": "inputs",
    "title": "Inputs: Change the Size",
    "summary": "Give a procedure an input, so one word can draw big shapes and small shapes.",
    "steps": [
        {"type": "learn", "title": "One word, many sizes",
         "html": "<p>Our <code>SQUARE</code> always draws a square of 50. For a bigger square, we would need to write a different procedure.</p>"
                 "<p>There is a better way. Give the procedure an <strong>input</strong>: a number that you choose each time you use it.</p><!--term-->"
                 "<p>An input is like a slot. You put a number in the slot, and the procedure uses it.</p>",
         "image": img("logo-input-slot.svg", "TO SQUARE :size has a slot for a number. SQUARE 30 draws a small square, SQUARE 60 draws a medium one and SQUARE 90 draws a big one, all with the same procedure."),
         "code": SQI + ["SQUARE 30", "SQUARE 60", "SQUARE 90"],
         "after": "<ul><li>Try it. You get three squares that share a corner.</li><li><code>SQUARE 30</code> is small and <code>SQUARE 90</code> is big. It is the same procedure!</li></ul>",
         "terms": [{"word": "Input", "say": "A number you give a procedure each time you use it.", "eg": "SQUARE 60", "mark": "60"}],
         "cheat": [{"code": "SQUARE 60", "say": "Call a procedure with an input: give the number after its name."}]},
        {"type": "learn", "title": "How to write an input",
         "html": "<p>After the name of the procedure, write a name for the input. It starts with a colon <code>:</code>, like <code>:size</code>.</p><!--term-->"
                 "<p>Use <code>:size</code> inside the procedure, in place of a number. When the turtle runs it, Logo puts your number there.</p>"
                 "<p>When you call the word, give the number after the name: <code>SQUARE 70</code>.</p>",
         "image": img("logo-input-parts.svg", "A procedure with an input. TO SQUARE :size gives the input a name that starts with a colon. FD :size uses the input inside the procedure. SQUARE 70 gives the number when the word is used."),
         "code": SQI + ["SQUARE 70"],
         "after": "<ul><li>Try it. The turtle draws a square of 70.</li><li>Change the <code>70</code> to <code>40</code> and run it again.</li></ul>",
         "terms": [{"word": "Input name", "say": "The name of an input. It starts with a colon.", "eg": "TO SQUARE :size", "mark": ":size"}],
         "cheat": [{"code": "TO SQUARE :size", "say": "The input name goes on the TO line. Use :size inside the procedure, in place of a number."}]},
        {"type": "learn", "title": "Another procedure with an input",
         "html": "<p>Any procedure can have an input. Here is <code>TRIANGLE :size</code>.</p>"
                 "<p>You must give a number every time you call the word. If you forget, Logo tells you: <em>TRIANGLE needs an input after it</em>.</p>",
         "code": TRI3,
         "after": "<ul><li>Try it. Three triangles share a corner.</li><li>Change the three numbers to draw triangles of other sizes.</li></ul>",
         "remember": ["An <strong>input</strong> is a number you give a procedure each time you use it.", "The input name starts with a colon, like <code>:size</code>. Write it on the <code>TO</code> line.",
                      "Use <code>:size</code> inside the procedure. Give a number when you call it: <code>SQUARE 70</code>."]},
        {"type": "quiz", "ask": "In TO SQUARE :size, what is :size?", "options": ["The name of the input", "The name of the procedure", "A colour", "A number of times"], "answer": 0,
         "explain": ":size is the name of the input. The number you give when you call SQUARE goes into it."},
        {"type": "quiz", "ask": "Which line draws a square of 80 with SQUARE :size?", "options": ["SQUARE 80", "SQUARE :80", "SQUARE size 80", "80 SQUARE"], "answer": 0,
         "explain": "Write the number straight after the name of the procedure."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": SQI + ["SQUARE 30", "SQUARE 60"],
         "options": ["Two squares that share a corner", "Two squares far apart", "One square of 90", "Nothing"], "answer": 0,
         "explain": "Both squares start in the same place. One has sides of 30, and the other has sides of 60."},
        {"type": "quiz", "ask": "You can leave out the number when you call a procedure that has an input.", "options": ["True", "False"], "answer": 1,
         "explain": "False. Logo needs a number every time. It says the procedure needs an input after it."},
        {"type": "fill", "ask": "Give SQUARE an input called :size, then draw a square of 70.", "code": ["TO SQUARE [[:size]]", "  REPEAT 4 [FD :size RT 90]", "END", "SQUARE [[70]]"], "extra": ["size", "90"],
         "explain": "The input name starts with a colon. The number goes after SQUARE when you call it."},
        task({"type": "code", "title": "Spot the bug: two spellings",
              "html": "<p>This code should draw a square of 60, but Logo finds a mistake. Press ▶ Run, read the yellow box, then fix the code.</p>",
              "starter": ["TO SQUARE :size", "  REPEAT 4 [FD :siz RT 90]", "END", "SQUARE 60"], "trace": SQI + ["SQUARE 60"],
              "hint": "The name on the TO line is :size. Use exactly the same name inside the procedure.",
              "checks": [VALID, proc("SQUARE", "SQUARE has one input and is called", "Give SQUARE an input called :size, and call it with a number.", inputs=1, used=True),
                         shape("Draws a square of 60", "Your drawing is not a square of 60 yet.")],
              "solution": SQI + ["SQUARE 60"]}),
        task({"type": "code", "title": "Your turn: three triangles",
              "html": "<p>Teach the turtle <code>TRIANGLE</code> with an input called <code>:size</code>. Each turn is <code>RT 120</code>.</p>"
                      "<p>Then draw three triangles, one after the other, with sizes <strong>40</strong>, <strong>70</strong> and <strong>100</strong>.</p>",
              "starter": [""], "trace": TRI3,
              "hint": "TO TRIANGLE :size, then REPEAT 3 [FD :size RT 120], then END. After that, call TRIANGLE three times, with a number each time.",
              "checks": [VALID, proc("TRIANGLE", "TRIANGLE has one input and is called 3 times", "Teach TRIANGLE with one input, and call it three times, with a size each time.", inputs=1, used=3),
                         shape("Draws three triangles", "Your drawing is not the same as the three triangles. The sizes are 40, 70 and 100.")],
              "solution": TRI3}),
    ],
}

POLY = ["TO POLYGON :sides :size", "  REPEAT :sides [FD :size RT 360 / :sides]", "END"]
RECT = ["TO RECTANGLE :width :height", "  REPEAT 2 [FD :height RT 90 FD :width RT 90]", "END", "RECTANGLE 40 100"]

L5 = {
    "id": "more-than-one-input",
    "title": "More Than One Input",
    "summary": "Give a procedure two inputs, like the number of sides and the size, so one word can draw any polygon.",
    "steps": [
        {"type": "learn", "title": "Two inputs",
         "html": "<p>A procedure can have more than one input. Write the names one after another on the <code>TO</code> line.</p>"
                 "<p><code>POLYGON</code> has two. <code>:sides</code> says how many sides. <code>:size</code> says how long each side is.</p>"
                 "<p>When you call it, give two numbers. Logo puts them in <strong>in order</strong>: the first number goes in the first input.</p><!--term-->"
                 + grownup("<p><code>RT 360 / :sides</code> works out the turn each time, using the turn rule from Section 4. So one procedure now draws every polygon.</p>"),
         "image": img("logo-two-inputs.svg", "TO POLYGON :sides :size has two inputs. In POLYGON 5 50, the first number, 5, goes to :sides and the second number, 50, goes to :size. The result is a pentagon."),
         "code": POLY + ["POLYGON 5 50"],
         "after": "<ul><li>Try it. The turtle draws a pentagon: 5 sides of 50.</li><li>The turn is 360 ÷ :sides. That is the turn rule from Section 4.</li></ul>",
         "terms": [{"word": "Input order", "say": "Logo puts the numbers into the inputs in order. The first number goes to the first input.", "eg": "POLYGON 5 50", "mark": "5 50"}],
         "cheat": [{"code": "TO POLYGON :sides :size", "say": "Two inputs. Give two numbers when you call it, like POLYGON 5 50."}]},
        {"type": "learn", "title": "One word, every shape",
         "html": "<p>With <code>POLYGON</code>, you do not need a new procedure for each shape.</p>"
                 "<p>Just change the two numbers. Here is a small polygon family, all with sides of 50.</p>",
         "code": POLY + ["SETPC red", "POLYGON 3 50", "SETPC orange", "POLYGON 4 50", "SETPC green", "POLYGON 5 50", "SETPC blue", "POLYGON 6 50"],
         "after": "<ul><li>Try it. Four shapes, one procedure.</li><li>Add <code>POLYGON 8 50</code> on a new line to make an octagon.</li></ul>",
         "cheat": [{"code": "POLYGON 6 50", "say": "A hexagon: 6 sides, each side 50."}]},
        {"type": "learn", "title": "The order matters",
         "html": "<p>Logo fills the inputs in the order you wrote them. If you swap the numbers, you get a very different picture.</p>"
                 "<p><code>POLYGON 6 50</code> means 6 sides of 50. <code>POLYGON 50 6</code> means 50 sides of 6. That looks like a circle!</p>",
         "image": img("logo-input-order.svg", "POLYGON 6 50 draws a hexagon with 6 sides of 50. POLYGON 50 6 draws a shape like a circle, with 50 sides of 6."),
         "code": POLY + ["POLYGON 6 50"],
         "after": "<ul><li>Try it. The turtle draws a hexagon.</li><li>Now swap the numbers: <code>POLYGON 50 6</code>. What do you see?</li></ul>",
         "remember": ["A procedure can have <strong>more than one input</strong>. Write the names after the procedure name.", "Logo fills the inputs <strong>in order</strong>: first number, first input.",
                      "<code>POLYGON :sides :size</code> draws any polygon. <code>POLYGON 6 50</code> is a hexagon."]},
        {"type": "quiz", "ask": "TO RECTANGLE :width :height has how many inputs?", "options": ["2", "1", "3", "0"], "answer": 0,
         "explain": "There are two input names: :width and :height."},
        {"type": "quiz", "ask": "In POLYGON 8 30, which number goes into :size?", "options": ["30", "8", "POLYGON", "38"], "answer": 0,
         "explain": "The second number goes into the second input. :size is the second input, so it gets 30."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": POLY + ["POLYGON 8 30"],
         "options": ["An octagon, with 8 sides", "A square with 4 sides", "A hexagon, with 6 sides", "A circle"], "answer": 0,
         "explain": "8 sides, each side 30. A shape with 8 equal sides is an octagon."},
        {"type": "quiz", "ask": "The order of the numbers does not matter when you call a procedure.", "options": ["True", "False"], "answer": 1,
         "explain": "False. The first number goes into the first input and the second number into the second, so swapping them changes the picture."},
        {"type": "fill", "ask": "Draw a hexagon with sides of 50.", "code": POLY + ["POLYGON [[6]] [[50]]"], "extra": ["8", "30"],
         "explain": "A hexagon has 6 sides. The first number is :sides, and the second is :size."},
        task({"type": "code", "title": "Spot the bug: the numbers are the wrong way round",
              "html": "<p>This code should draw a hexagon with sides of 60, but it draws a shape like a circle. Press ▶ Run, then fix the code.</p>",
              "starter": POLY + ["POLYGON 60 6"], "trace": POLY + ["POLYGON 6 60"],
              "hint": "The first number is the number of sides. The second number is the size.",
              "checks": [VALID, proc("POLYGON", "POLYGON has two inputs and is called", "Keep the procedure with its two inputs, and call it.", inputs=2, used=True),
                         shape("Draws a hexagon of 60", "Your drawing is not a hexagon of 60 yet. Check the order of the numbers.")],
              "solution": POLY + ["POLYGON 6 60"]}),
        task({"type": "code", "title": "Your turn: a rectangle word",
              "html": "<p>Teach the turtle <code>RECTANGLE</code> with two inputs: <code>:width</code> and <code>:height</code>.</p>"
                      "<p>Draw it with <code>REPEAT 2</code>. Go up the height first, and turn right. Then draw a rectangle that is <strong>40</strong> wide and <strong>100</strong> tall.</p>",
              "starter": [""], "trace": RECT,
              "hint": "TO RECTANGLE :width :height. Inside: REPEAT 2 [FD :height RT 90 FD :width RT 90]. Then END, and RECTANGLE 40 100.",
              "checks": [VALID, proc("RECTANGLE", "RECTANGLE has two inputs and is called", "Teach RECTANGLE with two inputs, :width and :height, then call it.", inputs=2, used=True),
                         shape("Draws a rectangle 40 wide and 100 tall", "Your drawing is not the same as the rectangle. It is 40 across and 100 up.")],
              "solution": RECT}),
    ],
}

SQ_I = ["TO SQUARE :size", "  REPEAT 4 [FD :size RT 90]", "END", ""]
TRI_I = ["TO TRIANGLE :size", "  REPEAT 3 [FD :size RT 120]", "END", ""]
HOUSE_I = ["TO HOUSE :size", "  SQUARE :size", "  FD :size", "  RT 30", "  TRIANGLE :size", "  LT 30", "  BK :size", "END", ""]
HELPERS = SQ_I + TRI_I
PART1 = HELPERS + HOUSE_I + ["HOUSE 60"]
HOP_I = ["TO HOP :distance", "  PU", "  RT 90", "  FD :distance", "  LT 90", "  PD", "END", ""]
START = ["; Go to the start of the street", "PU", "LT 90", "FD 120", "RT 90", "BK 60", "PD", ""]
PART2_START = HELPERS + HOUSE_I + HOP_I + START
PART2 = PART2_START + ["HOUSE 40", "HOP 70", "HOUSE 60", "HOP 90", "HOUSE 80"]

L6 = {
    "id": "section-5-quiz-and-project",
    "title": "Section 5 Quiz and Project",
    "summary": "Check what you know about procedures, then build a street: a HOUSE procedure with a size, drawn three times.",
    "steps": [
        {"type": "learn", "title": "Section 5 review",
         "html": "<p>Time to check what you have learned in Section 5.</p><ol><li>Answer six quiz questions.</li>"
                 "<li>Fill in the gaps in two pieces of code.</li><li>Build the section project in two parts: My street.</li></ol>"
                 "<p>If you get stuck, go back to the lesson and read it again.</p>"},
        {"type": "quiz", "ask": "How do you make the turtle use your procedure SQUARE?", "options": ["Write SQUARE on its own line", "Write TO SQUARE again", "Write END SQUARE", "Write REPEAT SQUARE"], "answer": 0,
         "explain": "Calling a procedure means writing its name."},
        {"type": "quiz", "ask": "In TO HOUSE :size, what does :size stand for?", "options": ["A number you give each time", "The name of the procedure", "A pen colour", "How many sides"], "answer": 0,
         "explain": ":size is an input. You give it a number when you call HOUSE, like HOUSE 60."},
        {"type": "quiz", "predict": True, "ask": "Predict the drawing. Choose your answer, then run it to check.", "code": POLY + ["POLYGON 3 80"],
         "options": ["A triangle with sides of 80", "A circle", "A square", "A triangle with sides of 3"], "answer": 0,
         "explain": "The first number is :sides, so there are 3 sides. The second number is :size, so each side is 80."},
        {"type": "quiz", "ask": "What is a helper procedure?", "options": ["A small procedure that a bigger one uses", "A procedure with no name", "A procedure that draws circles", "A colour command"], "answer": 0,
         "explain": "HOUSE uses SQUARE and TRIANGLE. They are its helpers."},
        {"type": "quiz", "ask": "What does it mean to tidy up at the end of a procedure?", "options": ["Put the turtle back where it began, facing the same way", "Clear away the lines so the screen is empty for the next shape", "Delete the commands in the procedure that are not being used", "Lift the pen and leave the turtle where the drawing finished"], "answer": 0,
         "explain": "Tidying up means the next thing you draw can start in the right place."},
        {"type": "quiz", "ask": "You must write TO and END again each time you use a procedure.", "options": ["True", "False"], "answer": 1,
         "explain": "False. Write TO ... END once. After that, just call the name."},
        {"type": "fill", "ask": "Draw a square of 70 with a procedure.", "code": ["TO SQUARE :size", "  REPEAT 4 [FD :size RT 90]", "[[END]]", "SQUARE [[70]]"], "extra": ["STOP", "7"],
         "explain": "END finishes the procedure. The number goes after SQUARE when you call it."},
        {"type": "fill", "ask": "Draw a pentagon with sides of 40.", "code": POLY + ["POLYGON [[5]] [[40]]"], "extra": ["4", "90"],
         "explain": "A pentagon has 5 sides. The first number is the sides, and the second is the size."},
        {"type": "learn", "title": "The project plan",
         "html": "<p>You will draw <strong>My street</strong>: three houses of different sizes.</p>"
                 "<ol><li><strong>Part 1:</strong> write <code>HOUSE :size</code>, using the helpers <code>SQUARE</code> and <code>TRIANGLE</code>.</li>"
                 "<li><strong>Part 2:</strong> call <code>HOUSE</code> three times, with sizes <strong>40</strong>, <strong>60</strong> and <strong>80</strong>.</li></ol>",
         "image": img("logo-street.svg", "A street of three houses made with the procedure HOUSE. HOUSE 40 is a small red house, HOUSE 60 a medium green one and HOUSE 80 a big blue one. HOP 70 and HOP 90 move the turtle between the houses without drawing.")},
        task({"type": "code", "title": "Project part 1: the HOUSE word", "project": True,
              "html": "<p>The helpers <code>SQUARE :size</code> and <code>TRIANGLE :size</code> are ready in the box. Write the procedure <code>HOUSE :size</code>.</p>"
                      "<ol><li>Draw the walls with <code>SQUARE :size</code>.</li><li>Go up the wall and tilt: <code>FD :size</code>, then <code>RT 30</code>.</li>"
                      "<li>Draw the roof with <code>TRIANGLE :size</code>.</li><li>Tidy up: <code>LT 30</code>, then <code>BK :size</code>.</li></ol>"
                      "<p>Finish with <code>END</code>. Then call <code>HOUSE 60</code> to draw one house.</p>",
              "starter": HELPERS, "trace": PART1,
              "hint": "TO HOUSE :size, then SQUARE :size, FD :size, RT 30, TRIANGLE :size, LT 30, BK :size, and END. Then HOUSE 60.",
              "checks": [VALID, proc("HOUSE", "Teaches HOUSE with one input, and calls it", "Write TO HOUSE :size ... END, then call it with a number, like HOUSE 60.", inputs=1, used=True),
                         has(r"\bSQUARE\s+:", "HOUSE uses SQUARE", "Call SQUARE :size inside HOUSE, to draw the walls.", 2),
                         has(r"\bTRIANGLE\s+:", "HOUSE uses TRIANGLE", "Call TRIANGLE :size inside HOUSE, to draw the roof.", 2),
                         shape("Draws a house", "Your house is not the same as the target yet. Check the order: SQUARE, FD, RT 30, TRIANGLE."),
                         back_home("Puts the turtle back at the start", "Tidy up at the end of HOUSE: LT 30, then BK :size.")],
              "solution": PART1}),
        task({"type": "code", "title": "Project part 2: draw the street", "project": True,
              "html": "<p>Your <code>HOUSE</code> from part 1 is in the box, without the <code>HOUSE 60</code> line. It has a new helper, <code>HOP :distance</code>, which jumps the turtle to the right without drawing.</p>"
                      "<p>The lines at the bottom move the turtle to the left side of the screen. Now draw the street:</p>"
                      "<ol><li>A small house: <code>HOUSE 40</code>.</li><li>Jump: <code>HOP 70</code>.</li><li>A medium house: <code>HOUSE 60</code>.</li>"
                      "<li>Jump: <code>HOP 90</code>.</li><li>A big house: <code>HOUSE 80</code>.</li></ol>"
                      "<p><strong>Extra challenge:</strong> give each house its own colour with <code>SETPC</code>.</p>",
              "starter": PART2_START, "trace": PART2,
              "hint": "HOUSE 40, then HOP 70, then HOUSE 60, then HOP 90, then HOUSE 80. Each on its own line.",
              "checks": [VALID, proc("HOUSE", "Draws three houses with HOUSE", "Call HOUSE three times, with the sizes 40, 60 and 80.", inputs=1, used=3),
                         shape("Draws the whole street", "Your street is not the same as the target yet. Houses of 40, 60 and 80, with HOP 70 and HOP 90 between them.")],
              "solution": PART2}),
    ],
}

(ROOT / "section-5.json").write_text(json.dumps({"lessons": [L1, L2, L3, L4, L5, L6]}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

course = json.loads((ROOT / "course.json").read_text(encoding="utf-8"))
for sec in course["sections"]:
    if sec["number"] == 5:
        sec["file"] = "section-5.json"
(ROOT / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("written")
