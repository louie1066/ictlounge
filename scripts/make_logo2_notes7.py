# Source of content/logo-course-2/notes-7.json. Edit the JSON directly for small changes.
"""Writes content/logo-course-2/notes-7.json: the Section 7 notes page of Logo Intermediate (Recursion and Fractals).
One concept per lesson (the sixth is the forest project): what it is, key words, step by step, diagrams, a worked example (Try it),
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


COUNTDOWN = ["TO COUNTDOWN :n", "  IF :n = 0 [PRINT [Go!] STOP]", "  PRINT :n", "  COUNTDOWN :n - 1", "END"]
DOWN = ["TO DOWN :n", "  IF :n = 0 [PRINT [bottom] STOP]", "  PRINT :n", "  DOWN :n - 1", "  PRINT :n", "END"]
STAIRS = ["TO STAIRS :steps", "  IF :steps = 0 [STOP]", "  FD 20 RT 90 FD 20 LT 90", "  STAIRS :steps - 1", "END"]
FACT = ["TO FACT :n", "  IF :n = 0 [OUTPUT 1]", "  OUTPUT :n * FACT (:n - 1)", "END"]
SUMTO = ["TO SUMTO :n", "  IF :n = 0 [OUTPUT 0]", "  OUTPUT :n + SUMTO (:n - 1)", "END"]
LINES = ["TO LINES :level", "  IF :level = 0 [OUTPUT 1]", "  OUTPUT 4 * LINES (:level - 1)", "END"]
TRIANGLES = ["TO TRIANGLES :level", "  IF :level = 0 [OUTPUT 1]", "  OUTPUT 3 * TRIANGLES (:level - 1)", "END"]
KOCH = ["TO KOCH :len :level", "  IF :level = 0 [FD :len STOP]", "  KOCH :len / 3 :level - 1", "  LT 60", "  KOCH :len / 3 :level - 1", "  RT 120",
        "  KOCH :len / 3 :level - 1", "  LT 60", "  KOCH :len / 3 :level - 1", "END"]
SNOWFLAKE = ["TO SNOWFLAKE :len :level", "  REPEAT 3 [KOCH :len :level RT 120]", "END"]
SIERP = ["TO SIERP :size :level", "  IF :level = 0 [REPEAT 3 [FD :size LT 120] STOP]", "  REPEAT 3 [SIERP :size / 2 :level - 1 PU FD :size PD LT 120]", "END"]
TREE = ["TO TREE :size", "  IF :size < 5 [STOP]", "  FD :size", "  LT 30", "  TREE :size * 0.7", "  RT 60", "  TREE :size * 0.7", "  LT 30", "  BK :size", "END"]
RTREE = ["TO TREE :size", "  IF :size < 6 [STOP]", "  LOCAL \"a", "  MAKE \"a 15 + RANDOM 25", "  IFELSE :size < 12 [SETPC green] [SETPC brown]", "  FD :size", "  LT :a",
         "  TREE :size * 0.7", "  RT :a * 2", "  TREE :size * 0.7", "  LT :a", "  BK :size", "END"]
GROUND = ["PU SETXY 0 -100 PD"]
GROUND_LINE = ["SETPC green", "PU SETXY -190 -100 PD SETXY 190 -100"]
FOREST = ["TO FOREST :count", "  FOR [i 1 :count 1] [", "    MAKE \"x -120 + RANDOM 240", "    PU SETXY :x -100 PD SETH 0", "    TREE 30 + RANDOM 16", "  ]", "END"]

notes = {
    "title": "Section 7 Notes: Recursion and Fractals",
    "summary": "Detailed notes for Section 7 of Logo Intermediate: recursion with a base case and a call stack, recursive functions such as factorial, the Koch curve and snowflake, the Sierpinski triangle, random fractal trees and a forest project, with diagrams, worked examples, common mistakes and practice tasks.",
    "concepts": [
        {
            "id": "recursion-base-case-call-stack", "lesson": "recursion-base-case-call-stack", "title": "Recursion, base case and the call stack",
            "intro": "<p>A procedure can call <em>itself</em>. This is called recursion. It works like a set of Russian dolls: each doll holds a smaller one, until you reach the smallest. A recursive procedure needs a way to stop, or it would call itself for ever.</p>",
            "terms": [{"term": "Recursion", "say": "when a procedure calls itself to solve a smaller copy of the same job."},
                      {"term": "Base case", "say": "the simplest case, where the procedure stops. It has an IF and a STOP or OUTPUT."},
                      {"term": "Recursive case", "say": "the part that calls the procedure again with a smaller or simpler input."},
                      {"term": "Call stack", "say": "the pile of calls that are still waiting. The newest call is on top and finishes first."}],
            "steps": ["Start with the <strong>base case</strong>: <code>IF :n = 0 [... STOP]</code>. This is the way out.",
                      "Do the work for this call, such as <code>PRINT :n</code>.",
                      "Write the <strong>recursive case</strong>: call the same procedure with a smaller input, such as <code>COUNTDOWN :n - 1</code>.",
                      "Check that every call gets closer to the base case. If it does not, the calls never stop and Logo ends the program after 400 waiting calls."],
            "images": [img("logo2-base-case.svg", "A flow chart for COUNTDOWN: if n is 0 it stops, if not it prints n and calls COUNTDOWN with n minus 1."),
                       img("logo2-call-stack.svg", "The call stack for DOWN 3: the calls pile up going down, then finish one by one, newest first, as the numbers come back up.")],
            "example": {"title": "countdown and DOWN", "intro": "<p>COUNTDOWN prints on the way down. DOWN also prints on the way back up, after the smaller call has finished.</p>",
                        "code": COUNTDOWN + DOWN + ["COUNTDOWN 3", "DOWN 3"],
                        "explain": ["<code>COUNTDOWN 3</code> prints 3, 2, 1 and then Go!. It stops when <code>:n</code> is 0.", "<code>DOWN 3</code> prints 3, 2, 1, bottom, and then 1, 2, 3.", "The second set of numbers comes from the <code>PRINT :n</code> after the call. Each waiting call finishes in turn, newest first."]},
            "mistakes": [{"wrong": "TO COUNTDOWN :n\n  PRINT :n\n  COUNTDOWN :n - 1\nEND", "why": "There is no base case, so the procedure never stops. It prints 3, 2, 1, 0, -1 and so on until Logo ends the program.", "right": "TO COUNTDOWN :n\n  IF :n = 0 [STOP]\n  PRINT :n\n  COUNTDOWN :n - 1\nEND"},
                         {"wrong": "TO COUNTDOWN :n\n  IF :n = 0 [STOP]\n  PRINT :n\n  COUNTDOWN :n + 1\nEND", "why": "The input grows away from 0, so the base case is never reached.", "right": "TO COUNTDOWN :n\n  IF :n = 0 [STOP]\n  PRINT :n\n  COUNTDOWN :n - 1\nEND"},
                         {"wrong": "TO COUNTDOWN :n\n  IF :n = 0 [STOP]\n  PRINT :n\n  COUNTDOWN :n\nEND", "why": "The call uses the same input, so nothing gets smaller. Each call must be a step closer to the base case.", "right": "TO COUNTDOWN :n\n  IF :n = 0 [STOP]\n  PRINT :n\n  COUNTDOWN :n - 1\nEND"}],
            "practice": [
                {"level": "Easy", "title": "Count down", "task": "<p>Finish <code>COUNTDOWN</code> and call it with 3. You should see 3, 2, 1 and Go!.</p>",
                 "starter": ["TO COUNTDOWN :n", "  ; base case: at 0 print Go! and STOP", "  PRINT :n", "  ; call COUNTDOWN with :n - 1", "END", "; COUNTDOWN 3"], "solution": COUNTDOWN + ["COUNTDOWN 3"],
                 "explain": pts("The base case catches <code>:n = 0</code> first, so 0 is never printed.", "Each call prints its number and then asks for a smaller countdown.")},
                {"level": "Medium", "title": "Stairs", "task": "<p>Write <code>STAIRS :steps</code> so that it draws one step (up 20, across 20) and then calls itself with one fewer step. Draw 5 steps.</p>",
                 "starter": ["TO STAIRS :steps", "  ; base case", "  FD 20 RT 90 FD 20 LT 90", "  ; recursive case", "END", "; STAIRS 5"], "solution": ["PU SETXY -60 -60 PD"] + STAIRS + ["STAIRS 5"],
                 "explain": pts("The base case is <code>:steps = 0</code>, which draws nothing.", "Each call draws one step and then asks for the rest: <code>STAIRS :steps - 1</code>.")},
                {"level": "Challenge", "title": "Down and back up", "task": "<p>Write <code>DOWN :n</code> so that <code>DOWN 3</code> prints 3, 2, 1, bottom, 1, 2, 3.</p>",
                 "starter": ["TO DOWN :n", "  ; base case: print bottom and STOP", "  ; print :n, call DOWN, print :n again", "END", "; DOWN 3"], "solution": DOWN + ["DOWN 3"],
                 "explain": pts("The first <code>PRINT :n</code> runs on the way down, before the call.", "The second <code>PRINT :n</code> waits on the call stack and runs on the way back up.")}]
        },
        {
            "id": "recursive-functions", "lesson": "recursive-functions", "title": "Recursive functions",
            "intro": "<p>A recursive procedure can also give back an answer with <code>OUTPUT</code>. Each call asks a smaller question, waits for the answer, and then uses it. The factorial of 4 is 4 x 3 x 2 x 1, which is 4 times the factorial of 3.</p>",
            "terms": [{"term": "Factorial", "say": "the product of all the whole numbers from 1 up to n. 4 factorial is 4 x 3 x 2 x 1 = 24."},
                      {"term": "Iteration", "say": "repeating with a loop such as FOR or REPEAT, instead of calling yourself."}],
            "steps": ["Write the base case: <code>IF :n = 0 [OUTPUT 1]</code>. The factorial of 0 is 1.",
                      "Write the recursive case: <code>OUTPUT :n * FACT (:n - 1)</code>.",
                      "Put round brackets round <code>(:n - 1)</code> when a function is used as a value. Without them Logo reads <code>(FACT :n) - 1</code>.",
                      "Trace it: the calls go down to the base case, then the answers come back up and are multiplied."],
            "images": [img("logo2-fact-unfold.svg", "FACT 4 unfolds into 4 times FACT 3 down to FACT 0, then the answers 1, 1, 2, 6 and 24 come back up."),
                       img("logo2-sumto-unfold.svg", "SUMTO 4 unfolds into 4 plus SUMTO 3 down to SUMTO 0, then the answers 0, 1, 3, 6 and 10 come back up."),
                       img("logo2-loop-vs-recursion.svg", "A loop adds 1 + 2 + 3 + 4 using one box that changes, while recursion uses a pile of waiting calls.")],
            "example": {"title": "factorial", "intro": "<p>FACT multiplies, and SUMTO adds, down to the base case.</p>",
                        "code": FACT + SUMTO + ["PRINT FACT 5", "PRINT FACT 0", "PRINT SUMTO 4"],
                        "explain": ["<code>FACT 5</code> is 5 x 4 x 3 x 2 x 1, which is 120.", "<code>FACT 0</code> is the base case, so it gives 1.", "<code>SUMTO 4</code> is 4 + 3 + 2 + 1 + 0, which is 10."]},
            "mistakes": [{"wrong": "OUTPUT :n * FACT :n - 1", "why": "Without brackets Logo reads this as (FACT :n) - 1, so FACT calls itself with the same input again and again.", "right": "OUTPUT :n * FACT (:n - 1)"},
                         {"wrong": "TO FACT :n\n  IF :n = 0 [OUTPUT 0]\n  OUTPUT :n * FACT (:n - 1)\nEND", "why": "The base case gives 0, so every answer is multiplied by 0. The factorial of 0 must be 1.", "right": "TO FACT :n\n  IF :n = 0 [OUTPUT 1]\n  OUTPUT :n * FACT (:n - 1)\nEND"},
                         {"wrong": "TO SUMTO :n\n  IF :n = 0 [OUTPUT 0]\n  :n + SUMTO (:n - 1)\nEND", "why": "The last line does not say OUTPUT, so the answer is thrown away and Logo reports a mistake.", "right": "TO SUMTO :n\n  IF :n = 0 [OUTPUT 0]\n  OUTPUT :n + SUMTO (:n - 1)\nEND"}],
            "practice": [
                {"level": "Easy", "title": "Use FACT", "task": "<p>FACT is written for you. Print the factorial of 4. You should see 24.</p>",
                 "starter": FACT + ["; PRINT the factorial of 4"], "solution": FACT + ["PRINT FACT 4"],
                 "explain": pts("4 x 3 x 2 x 1 = 24.", "Use <code>PRINT</code> to show the answer that <code>FACT</code> gives back.")},
                {"level": "Medium", "title": "Add them up", "task": "<p>Write <code>SUMTO :n</code> that adds the numbers from 1 to n by calling itself. Print <code>SUMTO 5</code>. You should see 15.</p>",
                 "starter": ["TO SUMTO :n", "  ; base case: OUTPUT 0", "  ; recursive case", "END", "; PRINT SUMTO 5"], "solution": SUMTO + ["PRINT SUMTO 5"],
                 "explain": pts("5 + 4 + 3 + 2 + 1 + 0 = 15.", "The base case gives 0 so that the adding has something to start from.")},
                {"level": "Challenge", "title": "How many lines?", "task": "<p>Each Koch level has 4 times as many lines as the one before. Write <code>LINES :level</code> and print <code>LINES 3</code>. You should see 64.</p>",
                 "starter": ["TO LINES :level", "  ; level 0 has 1 line", "  ; each level has 4 times as many", "END", "; PRINT LINES 3"], "solution": LINES + ["PRINT LINES 3"],
                 "explain": pts("<code>LINES 0</code> is 1, <code>LINES 1</code> is 4, <code>LINES 2</code> is 16 and <code>LINES 3</code> is 64.", "It has the same shape as FACT, but it multiplies by 4 each time.")}]
        },
        {
            "id": "koch-curve-and-snowflake", "lesson": "koch-curve-and-snowflake", "title": "The Koch curve and snowflake",
            "intro": "<p>A fractal is a shape made of smaller copies of itself. The Koch curve starts with a straight line and replaces it with four shorter lines. Each of those is replaced again, and again. Three Koch curves joined in a triangle make a snowflake.</p>",
            "terms": [{"term": "Fractal", "say": "a shape that has smaller copies of itself inside it."},
                      {"term": "Level", "say": "how many times the rule has been used. Level 0 is a plain line."}],
            "steps": ["At level 0, just draw a line: <code>IF :level = 0 [FD :len STOP]</code>.",
                      "Otherwise draw four smaller curves, each <code>:len / 3</code> long and one level lower.",
                      "Put the turns between them: <code>LT 60</code>, <code>RT 120</code>, <code>LT 60</code>. They add up to 0, so the curve ends facing the way it began.",
                      "For a snowflake, draw three curves with a turn between: <code>REPEAT 3 [KOCH :len :level RT 120]</code>."],
            "images": [img("logo2-koch-rule.svg", "The Koch rule replaces one line with four lines that are each a third as long, with turns of left 60, right 120 and left 60."),
                       img("logo2-koch-levels.svg", "The Koch curve at levels 0, 1, 2 and 3 has 1, 4, 16 and 64 lines."),
                       img("logo2-koch-snowflake.svg", "Three Koch curves joined in a triangle make a snowflake.")],
            "example": {"title": "a Koch curve", "intro": "<p>The turtle walks along the bottom and the curve grows upwards.</p>",
                        "code": KOCH + ["PU SETXY -90 -60 PD SETH 90", "KOCH 180 3"],
                        "explain": ["<code>SETH 90</code> makes the turtle face right, so the curve is drawn from left to right.", "At level 3 there are 64 lines, each 180 / 27 steps long.", "Change the 3 to 0, 1 or 2 to see every level of the curve."]},
            "mistakes": [{"wrong": "KOCH :len / 3 :level - 1\nRT 60\nKOCH :len / 3 :level - 1\nLT 120\nKOCH :len / 3 :level - 1\nRT 60\nKOCH :len / 3 :level - 1", "why": "The turns go the wrong way, so the bump points down instead of up.", "right": "KOCH :len / 3 :level - 1\nLT 60\nKOCH :len / 3 :level - 1\nRT 120\nKOCH :len / 3 :level - 1\nLT 60\nKOCH :len / 3 :level - 1"},
                         {"wrong": "KOCH :len / 3 :level", "why": "The level does not go down, so the base case is never reached.", "right": "KOCH :len / 3 :level - 1"},
                         {"wrong": "KOCH :len :level - 1", "why": "The length stays the same, so each level is three times too long and the picture goes off the screen.", "right": "KOCH :len / 3 :level - 1"}],
            "practice": [
                {"level": "Easy", "title": "Level 1", "task": "<p>KOCH is written for you. Draw a level 1 curve, 180 long, from left to right.</p>",
                 "starter": KOCH + ["PU SETXY -90 -20 PD SETH 90", "; call KOCH"], "solution": KOCH + ["PU SETXY -90 -20 PD SETH 90", "KOCH 180 1"],
                 "explain": pts("Level 1 is the rule used once: four lines with a bump in the middle.")},
                {"level": "Medium", "title": "A snowflake", "task": "<p>Write <code>SNOWFLAKE :len :level</code> with REPEAT, and draw a level 2 snowflake with sides of 120.</p>",
                 "starter": KOCH + ["; TO SNOWFLAKE ... END", "PU SETXY -60 40 PD SETH 90", "; SNOWFLAKE 120 2"], "solution": KOCH + SNOWFLAKE + ["PU SETXY -60 40 PD SETH 90", "SNOWFLAKE 120 2"],
                 "explain": pts("A snowflake is three curves with a turn of 120 after each.", "It is a triangle with a Koch curve on each side.")},
                {"level": "Challenge", "title": "A blue snowflake", "task": "<p>Draw a level 3 snowflake with sides of 120 in blue.</p>",
                 "starter": KOCH + SNOWFLAKE + ["PU SETXY -60 40 PD SETH 90", "; SETPC blue and draw it"], "solution": KOCH + SNOWFLAKE + ["PU SETXY -60 40 PD SETH 90", "SETPC blue", "SNOWFLAKE 120 3"],
                 "explain": pts("Set the pen colour before you draw.", "Level 3 has 3 x 64 = 192 tiny lines.")}]
        },
        {
            "id": "sierpinski-triangle", "lesson": "sierpinski-triangle", "title": "The Sierpinski triangle",
            "intro": "<p>The Sierpinski triangle is made of three smaller triangles, each of which is made of three smaller triangles, and so on. It is self-similar: any small part looks like the whole thing.</p>",
            "terms": [{"term": "Self-similar", "say": "each small part looks like a smaller copy of the whole shape."}],
            "steps": ["At level 0, draw a plain triangle: <code>REPEAT 3 [FD :size LT 120]</code>.",
                      "Otherwise draw three triangles of half the size, one at each corner.",
                      "Move to the next corner without drawing: <code>PU FD :size PD LT 120</code>.",
                      "The number of triangles is 3 times more at each level: 1, 3, 9, 27, 81."],
            "images": [img("logo2-sierp-levels.svg", "The Sierpinski triangle at levels 0, 1, 2 and 3 has 1, 3, 9 and 27 triangles.")],
            "example": {"title": "a Sierpinski triangle", "intro": "<p>A level 3 triangle with sides of 160.</p>",
                        "code": SIERP + ["PU SETXY 70 -80 PD", "SIERP 160 3"],
                        "explain": ["The size halves at every level, so the whole picture stays the same size.", "Level 3 has 27 small triangles. Try 1, 2 and 4.", "The turtle starts at the bottom left and faces up, as it does after HOME."]},
            "mistakes": [{"wrong": "REPEAT 3 [SIERP :size :level - 1 PU FD :size PD LT 120]", "why": "The size does not halve, so the smaller triangles are as big as the whole and the picture goes off the screen.", "right": "REPEAT 3 [SIERP :size / 2 :level - 1 PU FD :size PD LT 120]"},
                         {"wrong": "REPEAT 3 [SIERP :size / 2 :level - 1 PU FD :size PD LT 90]", "why": "A triangle needs turns of 120. With 90 the three small triangles go to the wrong places.", "right": "REPEAT 3 [SIERP :size / 2 :level - 1 PU FD :size PD LT 120]"},
                         {"wrong": "TO SIERP :size :level\n  REPEAT 3 [SIERP :size / 2 :level - 1 PU FD :size PD LT 120]\nEND", "why": "There is no base case, so the triangles get smaller for ever and Logo ends the program.", "right": "TO SIERP :size :level\n  IF :level = 0 [REPEAT 3 [FD :size LT 120] STOP]\n  REPEAT 3 [SIERP :size / 2 :level - 1 PU FD :size PD LT 120]\nEND"}],
            "practice": [
                {"level": "Easy", "title": "Count the triangles", "task": "<p>Each level has 3 times as many triangles. Write <code>TRIANGLES :level</code> and print <code>TRIANGLES 3</code>. You should see 27.</p>",
                 "starter": ["TO TRIANGLES :level", "  ; level 0 has 1 triangle", "  ; each level has 3 times as many", "END", "; PRINT TRIANGLES 3"], "solution": TRIANGLES + ["PRINT TRIANGLES 3"],
                 "explain": pts("1, 3, 9, 27: each answer is 3 times the one before.")},
                {"level": "Medium", "title": "Level 2", "task": "<p>SIERP is written for you. Draw a level 2 triangle with sides of 120.</p>",
                 "starter": SIERP + ["PU SETXY -60 -50 PD", "; call SIERP"], "solution": SIERP + ["PU SETXY -60 -50 PD", "SIERP 120 2"],
                 "explain": pts("Level 2 has 9 small triangles.")},
                {"level": "Challenge", "title": "A purple triangle", "task": "<p>Draw a level 3 triangle with sides of 160 in purple, with a pen size of 2.</p>",
                 "starter": SIERP + ["PU SETXY 70 -80 PD", "; set the pen, then draw"], "solution": SIERP + ["PU SETXY 70 -80 PD", "SETPC purple", "SETPENSIZE 2", "SIERP 160 3"],
                 "explain": pts("Set the colour and the pen size before the call, so that all 27 triangles use them.")}]
        },
        {
            "id": "random-trees", "lesson": "random-trees", "title": "Fractal trees and RANDOM",
            "intro": "<p>A tree is a fractal too: every branch is a small tree. The procedure draws a trunk, turns, draws a smaller tree, turns the other way, draws another smaller tree, and then walks back to where it began.</p>",
            "terms": [{"term": "Branch", "say": "a part of the tree that holds two smaller trees. It is drawn by one call of the procedure."},
                      {"term": "RANDOM", "say": "gives a random whole number from 0 up to one less than the input. RANDOM 5 gives 0 to 4."}],
            "steps": ["Stop when the branch is short: <code>IF :size < 5 [STOP]</code>.",
                      "Draw the branch and turn: <code>FD :size</code> then <code>LT 30</code>.",
                      "Draw the left tree, turn <code>RT 60</code>, draw the right tree, then <code>LT 30</code> to face up again.",
                      "Walk back with <code>BK :size</code>. Every call must end where it began.",
                      "For a random tree, use <code>LOCAL \"a</code> and <code>MAKE \"a 15 + RANDOM 25</code> so each call keeps its own angle."],
            "images": [img("logo2-tree-branching.svg", "A fractal tree: each branch is 0.7 times as long as the one before it, and branches shorter than 5 stop."),
                       img("logo2-tree-return.svg", "The turtle draws the branch, draws two smaller trees, turns to face up and walks back to where it started.")],
            "example": {"title": "a fractal tree", "intro": "<p>The turtle plants the tree on the ground and draws it.</p>",
                        "code": TREE + ["PU SETXY 0 -100 PD SETH 0", "TREE 40"],
                        "explain": ["<code>TREE 40</code> draws a trunk of 40 and then two trees of 28 on top, and so on.", "The last two lines of TREE (<code>LT 30</code> and <code>BK :size</code>) put the turtle back where it began.", "The tree stops when a branch is shorter than 5."]},
            "mistakes": [{"wrong": "TO TREE :size\n  IF :size < 5 [STOP]\n  FD :size\n  LT 30\n  TREE :size * 0.7\n  RT 60\n  TREE :size * 0.7\n  LT 30\nEND", "why": "There is no <code>BK :size</code>, so the turtle does not come back. The second tree grows from the top of the first.", "right": "TO TREE :size\n  IF :size < 5 [STOP]\n  FD :size\n  LT 30\n  TREE :size * 0.7\n  RT 60\n  TREE :size * 0.7\n  LT 30\n  BK :size\nEND"},
                         {"wrong": "TO TREE :size\n  IF :size < 5 [STOP]\n  FD :size\n  LT 30\n  TREE :size * 0.7\n  RT 30\n  TREE :size * 0.7\n  LT 30\n  BK :size\nEND", "why": "The turtle only turns 30 to the right, so it faces straight up for the second tree. It needs to turn 60 to reach the other side.", "right": "TO TREE :size\n  IF :size < 5 [STOP]\n  FD :size\n  LT 30\n  TREE :size * 0.7\n  RT 60\n  TREE :size * 0.7\n  LT 30\n  BK :size\nEND"},
                         {"wrong": "TO TREE :size\n  IF :size < 5 [STOP]\n  MAKE \"a 15 + RANDOM 25\n  FD :size\n  LT :a\n  TREE :size * 0.7\n  RT :a * 2\n  TREE :size * 0.7\n  LT :a\n  BK :size\nEND", "why": "MAKE without LOCAL changes one shared box. The smaller trees change <code>:a</code> and the turtle comes back at the wrong angle.", "right": "TO TREE :size\n  IF :size < 5 [STOP]\n  LOCAL \"a\n  MAKE \"a 15 + RANDOM 25\n  FD :size\n  LT :a\n  TREE :size * 0.7\n  RT :a * 2\n  TREE :size * 0.7\n  LT :a\n  BK :size\nEND"}],
            "practice": [
                {"level": "Easy", "title": "Plant a tree", "task": "<p>TREE is written for you. Plant a tree on the ground at <code>[0 -100]</code> with a trunk of 30.</p>",
                 "starter": TREE + ["; move to the ground and draw"], "solution": TREE + GROUND + ["SETH 0", "TREE 30"],
                 "explain": pts("Lift the pen to move to the ground, then put it down and face up before you draw.")},
                {"level": "Medium", "title": "A bushy tree", "task": "<p>Change TREE so that each branch is 0.8 times as long as the one before, and the cut-off is 8. Draw it with a trunk of 40.</p>",
                 "starter": ["TO TREE :size", "  IF :size < 5 [STOP]", "  FD :size", "  LT 30", "  TREE :size * 0.7", "  RT 60", "  TREE :size * 0.7", "  LT 30", "  BK :size", "END", "PU SETXY 0 -100 PD SETH 0", "TREE 40"],
                 "solution": ["TO TREE :size", "  IF :size < 8 [STOP]", "  FD :size", "  LT 30", "  TREE :size * 0.8", "  RT 60", "  TREE :size * 0.8", "  LT 30", "  BK :size", "END", "PU SETXY 0 -100 PD SETH 0", "TREE 40"],
                 "explain": pts("A bigger ratio makes the branches longer, so the tree is fuller.", "A higher cut-off stops sooner, so the tree has fewer tiny twigs.")},
                {"level": "Challenge", "title": "An autumn tree", "task": "<p>Draw the random tree from the lesson: brown branches, green twigs under 12, and its own random angle for each branch. Use a trunk of 40.</p>",
                 "starter": ["; TO TREE :size with LOCAL \"a and RANDOM", "PU SETXY 0 -100 PD SETH 0", "; TREE 40"], "solution": RTREE + ["PU SETXY 0 -100 PD SETH 0", "TREE 40"],
                 "explain": pts("<code>LOCAL \"a</code> gives every call its own angle.", "<code>15 + RANDOM 25</code> gives an angle from 15 to 39, so each run draws a different tree.")}]
        },
        {
            "id": "section-7-quiz-and-project", "lesson": "section-7-quiz-and-project", "title": "Project: a forest",
            "intro": "<p>The forest project puts the whole section together. Four small jobs: a tree that uses recursion and RANDOM, colours, a random place on the ground, and a loop that plants many trees.</p>",
            "terms": [{"term": "FOREST", "say": "your procedure that plants many random trees along the ground."},
                      {"term": "FOR", "say": "repeats with a counter. Here it plants one tree for each number from 1 to :count."}],
            "steps": ["Write <code>TREE :size</code> with <code>LOCAL \"a</code> and a random angle.",
                      "Make the branches brown and the small twigs green with <code>IFELSE :size < 12</code>.",
                      "Choose a random place: <code>MAKE \"x -120 + RANDOM 240</code>, then <code>PU SETXY :x -100 PD SETH 0</code>.",
                      "Wrap it in a loop: <code>FOR [i 1 :count 1] [...]</code>. Give each tree a random size too, such as <code>30 + RANDOM 16</code>."],
            "images": [img("logo2-forest-plan.svg", "Four small jobs: a recursive tree, colours, a random place and a FOREST loop."),
                       img("logo2-forest-finished.svg", "A finished forest of six random trees on a green ground line.")],
            "example": {"title": "a forest of four", "intro": "<p>Each run plants four different trees.</p>",
                        "code": RTREE + FOREST + GROUND_LINE + ["FOREST 4"],
                        "explain": ["The ground line is drawn first, so the trees stand on it.", "Each pass of the loop picks a new place and a new size.", "Run it again and the forest changes: this is RANDOM at work."]},
            "mistakes": [{"wrong": "FOR [i 1 :count 1] [\n  PU SETXY 0 -100 PD SETH 0\n  TREE 30 + RANDOM 16\n]", "why": "Every tree is planted at the same place, so they all grow on top of each other.", "right": "FOR [i 1 :count 1] [\n  MAKE \"x -120 + RANDOM 240\n  PU SETXY :x -100 PD SETH 0\n  TREE 30 + RANDOM 16\n]"},
                         {"wrong": "FOR [i 1 :count 1] [\n  MAKE \"x -120 + RANDOM 240\n  PU SETXY :x -100 PD\n  TREE 30 + RANDOM 16\n]", "why": "There is no <code>SETH 0</code>, so after the first tree the turtle may not face up.", "right": "FOR [i 1 :count 1] [\n  MAKE \"x -120 + RANDOM 240\n  PU SETXY :x -100 PD SETH 0\n  TREE 30 + RANDOM 16\n]"},
                         {"wrong": "TREE 30 + RANDOM 16", "why": "On its own this line is fine, but without a loop only one tree is planted. Put it inside FOR to plant a forest.", "right": "FOR [i 1 :count 1] [TREE 30 + RANDOM 16]"}],
            "practice": [
                {"level": "Easy", "title": "Ground and one tree", "task": "<p>The random TREE is written for you. Draw the green ground line, then plant one tree at the middle of it.</p>",
                 "starter": RTREE + ["; draw the ground", "; plant one tree"], "solution": RTREE + GROUND_LINE + ["PU SETXY 0 -100 PD SETH 0", "TREE 40"],
                 "explain": pts("The ground line is a line from <code>[-190 -100]</code> to <code>[190 -100]</code>.", "The tree stands on it at <code>[0 -100]</code>.")},
                {"level": "Medium", "title": "FOREST", "task": "<p>Write <code>FOREST :count</code> that plants a tree at a random place for each number from 1 to count. Plant 5 trees.</p>",
                 "starter": RTREE + GROUND_LINE + ["; TO FOREST :count ... END", "; FOREST 5"], "solution": RTREE + GROUND_LINE + FOREST + ["FOREST 5"],
                 "explain": pts("<code>-120 + RANDOM 240</code> gives a number from -120 to 119, which keeps the trees on the screen.", "The loop picks a new place on each pass.")},
                {"level": "Challenge", "title": "A bigger forest", "task": "<p>Plant 9 trees, and give each a random size from 30 to 45. Draw the ground line first.</p>",
                 "starter": RTREE + GROUND_LINE + FOREST[:4] + ["    ; TREE with a random size", "  ]", "END", "; FOREST 9"], "solution": RTREE + GROUND_LINE + FOREST + ["FOREST 9"],
                 "explain": pts("<code>30 + RANDOM 16</code> gives a size from 30 to 45.", "More trees need no new code: only the number in <code>FOREST 9</code> changes.")}]
        },
    ],
}

(ROOT / "notes-7.json").write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-7.json:", len(notes["concepts"]), "concepts")
