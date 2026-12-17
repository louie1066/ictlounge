# Source of content/logo-course-2/section-4.json. Edit the JSON directly for small changes.
"""Writes content/logo-course-2/section-4.json (Logo Course 2, Section 4: Loops That Stop When You Say).
Reading level about 11 to 12 years. Cambridge IGCSE pseudocode sits beside the Logo (approved for Sections 1, 3, 4 and 8):
WHILE ... DO ... ENDWHILE, REPEAT ... UNTIL, FOR ... TO ... STEP ... NEXT, INPUT and OUTPUT.
Engine facts used here (probed, see the PR 4 handover):
  - WHILE [question] [commands] and UNTIL [question] [commands] both ask their question BEFORE each pass, so either can run
    zero times. Cambridge REPEAT ... UNTIL asks at the end (a post-condition loop); lesson 3 teaches the difference;
  - FOR [i 10 100 10] [ ... ]: start, end and an optional step; a negative step counts down; a start past the end runs zero times;
  - RANDOM 4 gives 0, 1, 2 or 3; RT 90 * RANDOM 4 turns 0, 90, 180 or 270;
  - READWORD waits for a typed answer. A typed number works in sums and comparisons; a typed word in a comparison is a mistake.
    Submit types the step's "inputs" (and with_input checks type their own); test-tasks.js uses "test_inputs" for examples;
  - a WHILE or UNTIL that never stops is stopped after 60,000 moves with the hint "Does something inside your WHILE or UNTIL
    loop change the answer to its question?" (engine change in this PR)."""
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


def out_lacks(text, label, fail):
    return {"type": "output", "lacks": text, "label": label, "fail": fail}


def loop(kind, label, fail):
    return {"type": "uses_loop", "kind": kind, "label": label, "fail": fail}


def ends_at(x, y, label, fail):
    return {"type": "ends_at", "x": x, "y": y, "label": label, "fail": fail}


def typing(inputs, checks, label, fail):
    return {"type": "with_input", "inputs": inputs, "checks": checks, "label": label, "fail": fail}


def task(step, outline="off"):
    """A code task with a dotted target: the outline starts hidden (Show outline brings it back), or showing on project parts."""
    step["outline"] = outline
    return step


def grownup(text):
    return f'<aside class="lc-grownup"><p class="lc-grownup-title">Grown-up corner</p>{text}</aside>'


PREDICT = "Predict what happens. Choose your answer, then run the code to check."

# ---------------------------------------------------------------- Lesson 1: REPEAT vs WHILE
L1 = {
    "id": "repeat-vs-while",
    "title": "REPEAT or WHILE: Two Kinds of Loop",
    "summary": "Learn the difference between a loop that counts and a loop that asks a question, and write a WHILE loop with a counter.",
    "steps": [
        {"type": "learn", "title": "Two kinds of loop",
         "html": "<p>Running the same commands again and again is called <strong>iteration</strong>. You already know one way to do it: <code>REPEAT</code>.</p><!--term-->"
                 "<p><code>REPEAT 4</code> runs its list exactly 4 times. You know the number before the loop starts. A loop like this is a <strong>count-controlled loop</strong>.</p><!--term-->"
                 "<p>But sometimes you do not know how many times. Think of a game: <em>keep guessing until you get it right</em>. A loop that keeps going until a question changes its answer is a <strong>condition-controlled loop</strong>. The picture shows both kinds.</p><!--term-->",
         "image": img("logo2-two-loops.svg", "Two kinds of loop. A count-controlled loop, REPEAT 4, runs exactly 4 times, shown as four ticks. A condition-controlled loop asks a question each time, such as: is YCOR less than 100? It goes round while the answer is yes and stops when the answer is no."),
         "code": ["REPEAT 4 [FD 60 RT 90]"],
         "pseudo": ["FOR Side ← 1 TO 4", "  CALL Forward(60)", "  CALL Right(90)", "NEXT Side"],
         "after": "<ul><li>Try it. <code>REPEAT 4</code> draws a square, because it runs exactly 4 times.</li><li>In pseudocode, a count-controlled loop is a <code>FOR</code> loop. It ends with <code>NEXT</code>.</li></ul>",
         "terms": [{"word": "Iteration", "say": "Running the same commands again and again, using a loop.", "eg": "REPEAT 4 [FD 60 RT 90]"},
                   {"word": "Count-controlled loop", "say": "A loop that runs a set number of times.", "eg": "REPEAT 4 [ ... ]", "mark": "4"},
                   {"word": "Condition-controlled loop", "say": "A loop that keeps going until a condition changes.", "eg": "WHILE [YCOR < 100] [ ... ]", "mark": "YCOR < 100"}],
         "cheat": [{"code": "REPEAT 4 [ ... ]", "say": "A count-controlled loop: runs exactly 4 times."}]},
        {"type": "learn", "title": "WHILE: a loop that asks a question",
         "html": "<p>In Logo, <code>WHILE</code> makes a condition-controlled loop. It has two lists:</p>"
                 "<ul><li>the <strong>question</strong> in the first square brackets,</li><li>the <strong>commands</strong> in the second square brackets.</li></ul>"
                 "<p>Logo asks the question. If the answer is <code>true</code>, it runs the commands, then goes back and asks again. When the answer is <code>false</code>, the loop ends. Follow the flowchart in the picture.</p>",
         "image": img("logo2-while-flow.svg", "A flowchart for WHILE [YCOR < 100] [FD 30]. The diamond asks: is YCOR less than 100? If yes, FD 30 runs and the arrow goes back up to the question. If no, the loop ends and PRINT YCOR runs."),
         "code": ["WHILE [YCOR < 100] [FD 30]", "PRINT YCOR"],
         "pseudo": ["WHILE YCor < 100 DO", "  CALL Forward(30)", "ENDWHILE", "OUTPUT YCor"],
         "after": "<ul><li>Try it. The turtle moves up 30 at a time. The Output panel shows <code>120</code>.</li><li>After 3 moves the turtle is at 90. 90 is less than 100, so it moves once more, to 120. Now the answer is false, so the loop ends.</li><li>The loop did not know it would run 4 times. It just kept asking.</li><li>In pseudocode, the loop is <code>WHILE</code> ... <code>DO</code> ... <code>ENDWHILE</code>.</li></ul>",
         "cheat": [{"code": "WHILE [YCOR < 100] [FD 30]", "say": "Keep moving while the question is true."}, {"code": "WHILE ... DO ... ENDWHILE", "say": "Pseudocode for a WHILE loop."}]},
        {"type": "learn", "title": "A WHILE loop with a counter",
         "html": "<p>You can make <code>WHILE</code> count, too. Use a counter variable. Start it at 0 and add 1 each time round. The question asks if the counter is still less than 4.</p>"
                 "<p>The picture shows the same square drawn both ways. <code>REPEAT</code> is shorter, so use it when you know the number. Use <code>WHILE</code> when you do not.</p>"
                 "<p>Do not forget the line that adds 1. Without it, <code>:n</code> stays 0, the answer is always true, and the loop never stops.</p>",
         "image": img("logo2-repeat-as-while.svg", "The same square written two ways. REPEAT 4 [FD 60 RT 90] counts for you. The WHILE version uses a counter: MAKE \"n 0, then WHILE [:n < 4] [FD 60 RT 90 MAKE \"n :n + 1]. The counter goes 0, 1, 2, 3, 4, and at 4 the loop stops."),
         "code": ["MAKE \"n 0", "WHILE [:n < 4] [FD 60 RT 90 MAKE \"n :n + 1]", "PRINT :n"],
         "pseudo": ["N ← 0", "WHILE N < 4 DO", "  CALL Forward(60)", "  CALL Right(90)", "  N ← N + 1", "ENDWHILE", "OUTPUT N"],
         "after": "<ul><li>Try it. The same square appears, and the Output panel shows <code>4</code>.</li><li>When <code>:n</code> reaches 4, the question <code>:n &lt; 4</code> is false, so the loop ends.</li></ul>",
         "cheat": [{"code": "MAKE \"n 0", "say": "Start a counter at 0, before the loop."}, {"code": "WHILE [:n < 4] [ ... MAKE \"n :n + 1]", "say": "Count inside a WHILE loop."}],
         "remember": ["<strong>Iteration</strong> means repeating commands with a loop.", "A <strong>count-controlled loop</strong> (<code>REPEAT</code>, or <code>FOR</code> in pseudocode) runs a set number of times.",
                      "A <strong>condition-controlled loop</strong> (<code>WHILE</code>) keeps asking a question, and stops when the answer changes.", "A <code>WHILE</code> loop that counts must change its counter, or it never stops."]},
        {"type": "quiz", "ask": "Which of these is a count-controlled loop?", "options": ["REPEAT 6 [FD 50 RT 60]", "WHILE [XCOR < 100] [FD 10]", "WHILE [:guess <> 7] [ ... ]", "IF :n > 6 [FD 50]"], "answer": 0,
         "explain": "REPEAT 6 runs exactly 6 times, so it is count-controlled. The WHILE loops keep asking a question. IF is not a loop at all."},
        {"type": "quiz", "ask": "When is a condition-controlled loop the best choice?", "options": ["When you do not know how many times the loop will run", "When you want exactly 4 sides", "When there are no variables", "When the loop must run once only"], "answer": 0,
         "explain": "A condition-controlled loop keeps going until a question changes its answer, so it fits when the number of times is not known before the loop starts."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"n 0", "WHILE [:n < 3] [PRINT :n MAKE \"n :n + 1]"],
         "options": ["0, 1, 2", "1, 2, 3", "0, 1, 2, 3", "3"], "answer": 0,
         "explain": ":n starts at 0, so the first number printed is 0. After 2 is printed, :n becomes 3. 3 is not less than 3, so the loop ends before it prints 3."},
        {"type": "quiz", "ask": "A WHILE loop always runs its commands at least once.", "options": ["True", "False"], "answer": 1,
         "explain": "False. WHILE asks its question first. If the answer is false at the start, the commands never run."},
        {"type": "fill", "ask": "Finish the loop so it draws a hexagon: 6 sides of 50.",
         "code": ["MAKE \"n 0", "WHILE [:n [[<]] 6] [FD 50 RT 60 MAKE \"n :n [[+]] 1]"], "extra": [">", "-"],
         "explain": "The loop runs while :n is less than 6, and :n goes up by 1 each time. So it runs 6 times: for 0, 1, 2, 3, 4 and 5."},
        {"type": "code", "title": "Spot the bug: the loop that never stops",
         "html": "<p>This program should draw a square with sides of 60, using a <code>WHILE</code> loop with a counter.</p>"
                 "<p>Press ▶ Run. Logo stops the program and shows a yellow Fix this box. Find out why, and fix the bug.</p>",
         "starter": ["MAKE \"n 0", "WHILE [:n < 4] [FD 60 RT 90]"],
         "trace": ["REPEAT 4 [FD 60 RT 90]"],
         "hint": "The counter :n stays 0, so :n < 4 is always true. Add MAKE \"n :n + 1 inside the loop.",
         "checks": [VALID, shape("Draws a square with sides of 60", "Your drawing is not a square with sides of 60 yet."),
                    loop("WHILE", "Uses a WHILE loop", "Keep the WHILE loop. Make it stop by changing the counter.")],
         "solution": ["MAKE \"n 0", "WHILE [:n < 4] [FD 60 RT 90 MAKE \"n :n + 1]"]},
        task({"type": "code", "title": "Your turn: a triangle with WHILE",
              "html": "<p>Draw a triangle with sides of <strong>100</strong>. Turn <code>RT 120</code> at each corner.</p>"
                      "<p>Do not use <code>REPEAT</code>. Use a <code>WHILE</code> loop with a counter that goes up by 1 each time.</p>",
              "starter": ["; Start a counter at 0", "; WHILE the counter is less than 3: FD 100, RT 120, add 1"],
              "trace": ["REPEAT 3 [FD 100 RT 120]"],
              "pseudo": ["N ← 0", "WHILE N < 3 DO", "  CALL Forward(100)", "  CALL Right(120)", "  N ← N + 1", "ENDWHILE"],
              "hint": "MAKE \"n 0, then WHILE [:n < 3] [FD 100 RT 120 MAKE \"n :n + 1].",
              "checks": [VALID, shape("Draws a triangle with sides of 100", "Your drawing is not a triangle with sides of 100 yet."),
                         loop("WHILE", "Uses a WHILE loop", "Use WHILE with a question in square brackets, like WHILE [:n < 3] [ ... ]."),
                         lacks(r"\bREPEAT\b", "Does not use REPEAT", "This time, do not use REPEAT. Use WHILE and a counter.")],
              "solution": ["MAKE \"n 0", "WHILE [:n < 3] [FD 100 RT 120 MAKE \"n :n + 1]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 2: WHILE
SPIRAL = ["MAKE \"len 5", "WHILE [:len < 150] [FD :len RT 90 MAKE \"len :len + 5]"]
EDGE = ["MAKE \"len 10", "WHILE [XCOR < 140] [FD :len RT 90 MAKE \"len :len + 10]"]
L2 = {
    "id": "while-loops",
    "title": "WHILE: Keep Going While It Is True",
    "summary": "Draw a spiral that grows until it is big enough, stop it at the edge of the screen, and find out why some loops never stop.",
    "steps": [
        {"type": "learn", "title": "A spiral that grows",
         "html": "<p>A spiral is made of lines that get longer and longer. Each time round the loop, the turtle draws a line of <code>:len</code>, turns, and makes <code>:len</code> 5 longer.</p>"
                 "<p>The loop keeps going <strong>while</strong> <code>:len</code> is less than 150. You do not have to work out how many lines that is. The question does it for you.</p>"
                 "<p><code>WHILE</code> asks its question <strong>before</strong> it runs the commands. A loop that asks first is a <strong>pre-condition loop</strong>.</p><!--term-->",
         "image": img("logo2-while-spiral.svg", "A square spiral. The first line is 5 long, then 10, then 15, and each line is 5 longer than the one before. The loop asks :len < 150 before each line. When :len reaches 150 the answer is false and the spiral stops."),
         "code": SPIRAL + ["PRINT :len"],
         "pseudo": ["Len ← 5", "WHILE Len < 150 DO", "  CALL Forward(Len)", "  CALL Right(90)", "  Len ← Len + 5", "ENDWHILE", "OUTPUT Len"],
         "after": "<ul><li>Try it. The spiral grows out from the middle. The Output panel shows <code>150</code>.</li><li>Change <code>150</code> to <code>80</code> and run it again. The spiral is smaller, and you did not change anything else.</li></ul>",
         "terms": [{"word": "WHILE", "say": "Runs its commands again and again while its question is true.", "eg": "WHILE [:len < 150] [ ... ]", "mark": "WHILE"},
                   {"word": "Pre-condition loop", "say": "A loop that asks its question before the commands. It can run zero times.", "eg": "WHILE ... DO ... ENDWHILE", "mark": "WHILE"}],
         "cheat": [{"code": "WHILE [:len < 150] [FD :len RT 90 MAKE \"len :len + 5]", "say": "A spiral that grows until :len reaches 150."}]},
        {"type": "learn", "title": "Stop at the edge",
         "html": "<p>The question does not have to be about a counter. It can ask where the turtle is. This spiral stops when the turtle reaches the right side of the screen.</p>"
                 "<p>The question is <code>XCOR &lt; 140</code>. As long as the turtle is left of 140, the loop goes on. Look at the picture: the spiral stops at the red line at x = 140.</p>",
         "image": img("logo2-spiral-edge.svg", "A square spiral with a red line at x = 140. The loop WHILE [XCOR < 140] keeps drawing while the turtle is left of the line. The last line takes the turtle to x = 140, the question becomes false, and the spiral stops."),
         "code": EDGE + ["PRINT XCOR"],
         "pseudo": ["Len ← 10", "WHILE XCor < 140 DO", "  CALL Forward(Len)", "  CALL Right(90)", "  Len ← Len + 10", "ENDWHILE", "OUTPUT XCor"],
         "after": "<ul><li>Try it. The Output panel shows <code>140</code>.</li><li>Nobody told the loop how many lines to draw. It drew 26, because that is when the turtle reached the line.</li></ul>",
         "cheat": [{"code": "WHILE [XCOR < 140] [ ... ]", "say": "Keep going while the turtle is left of x = 140."}]},
        {"type": "learn", "title": "A loop that never stops",
         "html": "<p>Every <code>WHILE</code> loop needs something inside it that can change the answer to its question. If nothing changes it, the answer stays true forever. A loop that never stops is an <strong>infinite loop</strong>.</p><!--term-->"
                 "<p>Look at the picture. The line <code>MAKE \"len :len + 5</code> is missing, so <code>:len</code> stays 5. The turtle keeps drawing the same small square, round and round.</p>"
                 "<p>Logo stops a program like this after 60,000 moves and shows a yellow Fix this box. Ask yourself: <em>what inside the loop changes the answer?</em></p>",
         "image": img("logo2-infinite-loop.svg", "An infinite loop. WHILE [:len < 150] [FD :len RT 90] has no line that changes :len. :len stays 5, so :len < 150 is always true and the loop goes round forever. The fix is to add MAKE \"len :len + 5 inside the loop."),
         "code": ["MAKE \"len 10", "WHILE [:len < 70] [FD :len RT 120 MAKE \"len :len + 10]"],
         "after": "<ul><li>Try it. This triangle spiral stops, because <code>:len</code> grows by 10 each time.</li><li>Now delete <code>MAKE \"len :len + 10</code> and run it again. Read the Fix this box, then put the line back.</li></ul>",
         "terms": [{"word": "Infinite loop", "say": "A loop that never stops, because nothing changes the answer to its question.", "eg": "WHILE [:len < 150] [FD :len RT 90]"}],
         "cheat": [{"code": "MAKE \"len :len + 10", "say": "Inside the loop: change the value the question asks about."}],
         "remember": ["<code>WHILE</code> keeps running its commands while its question is <code>true</code>.", "It is a <strong>pre-condition loop</strong>: it asks first, so it can run zero times.",
                      "The question can ask about a counter, a length, or where the turtle is.", "Something inside the loop must change the answer, or you get an <strong>infinite loop</strong>."]},
        {"type": "quiz", "ask": "When does WHILE ask its question?", "options": ["Before each pass through the commands", "Only once, at the very start", "After all the commands have run", "Only when the answer is false"], "answer": 0,
         "explain": "WHILE asks before each pass. That is why it is called a pre-condition loop."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"n 10", "WHILE [:n < 5] [PRINT :n MAKE \"n :n + 1]", "PRINT [End]"],
         "options": ["End only", "10, then End", "5, 6, 7, 8, 9, then End", "It never stops"], "answer": 0,
         "explain": ":n starts at 10. 10 is not less than 5, so the answer is false at once and the commands never run. Logo goes straight to PRINT [End]."},
        {"type": "quiz", "ask": "Why does WHILE [:size < 100] [FD :size RT 90] never stop?", "options": [":size never changes inside the loop", "The question needs a THEN", "RT 90 is not allowed in a loop", "100 is too big"], "answer": 0,
         "explain": "Nothing inside the loop changes :size, so :size < 100 stays true forever. Add MAKE \"size :size + 10 inside the loop."},
        {"type": "quiz", "ask": "A WHILE loop can run its commands zero times.", "options": ["True", "False"], "answer": 0,
         "explain": "True. If the question is false the first time it is asked, the commands are skipped."},
        {"type": "fill", "ask": "Finish the spiral so it stops when the turtle reaches x = 140, and each line is 10 longer.",
         "code": ["MAKE \"len 10", "WHILE [XCOR [[<]] 140] [FD :len RT 90 MAKE \"len :len [[+]] 10]"], "extra": [">", "-"],
         "explain": "The loop goes on while the turtle is left of 140, so the sign is <. Each pass makes :len 10 longer, so the sign is +."},
        task({"type": "code", "title": "Spot the bug: nothing happens",
              "html": "<p>This program should draw a spiral that grows by 5 each time, until <code>:len</code> reaches 150.</p>"
                      "<p>Press ▶ Run. Nothing is drawn! Find out why, and fix the bug.</p>",
              "starter": ["MAKE \"len 5", "WHILE [:len > 150] [FD :len RT 90 MAKE \"len :len + 5]"],
              "trace": SPIRAL,
              "hint": ":len starts at 5. Is 5 more than 150? The answer is false, so the loop runs zero times. The loop should go on while :len is less than 150.",
              "checks": [VALID, shape("Draws the spiral", "Your drawing is not the spiral yet. Press Show outline to see the target."),
                         loop("WHILE", "Uses a WHILE loop", "Keep the WHILE loop and fix its question.")],
              "solution": SPIRAL}),
        task({"type": "code", "title": "Your turn: a triangle spiral",
              "html": "<p>Draw a triangle spiral. Start with <code>:len</code> at <strong>10</strong>. Each time round: <code>FD :len</code>, <code>RT 120</code>, and make <code>:len</code> <strong>10</strong> longer.</p>"
                      "<p>Keep going <strong>while</strong> <code>:len</code> is <strong>150 or less</strong>, so the last line is 150 long.</p>",
              "starter": ["; Start :len at 10", "; WHILE :len is 150 or less: FD :len, RT 120, add 10 to :len"],
              "trace": ["MAKE \"len 10", "WHILE [:len <= 150] [FD :len RT 120 MAKE \"len :len + 10]"],
              "pseudo": ["Len ← 10", "WHILE Len <= 150 DO", "  CALL Forward(Len)", "  CALL Right(120)", "  Len ← Len + 10", "ENDWHILE"],
              "hint": "MAKE \"len 10, then WHILE [:len <= 150] [FD :len RT 120 MAKE \"len :len + 10]. The sign <= lets 150 in.",
              "checks": [VALID, shape("Draws the triangle spiral, up to a line of 150", "Your drawing is not the target spiral yet. Is the last line 150 long? Use <= so 150 counts."),
                         loop("WHILE", "Uses a WHILE loop", "Use WHILE with a question about :len."),
                         lacks(r"\bREPEAT\b", "Does not use REPEAT", "Use WHILE, not REPEAT, for this spiral.")],
              "solution": ["MAKE \"len 10", "WHILE [:len <= 150] [FD :len RT 120 MAKE \"len :len + 10]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 3: UNTIL
HOME = ["PU SETXY -150 0 PD", "SETH 90", "UNTIL [XCOR >= 0] [FD 25]"]
L3 = {
    "id": "until-loops",
    "title": "UNTIL: Keep Going Until It Is True",
    "summary": "Use UNTIL to keep going until the turtle gets home, turn a WHILE question round into an UNTIL question, and meet REPEAT ... UNTIL in pseudocode.",
    "steps": [
        {"type": "learn", "title": "UNTIL: stop when the answer is yes",
         "html": "<p><code>UNTIL</code> is the other condition-controlled loop. It works like <code>WHILE</code>, but the question is turned round: the loop keeps going <strong>until</strong> the answer is <code>true</code>.</p><!--term-->"
                 "<p>Here the turtle starts on the left at x = -150. It walks right, 25 steps at a time, until it reaches home at x = 0. You can read the loop like a sentence: <em>until x is 0 or more, go forward 25</em>.</p>",
         "image": img("logo2-until-home.svg", "The turtle walks home with UNTIL [XCOR >= 0] [FD 25]. It starts at x = -150 and moves right 25 at a time: -125, -100, -75, -50, -25 and 0. At 0 the question XCOR >= 0 is true, so the loop stops. It took 6 moves."),
         "code": HOME + ["PRINT XCOR"],
         "pseudo": ["CALL MoveTo(-150, 0)", "CALL Heading(90)", "WHILE XCor < 0 DO", "  CALL Forward(25)", "ENDWHILE", "OUTPUT XCor"],
         "after": "<ul><li>Try it. The turtle stops at home, and the Output panel shows <code>0</code>.</li><li>The pseudocode uses <code>WHILE</code> with the question turned round. You will see why in two steps' time.</li></ul>",
         "terms": [{"word": "UNTIL", "say": "Runs its commands again and again until its question is true.", "eg": "UNTIL [XCOR >= 0] [FD 25]", "mark": "UNTIL"}],
         "cheat": [{"code": "UNTIL [XCOR >= 0] [FD 25]", "say": "Keep going until the question is true."}]},
        {"type": "learn", "title": "WHILE and UNTIL are opposites",
         "html": "<p>Any <code>UNTIL</code> loop can be written as a <code>WHILE</code> loop. Just flip the question.</p>"
                 "<ul><li><code>UNTIL [XCOR &gt;= 0]</code> stops when the turtle is at 0 or more.</li><li><code>WHILE [XCOR &lt; 0]</code> goes on while the turtle is less than 0.</li></ul>"
                 "<p>They do exactly the same job. Choose the one that reads more clearly. <em>Until you get home</em> sounds better than <em>while you are not home</em>.</p>",
         "image": img("logo2-while-until-pair.svg", "WHILE and UNTIL do the same job with opposite questions. UNTIL [XCOR >= 0] [FD 25] stops when XCOR >= 0 is true. WHILE [XCOR < 0] [FD 25] stops when XCOR < 0 is false. Opposite pairs: < and >=, > and <=, = and <>."),
         "code": ["PU SETXY -150 0 PD", "SETH 90", "WHILE [XCOR < 0] [FD 25]", "PRINT XCOR"],
         "after": "<ul><li>Try it. The drawing and the answer are the same as with <code>UNTIL</code>.</li><li>The opposite of <code>&lt;</code> is <code>&gt;=</code>, and the opposite of <code>&gt;</code> is <code>&lt;=</code>.</li></ul>",
         "cheat": [{"code": "UNTIL [XCOR >= 0] = WHILE [XCOR < 0]", "say": "Flip the question to swap UNTIL and WHILE."}]},
        {"type": "learn", "title": "REPEAT ... UNTIL in pseudocode",
         "html": "<p>Cambridge pseudocode has a loop called <code>REPEAT</code> ... <code>UNTIL</code>. Take care: it is different from Logo's <code>UNTIL</code>.</p>"
                 "<ul><li>Logo's <code>UNTIL</code> asks its question <strong>first</strong>, like <code>WHILE</code>.</li><li>Pseudocode <code>REPEAT</code> ... <code>UNTIL</code> asks its question <strong>at the end</strong>. So the commands always run at least once.</li></ul>"
                 "<p>A loop that asks its question after the commands is a <strong>post-condition loop</strong>. The picture shows both kinds of flowchart.</p><!--term-->",
         "image": img("logo2-pre-post.svg", "Two flowcharts. A pre-condition loop, like WHILE and Logo's UNTIL, asks its question before the commands, so it can run zero times. A post-condition loop, like pseudocode REPEAT ... UNTIL, runs the commands first and asks the question at the end, so it always runs at least once."),
         "code": ["MAKE \"n 10", "UNTIL [:n > 5] [PRINT :n MAKE \"n :n + 1]", "PRINT [End]"],
         "pseudo": ["N ← 10", "REPEAT", "  OUTPUT N", "  N ← N + 1", "UNTIL N > 5", "OUTPUT \"End\""],
         "after": "<ul><li>Try it. Logo prints only <code>End</code>. 10 is already more than 5, so the commands never run.</li><li>The pseudocode would print 10 first, because it runs the commands before it asks.</li><li>That is why lesson 1's pseudocode used <code>WHILE</code>: it asks first, just like the Logo.</li></ul>",
         "terms": [{"word": "Post-condition loop", "say": "A loop that asks its question after the commands, so it always runs at least once.", "eg": "REPEAT ... UNTIL N > 5", "mark": "UNTIL N > 5"}],
         "cheat": [{"code": "REPEAT ... UNTIL N > 5", "say": "Pseudocode post-condition loop: runs at least once."}],
         "remember": ["<code>UNTIL</code> keeps going until its question is <code>true</code>. <code>WHILE</code> keeps going while it is <code>true</code>.", "Flip the question to swap them: <code>UNTIL [XCOR &gt;= 0]</code> is the same as <code>WHILE [XCOR &lt; 0]</code>.",
                      "Logo's <code>UNTIL</code> asks first, so it can run zero times.", "Pseudocode <code>REPEAT</code> ... <code>UNTIL</code> is a <strong>post-condition loop</strong>: it always runs at least once."]},
        {"type": "quiz", "ask": "When does an UNTIL loop stop?", "options": ["When its question is true", "When its question is false", "After 10 passes", "When the turtle reaches home"], "answer": 0,
         "explain": "UNTIL keeps going until its question becomes true, then it stops. WHILE is the one that stops when its question is false."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"n 1", "UNTIL [:n > 20] [MAKE \"n :n * 2]", "PRINT :n"],
         "options": ["32", "16", "20", "64"], "answer": 0,
         "explain": ":n doubles each time: 2, 4, 8, 16, 32. 16 is not more than 20, so it doubles once more. 32 is more than 20, so the loop stops and 32 is printed."},
        {"type": "quiz", "ask": "Which WHILE loop does the same job as UNTIL [:x > 100] [FD 10]?", "options": ["WHILE [:x <= 100] [FD 10]", "WHILE [:x > 100] [FD 10]", "WHILE [:x < 100] [FD 10]", "WHILE [:x = 100] [FD 10]"], "answer": 0,
         "explain": "Flip the question. UNTIL stops when :x > 100 is true, so WHILE must go on while :x is 100 or less: :x <= 100."},
        {"type": "quiz", "ask": "In Cambridge pseudocode, the commands in REPEAT ... UNTIL always run at least once.", "options": ["True", "False"], "answer": 0,
         "explain": "True. REPEAT ... UNTIL is a post-condition loop. It asks its question after the commands."},
        {"type": "fill", "ask": "Finish the loop so the turtle walks up, 20 at a time, until it reaches y = 100 or more.",
         "code": ["[[UNTIL]] [YCOR [[>=]] 100] [FD 20]", "PRINT YCOR"], "extra": ["WHILE", "<"],
         "explain": "UNTIL keeps going until the question is true. YCOR >= 100 is true once the turtle is at 100 or more. The turtle goes 20, 40, 60, 80, 100, then stops."},
        {"type": "code", "title": "Spot the bug: the turtle walks away",
         "html": "<p>This turtle faces right and moves 30 at a time. It should stop as soon as it has reached or passed <strong>x = 100</strong>. So it should end at <strong>120</strong>.</p>"
                 "<p>Press ▶ Run. Logo stops the program and shows a yellow Fix this box. Find out why, and fix the bug.</p>",
         "starter": ["SETH 90", "UNTIL [XCOR = 100] [FD 30]", "PRINT XCOR"],
         "hint": "The turtle goes 30, 60, 90, 120 ... It jumps over 100, so XCOR = 100 is never true. Use >= so 120 counts as reached.",
         "checks": [VALID, out(["120"], "Prints 120", "The Output panel should show 120. The turtle should stop once it has reached or passed 100."),
                    ends_at(120, 0, "Stops at x = 120", "The turtle should end at x = 120."), loop("UNTIL", "Uses an UNTIL loop", "Keep the UNTIL loop and fix its question.")],
         "solution": ["SETH 90", "UNTIL [XCOR >= 100] [FD 30]", "PRINT XCOR"]},
        {"type": "code", "title": "Your turn: walk home",
         "html": "<p>The first line puts the turtle below home, at y = <strong>-160</strong>, facing up.</p>"
                 "<p>Use <code>UNTIL</code> to move it up <strong>40</strong> at a time until it is home: <code>YCOR</code> is <strong>0 or more</strong>. Then print <strong>Home!</strong></p>",
         "starter": ["PU SETXY 0 -160 PD", "; UNTIL YCOR is 0 or more: FD 40", "; Print Home!"],
         "pseudo": ["CALL MoveTo(0, -160)", "WHILE YCor < 0 DO", "  CALL Forward(40)", "ENDWHILE", "OUTPUT \"Home!\""],
         "hint": "UNTIL [YCOR >= 0] [FD 40], then PRINT [Home!]. The turtle goes -120, -80, -40, 0.",
         "checks": [VALID, out(["Home!"], "Prints Home!", "The Output panel should show Home!"), ends_at(0, 0, "Stops at home (0 0)", "The turtle should end at home, 0 0."),
                    loop("UNTIL", "Uses an UNTIL loop", "Use UNTIL with a question about YCOR.")],
         "solution": ["PU SETXY 0 -160 PD", "UNTIL [YCOR >= 0] [FD 40]", "PRINT [Home!]"]},
    ],
}

# ---------------------------------------------------------------- Lesson 4: FOR with a step
L4 = {
    "id": "for-with-a-step",
    "title": "FOR: Count With a Step",
    "summary": "Use FOR to count with a loop variable, count in steps of 10 or 20, and count down for a lift off.",
    "steps": [
        {"type": "learn", "title": "FOR counts for you",
         "html": "<p><code>FOR</code> is a count-controlled loop, like <code>REPEAT</code>. But it also gives you a variable that holds the count. A variable that a loop changes each time round is a <strong>loop variable</strong>.</p><!--term-->"
                 "<p>The first square brackets hold the variable's name, the start number and the end number. Here <code>:i</code> is 1, then 2, then 3, up to 5.</p>",
         "image": img("logo2-for-counter.svg", "FOR [i 1 5] [PRINT :i]. The first list holds the name i, the start 1 and the end 5. The loop variable :i takes the values 1, 2, 3, 4 and 5, one for each pass, and each pass prints it."),
         "code": ["FOR [i 1 5] [PRINT :i]"],
         "pseudo": ["FOR I ← 1 TO 5", "  OUTPUT I", "NEXT I"],
         "after": "<ul><li>Try it. The Output panel shows 1, 2, 3, 4 and 5.</li><li>In pseudocode it is <code>FOR I ← 1 TO 5</code>. The loop ends with <code>NEXT I</code>.</li></ul>",
         "terms": [{"word": "FOR", "say": "A count-controlled loop with a loop variable that counts from a start to an end.", "eg": "FOR [i 1 5] [PRINT :i]", "mark": "FOR"},
                   {"word": "Loop variable", "say": "A variable that the loop changes each time round.", "eg": "FOR [i 1 5] [PRINT :i]", "mark": ":i"}],
         "cheat": [{"code": "FOR [i 1 5] [PRINT :i]", "say": "Count from 1 to 5. :i holds the count."}, {"code": "FOR I ← 1 TO 5 ... NEXT I", "say": "Pseudocode for a FOR loop."}]},
        {"type": "learn", "title": "Counting in steps",
         "html": "<p>Add a fourth number to count in bigger jumps. The jump is called the <strong>step</strong>. <code>FOR [size 20 100 20]</code> gives <code>:size</code> the values 20, 40, 60, 80 and 100.</p><!--term-->"
                 "<p>Use the loop variable inside the loop. Here each pass draws a square with sides of <code>:size</code>, so the squares grow.</p>",
         "image": img("logo2-for-step.svg", "FOR [size 20 100 20] draws five squares from the same corner with sides of 20, 40, 60, 80 and 100. The start is 20, the end is 100 and the step is 20."),
         "code": ["FOR [size 20 100 20] [REPEAT 4 [FD :size RT 90]]"],
         "pseudo": ["FOR Size ← 20 TO 100 STEP 20", "  FOR Side ← 1 TO 4", "    CALL Forward(Size)", "    CALL Right(90)", "  NEXT Side", "NEXT Size"],
         "after": "<ul><li>Try it. Five squares grow from the same corner.</li><li>In pseudocode, the step comes after <code>STEP</code>.</li><li>There is a <code>REPEAT</code> inside the <code>FOR</code>. One loop inside another is fine.</li></ul>",
         "terms": [{"word": "Step", "say": "How much the loop variable changes each time round.", "eg": "FOR [size 20 100 20]", "mark": "20]"}],
         "cheat": [{"code": "FOR [size 20 100 20] [ ... ]", "say": "Count 20, 40, 60, 80, 100: a step of 20."}, {"code": "FOR Size ← 20 TO 100 STEP 20", "say": "Pseudocode: a FOR loop with a step."}]},
        {"type": "learn", "title": "Counting down",
         "html": "<p>A step can be negative. Then the loop counts down. Start at the big number, end at the small number, and use a step of <code>-1</code>.</p>"
                 "<p>If the start is past the end in the wrong direction, for example <code>FOR [i 5 1 1]</code>, the loop runs zero times.</p>",
         "image": img("logo2-for-countdown.svg", "A countdown with FOR [i 5 1 -1]. The loop variable goes 5, 4, 3, 2, 1, going down by 1 each time because the step is -1. Then Lift off! is printed."),
         "code": ["FOR [i 5 1 -1] [PRINT :i]", "PRINT [Lift off!]"],
         "pseudo": ["FOR I ← 5 TO 1 STEP -1", "  OUTPUT I", "NEXT I", "OUTPUT \"Lift off!\""],
         "after": "<ul><li>Try it. The Output panel counts 5, 4, 3, 2, 1 and then shows <code>Lift off!</code></li><li>Change the step to <code>1</code> and run it again. Nothing is counted, because you cannot count up from 5 to 1.</li></ul>",
         "cheat": [{"code": "FOR [i 5 1 -1] [ ... ]", "say": "Count down: 5, 4, 3, 2, 1."}],
         "remember": ["<code>FOR</code> is a count-controlled loop with a <strong>loop variable</strong>.", "The first list is name, start, end and an optional <strong>step</strong>: <code>FOR [size 20 100 20]</code>.",
                      "A negative step counts down: <code>FOR [i 5 1 -1]</code>.", "In pseudocode: <code>FOR</code> ... <code>TO</code> ... <code>STEP</code>, ending with <code>NEXT</code>."]},
        {"type": "quiz", "ask": "How many times does FOR [i 10 50 10] [ ... ] run?", "options": ["5", "4", "10", "50"], "answer": 0,
         "explain": ":i takes the values 10, 20, 30, 40 and 50. That is 5 passes."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["FOR [n 3 12 3] [PRINT :n]"],
         "options": ["3, 6, 9, 12", "3, 6, 9", "1, 2, 3, 4", "3, 4, 5 ... 12"], "answer": 0,
         "explain": "The start is 3, the end is 12 and the step is 3. So :n is 3, 6, 9 and 12. The end number is included."},
        {"type": "quiz", "ask": "Which pseudocode matches FOR [i 2 10 2] [ ... ]?", "options": ["FOR I ← 2 TO 10 STEP 2", "FOR I ← 2 TO 10", "FOR I ← 10 TO 2 STEP 2", "WHILE I < 10 DO"], "answer": 0,
         "explain": "Start 2, end 10 and step 2 give FOR I ← 2 TO 10 STEP 2. Without STEP, the count would go up by 1."},
        {"type": "quiz", "ask": "FOR is a condition-controlled loop.", "options": ["True", "False"], "answer": 1,
         "explain": "False. FOR counts from a start to an end, so you know how many times it runs. It is count-controlled, like REPEAT."},
        {"type": "fill", "ask": "Finish the code so it draws a fan of lines: one every 15 degrees, from 0 to 90.",
         "code": ["FOR [a 0 90 [[15]] ] [ [[SETH]] :a FD 100 BK 100]"], "extra": ["90", "RT"],
         "explain": "The step is 15, so :a is 0, 15, 30, 45, 60, 75 and 90. SETH :a points the turtle at each angle before it draws a line and comes back."},
        task({"type": "code", "title": "Spot the bug: no squares",
              "html": "<p>This program should draw five squares growing from the same corner, with sides of 10, 20, 30, 40 and 50.</p>"
                      "<p>Press ▶ Run. Nothing is drawn! Find out why, and fix the bug.</p>",
              "starter": ["FOR [s 50 10 10] [REPEAT 4 [FD :s RT 90]]"],
              "trace": ["FOR [s 10 50 10] [REPEAT 4 [FD :s RT 90]]"],
              "hint": "The loop starts at 50 and ends at 10, but the step is +10. You cannot count up from 50 to 10, so it runs zero times. Swap the start and the end.",
              "checks": [VALID, shape("Draws five squares, from 10 to 50", "Your drawing is not the five squares yet. Press Show outline to see the target."),
                         loop("FOR", "Uses a FOR loop", "Keep the FOR loop and fix its numbers.")],
              "solution": ["FOR [s 10 50 10] [REPEAT 4 [FD :s RT 90]]"]}),
        task({"type": "code", "title": "Your turn: growing triangles",
              "html": "<p>Use <code>FOR</code> to draw four triangles from the same corner. The sides are <strong>40</strong>, <strong>80</strong>, <strong>120</strong> and <strong>160</strong>.</p>"
                      "<p>Each triangle is <code>REPEAT 3 [FD :size RT 120]</code>. Work out the start, the end and the step.</p>",
              "starter": ["; FOR :size from 40 to 160, in steps of 40", "; Draw a triangle with sides of :size each time"],
              "trace": ["FOR [size 40 160 40] [REPEAT 3 [FD :size RT 120]]"],
              "pseudo": ["FOR Size ← 40 TO 160 STEP 40", "  FOR Side ← 1 TO 3", "    CALL Forward(Size)", "    CALL Right(120)", "  NEXT Side", "NEXT Size"],
              "hint": "FOR [size 40 160 40] [REPEAT 3 [FD :size RT 120]]. The start is 40, the end is 160 and the step is 40.",
              "checks": [VALID, shape("Draws four triangles, from 40 to 160", "Your drawing is not the four triangles yet. Check the start, the end and the step."),
                         loop("FOR", "Uses a FOR loop", "Use FOR [size 40 160 40] [ ... ] to count the sizes.")],
              "solution": ["FOR [size 40 160 40] [REPEAT 3 [FD :size RT 120]]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 5: random walks and stopping rules
OUTSIDE = ["TO OUTSIDE", "  OUTPUT XCOR > 100 OR XCOR < -100 OR YCOR > 100 OR YCOR < -100", "END"]
WALK = OUTSIDE + ["UNTIL [OUTSIDE] [FD 10 RT 90 * RANDOM 4]", "PRINT OUTSIDE"]
TWO_RULES = OUTSIDE + ["MAKE \"steps 0", "WHILE [:steps < 200 AND NOT OUTSIDE] [", "  FD 10 RT 90 * RANDOM 4", "  MAKE \"steps :steps + 1", "]",
                       "IFELSE OUTSIDE [PRINT [Escaped!]] [PRINT [Tired out]]", "PRINT :steps"]
L5 = {
    "id": "random-walks",
    "title": "Random Walks and Stopping Rules",
    "summary": "Pick random numbers with RANDOM, make the turtle wander at random until it leaves a box, and give a loop two stopping rules.",
    "steps": [
        {"type": "learn", "title": "RANDOM picks a number",
         "html": "<p><code>RANDOM 6</code> gives back a whole number picked by chance, from 0 up to 5. It never gives 6. Each time you run it, you may get a different answer. A number picked by chance is a <strong>random number</strong>.</p><!--term-->"
                 "<p>To roll a dice, you want 1 to 6, not 0 to 5. So add 1: <code>1 + RANDOM 6</code>. The picture shows how it works.</p>",
         "image": img("logo2-random-dice.svg", "RANDOM 6 gives 0, 1, 2, 3, 4 or 5, picked by chance. 1 + RANDOM 6 adds 1, so it gives 1, 2, 3, 4, 5 or 6, like a dice."),
         "code": ["PRINT RANDOM 6", "PRINT 1 + RANDOM 6", "PRINT 1 + RANDOM 6"],
         "after": "<ul><li>Try it a few times. The numbers change each time you press ▶ Run.</li><li>The first line can show 0, but the dice lines never do.</li></ul>"
                  + grownup("<p>In Cambridge pseudocode, <code>RANDOM()</code> gives a number between 0 and 1. Multiply it and round it to get whole numbers: <code>ROUND(RANDOM() * 3, 0)</code> gives 0, 1, 2 or 3. The idea is the same.</p>"),
         "terms": [{"word": "Random number", "say": "A number picked by chance, so you cannot know it before the program runs.", "eg": "1 + RANDOM 6", "mark": "RANDOM 6"}],
         "cheat": [{"code": "RANDOM 6", "say": "A random whole number from 0 to 5."}, {"code": "1 + RANDOM 6", "say": "A dice roll: 1 to 6."}]},
        {"type": "learn", "title": "A random walk",
         "html": "<p>Now let the turtle wander. Each time round the loop it moves 10, then turns <code>RT 90 * RANDOM 4</code>. <code>RANDOM 4</code> is 0, 1, 2 or 3, so the turn is 0, 90, 180 or 270. A path made of random moves is a <strong>random walk</strong>.</p><!--term-->"
                 "<p>How many moves will it take? Nobody knows! So a count-controlled loop is no good. The function <code>OUTSIDE</code> answers <code>true</code> when the turtle has left the box from -100 to 100. The loop keeps going <strong>until</strong> it does.</p>",
         "image": img("logo2-random-walk.svg", "A random walk inside a box from -100 to 100. The turtle starts in the middle and moves 10 at a time, turning 0, 90, 180 or 270 degrees by chance. The loop UNTIL [OUTSIDE] stops when the turtle crosses the edge of the box."),
         "code": WALK,
         "pseudo": ["REPEAT", "  CALL Forward(10)", "  N ← ROUND(RANDOM() * 3, 0)", "  CALL Right(90 * N)", "UNTIL Outside()"],
         "after": "<ul><li>Try it a few times. The path is different every time, and so is its length.</li><li>The Output panel always shows <code>true</code>, because the loop only stops once the turtle is outside.</li><li>The pseudocode uses <code>REPEAT</code> ... <code>UNTIL</code> here. That is fine, because the turtle starts inside the box, so the loop always runs at least once.</li></ul>",
         "terms": [{"word": "Random walk", "say": "A path where each move is picked by chance.", "eg": "FD 10 RT 90 * RANDOM 4", "mark": "RANDOM 4"}],
         "cheat": [{"code": "RT 90 * RANDOM 4", "say": "Turn 0, 90, 180 or 270, picked by chance."}, {"code": "UNTIL [OUTSIDE] [ ... ]", "say": "Keep going until the function OUTSIDE gives true."}]},
        {"type": "learn", "title": "Two stopping rules",
         "html": "<p>A random walk might take a very long time. A careful programmer adds a second rule, so the loop is sure to end. The rule that ends a loop is called a <strong>stopping rule</strong>.</p><!--term-->"
                 "<p>This walk has two stopping rules: <em>stop when the turtle is outside</em>, or <em>stop after 200 steps</em>. The loop keeps going while <strong>both</strong> are still false, so the question uses <code>AND</code> and <code>NOT</code>.</p>"
                 "<p>After the loop, an <code>IFELSE</code> tells you which rule stopped it.</p>",
         "image": img("logo2-two-rules.svg", "A loop with two stopping rules. The question is :steps < 200 AND NOT OUTSIDE. The walk goes on while it has taken fewer than 200 steps and is still inside the box. Rule 1, leaving the box, prints Escaped!. Rule 2, reaching 200 steps, prints Tired out."),
         "code": TWO_RULES,
         "pseudo": ["Steps ← 0", "WHILE Steps < 200 AND NOT Outside() DO", "  CALL Forward(10)", "  N ← ROUND(RANDOM() * 3, 0)", "  CALL Right(90 * N)", "  Steps ← Steps + 1", "ENDWHILE"],
         "after": "<ul><li>Try it a few times. Most walks escape, but some get tired out first.</li><li>The last line shows how many steps the walk took.</li></ul>",
         "terms": [{"word": "Stopping rule", "say": "A condition that ends a loop. A loop can have more than one.", "eg": ":steps < 200 AND NOT OUTSIDE", "mark": ":steps < 200"}],
         "cheat": [{"code": "WHILE [:steps < 200 AND NOT OUTSIDE] [ ... ]", "say": "Two stopping rules: 200 steps, or leaving the box."}],
         "remember": ["<code>RANDOM 6</code> gives a <strong>random number</strong> from 0 to 5. <code>1 + RANDOM 6</code> gives 1 to 6.", "A <strong>random walk</strong> moves and turns by chance, so you cannot know how many moves it takes.",
                      "Use a condition-controlled loop when the number of passes is not known.", "Give a loop a second <strong>stopping rule</strong> so it is sure to end."]},
        {"type": "quiz", "ask": "Which numbers can RANDOM 4 give?", "options": ["0, 1, 2 or 3", "1, 2, 3 or 4", "0, 1, 2, 3 or 4", "Only 4"], "answer": 0,
         "explain": "RANDOM 4 starts at 0 and stops one below 4, so it gives 0, 1, 2 or 3."},
        {"type": "quiz", "ask": "Why does the random walk use a condition-controlled loop?", "options": ["Nobody knows how many moves it will take", "REPEAT cannot hold RANDOM", "It must run exactly 50 times", "UNTIL is faster than REPEAT"], "answer": 0,
         "explain": "Each walk is different, so the number of moves is not known before it starts. The loop keeps asking OUTSIDE until the answer is true."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"n RANDOM 5", "PRINT :n < 5"],
         "options": ["Always true", "Always false", "Sometimes true, sometimes false", "A mistake"], "answer": 0,
         "explain": "RANDOM 5 gives 0, 1, 2, 3 or 4. All of them are less than 5, so the answer is always true, even though :n changes."},
        {"type": "quiz", "ask": "A random walk always takes the same number of steps.", "options": ["True", "False"], "answer": 1,
         "explain": "False. Every turn is picked by chance, so each walk is different and takes a different number of steps."},
        {"type": "fill", "ask": "Finish the code so it rolls a dice: a random number from 1 to 6.",
         "code": ["MAKE \"dice [[1]] + RANDOM [[6]]", "PRINT :dice"], "extra": ["0", "5"],
         "explain": "RANDOM 6 gives 0 to 5. Adding 1 moves the range up to 1 to 6."},
        {"type": "code", "title": "Spot the bug: never outside",
         "html": "<p>This random walk should stop when the turtle leaves the box from -100 to 100. Then the last line prints <code>true</code>.</p>"
                 "<p>Press ▶ Run. Logo stops the program and shows a yellow Fix this box. Look closely at <code>OUTSIDE</code>, and fix the bug.</p>",
         "starter": ["TO OUTSIDE", "  OUTPUT XCOR > 100 AND XCOR < -100 AND YCOR > 100 AND YCOR < -100", "END", "UNTIL [OUTSIDE] [FD 10 RT 90 * RANDOM 4]", "PRINT OUTSIDE"],
         "hint": "Can the turtle be more than 100 and less than -100 at the same time? No, so OUTSIDE is never true. The turtle is outside if it is past any one of the four walls: change every AND to OR.",
         "checks": [VALID, out(["true"], "Prints true", "The Output panel should show true: the walk ends once the turtle is outside."),
                    loop("UNTIL", "Uses an UNTIL loop", "Keep the UNTIL loop and fix OUTSIDE."), has(r"\bOR\b", "OUTSIDE uses OR", "The turtle is outside if it is past one wall or another, so join the questions with OR.")],
         "solution": WALK},
        {"type": "code", "title": "Your turn: count the steps",
         "html": "<p>The function <code>OUTSIDE</code> is done for you. Write a random walk that:</p>"
                 "<ol><li>starts a counter <code>:steps</code> at 0,</li><li>moves <code>FD 10</code> and turns <code>RT 90 * RANDOM 4</code> until the turtle is outside, adding 1 to <code>:steps</code> each time,</li>"
                 "<li>prints the steps with <code>PRINT SE [Steps:] :steps</code>.</li></ol>"
                 "<p>The last line, <code>PRINT OUTSIDE</code>, is done for you. It should show <code>true</code>.</p>",
         "starter": OUTSIDE + ["; Start :steps at 0", "; UNTIL OUTSIDE: move, turn at random, add 1 to :steps", "; Print the steps", "PRINT OUTSIDE"],
         "hint": "MAKE \"steps 0, then UNTIL [OUTSIDE] [FD 10 RT 90 * RANDOM 4 MAKE \"steps :steps + 1], then PRINT SE [Steps:] :steps.",
         "checks": [VALID, out_has("Steps", "Prints the number of steps", "Print the number of steps with PRINT SE [Steps:] :steps."),
                    out_has("true", "Ends outside the box", "PRINT OUTSIDE should show true. Keep the walk going until the turtle is outside."),
                    has(r"\bRANDOM\b", "Turns at random", "Turn with RT 90 * RANDOM 4."), has(r":steps\s*\+\s*1", "Adds 1 to :steps", "Add 1 to :steps each time round, with MAKE \"steps :steps + 1."),
                    loop(["UNTIL", "WHILE"], "Uses a condition-controlled loop", "Use UNTIL [OUTSIDE] [ ... ] or a WHILE loop.")],
         "solution": OUTSIDE + ["MAKE \"steps 0", "UNTIL [OUTSIDE] [FD 10 RT 90 * RANDOM 4 MAKE \"steps :steps + 1]", "PRINT SE [Steps:] :steps", "PRINT OUTSIDE"]},
    ],
}

# ---------------------------------------------------------------- Lesson 6: READWORD keyboard input
ASK_NAME = ["PRINT [What is your name?]", "MAKE \"name READWORD", "PRINT SE [Hello] :name"]
ASK_SIZE = ["PRINT [How big? Type a number.]", "MAKE \"size READWORD", "REPEAT 4 [FD :size RT 90]"]
VALIDATE = ["PRINT [Size? Type 10 to 150]", "MAKE \"size READWORD", "WHILE [:size < 10 OR :size > 150] [", "  PRINT [Please type 10 to 150]", "  MAKE \"size READWORD", "]", "REPEAT 4 [FD :size RT 90]"]
L6 = {
    "id": "readword-input",
    "title": "READWORD: Ask a Question",
    "summary": "Ask the person using your program a question with READWORD, use their answer to draw, and check the answer with a validation loop.",
    "steps": [
        {"type": "learn", "title": "Ask and answer",
         "html": "<p>So far, all the values in your programs were written in the code. Now the person using the program can give it values while it runs. Data that the user gives a program is called <strong>input</strong>.</p><!--term-->"
                 "<p><code>READWORD</code> waits until the user types an answer and presses Enter. Then it gives back what they typed. Store it with <code>MAKE</code>, then use it.</p>",
         "image": img("logo2-readword-flow.svg", "How READWORD works. 1: PRINT asks the question, What is your name? 2: READWORD waits while the user types Sam and presses Enter. 3: MAKE stores Sam in :name. 4: PRINT SE [Hello] :name shows Hello Sam."),
         "code": ASK_NAME, "test_inputs": ["Sam"],
         "pseudo": ["OUTPUT \"What is your name?\"", "INPUT Name", "OUTPUT \"Hello \", Name"],
         "after": "<ul><li>Try it. When the program asks its question, a box appears under the drawing. Type your answer and press Enter.</li><li>The Output panel shows your answer and then <code>Hello</code> with your name.</li><li>In pseudocode, <code>READWORD</code> is <code>INPUT</code>, and it stores the answer straight into a variable.</li></ul>",
         "terms": [{"word": "Input", "say": "Data that the user gives a program while it runs.", "eg": "MAKE \"name READWORD", "mark": "READWORD"},
                   {"word": "READWORD", "say": "Waits for the user to type an answer, then gives it back.", "eg": "MAKE \"name READWORD", "mark": "READWORD"}],
         "cheat": [{"code": "MAKE \"name READWORD", "say": "Wait for a typed answer and store it in :name."}, {"code": "INPUT Name", "say": "Pseudocode for READWORD."}]},
        {"type": "learn", "title": "Use the answer to draw",
         "html": "<p>If the user types a number, you can use it like any other number. Here the answer is the size of a square.</p>"
                 "<p>The same program now draws a different square for each person. The code did not change. Only the input did.</p>",
         "image": img("logo2-input-size.svg", "One program, different inputs. The program asks How big? and draws a square with sides of :size. When the user types 40 it draws a small square. When the user types 120 it draws a big square."),
         "code": ASK_SIZE, "test_inputs": ["80"],
         "pseudo": ["OUTPUT \"How big?\"", "INPUT Size", "FOR Side ← 1 TO 4", "  CALL Forward(Size)", "  CALL Right(90)", "NEXT Side"],
         "after": "<ul><li>Try it. Type <code>80</code> and press Enter.</li><li>Run it again and type <code>30</code>. Then try <code>150</code>.</li><li>What happens if you type a word? Logo shows a mistake, because <code>FD</code> needs a number.</li></ul>",
         "cheat": [{"code": "MAKE \"size READWORD", "say": "Store the typed number, then use :size."}]},
        {"type": "learn", "title": "Check the answer",
         "html": "<p>Users make mistakes. They might type 5000, and the square would not fit on the screen. A check that an input is sensible before it is used is called <strong>validation</strong>.</p><!--term-->"
                 "<p>This program only accepts a size from 10 to 150. A check like this, with a lowest and a highest value, is a <strong>range check</strong>. If the answer is outside the range, a <code>WHILE</code> loop asks again, and keeps asking until the answer is in range.</p><!--term-->",
         "image": img("logo2-validation-loop.svg", "A validation loop. The program asks for a size and reads it. Then a WHILE loop asks: is :size < 10 OR :size > 150? If yes, it prints Please type 10 to 150 and reads the size again. If no, the size is in range and the square is drawn."),
         "code": VALIDATE, "test_inputs": ["5000", "90"],
         "pseudo": ["OUTPUT \"Size? Type 10 to 150\"", "INPUT Size", "WHILE Size < 10 OR Size > 150 DO", "  OUTPUT \"Please type 10 to 150\"", "  INPUT Size", "ENDWHILE"],
         "after": "<ul><li>Try it. Type <code>5000</code> first. The program asks again. Then type <code>90</code>.</li><li>Notice the program reads the answer once <strong>before</strong> the loop, and again <strong>inside</strong> it. Cambridge exam answers use the same pattern.</li></ul>",
         "terms": [{"word": "Validation", "say": "A check that an input is sensible before the program uses it.", "eg": "WHILE [:size > 150] [ ... ]"},
                   {"word": "Range check", "say": "Validation that a number is between a lowest and a highest value.", "eg": ":size < 10 OR :size > 150", "mark": "10"}],
         "cheat": [{"code": "WHILE [:size < 10 OR :size > 150] [ ... MAKE \"size READWORD]", "say": "Keep asking until the answer is in range."}],
         "remember": ["<strong>Input</strong> is data the user gives the program while it runs.", "<code>READWORD</code> waits for a typed answer. In pseudocode it is <code>INPUT</code>.",
                      "<strong>Validation</strong> checks that an input is sensible. A <strong>range check</strong> needs a lowest and a highest value.", "A validation loop reads the answer before the loop and again inside it."]},
        {"type": "quiz", "ask": "What does READWORD do?", "options": ["Waits for the user to type an answer, then gives it back", "Prints a word in the Output panel", "Reads the code out loud", "Picks a word at random"], "answer": 0,
         "explain": "READWORD waits until the user types and presses Enter, then gives back what they typed. PRINT is the one that shows words."},
        {"type": "quiz", "ask": "Which pseudocode word matches READWORD?", "options": ["INPUT", "OUTPUT", "READ", "RETURN"], "answer": 0,
         "explain": "INPUT reads a value from the user. OUTPUT shows a value, like PRINT, and RETURN gives back a function's answer."},
        {"type": "quiz", "predict": True, "ask": "The user types 200, then 50. Predict what the Output panel shows after the question, then run the code and type the same answers to check.",
         "code": ["MAKE \"n READWORD", "WHILE [:n > 100] [PRINT [Too big] MAKE \"n READWORD]", "PRINT :n"], "test_inputs": ["200", "50"],
         "options": ["Too big, then 50", "200, then 50", "Too big, then 200", "50 only"], "answer": 0,
         "explain": "200 is more than 100, so the loop prints Too big and reads again. 50 is not more than 100, so the loop ends and 50 is printed."},
        {"type": "quiz", "ask": "Validation makes sure that the user's answer is correct.", "options": ["True", "False"], "answer": 1,
         "explain": "False. Validation only checks that an answer is sensible, such as a number in range. Someone could type a wrong age that is still in range."},
        {"type": "fill", "ask": "Finish the code so it reads the user's age, then prints Teen only when the age is 13 or more.",
         "code": ["PRINT [How old are you?]", "MAKE \"age [[READWORD]]", "IF :age [[>=]] 13 [PRINT [Teen]]"], "extra": ["PRINT", "<"], "test_inputs": ["14"],
         "explain": "READWORD reads the answer, and MAKE stores it in :age. The sign >= is true for 13 and more."},
        task({"type": "code", "title": "Spot the bug: it never asks again",
              "html": "<p>This program should keep asking until the size is <strong>150 or less</strong>, then draw a square.</p>"
                      "<p>Press ▶ Run and type <code>300</code>. The program never lets you try again, and Logo stops it. Fix the bug.</p>",
              "inputs": ["300", "90"],
              "starter": ["PRINT [How big?]", "MAKE \"size READWORD", "WHILE [:size > 150] [PRINT [Too big. Try again.]]", "REPEAT 4 [FD :size RT 90]"],
              "trace": ["REPEAT 4 [FD 90 RT 90]"],
              "hint": "Nothing inside the loop changes :size, so it is an infinite loop. Read a new answer inside the loop: add MAKE \"size READWORD after the PRINT.",
              "checks": [VALID, out_has("Too big", "Prints Too big. Try again. for 300", "When 300 is typed, the program should print Too big. Try again."),
                         shape("Draws a square with sides of 90", "After 300, Submit types 90. Your program should then draw a square with sides of 90.")],
              "solution": ["PRINT [How big?]", "MAKE \"size READWORD", "WHILE [:size > 150] [PRINT [Too big. Try again.] MAKE \"size READWORD]", "REPEAT 4 [FD :size RT 90]"]}),
        task({"type": "code", "title": "Your turn: any polygon",
              "html": "<p>Write a program that asks <strong>How many sides?</strong>, reads the answer into <code>:sides</code>, and draws a polygon with that many sides of <strong>60</strong>.</p>"
                      "<p>Each turn is <code>360 / :sides</code>. Press ▶ Run and try 3, 5 and 8.</p>",
              "inputs": ["5"],
              "starter": ["; Ask How many sides?", "; Read the answer into :sides", "; Draw the polygon with sides of 60"],
              "trace": ["REPEAT 5 [FD 60 RT 72]"],
              "pseudo": ["OUTPUT \"How many sides?\"", "INPUT Sides", "FOR Side ← 1 TO Sides", "  CALL Forward(60)", "  CALL Right(360 / Sides)", "NEXT Side"],
              "hint": "PRINT [How many sides?], then MAKE \"sides READWORD, then REPEAT :sides [FD 60 RT 360 / :sides].",
              "checks": [VALID, has(r"\bREADWORD\b|\bRW\b", "Reads the answer with READWORD", "Read the answer with MAKE \"sides READWORD."),
                         shape("Draws a pentagon when 5 is typed", "When 5 is typed, your program should draw a pentagon with sides of 60."),
                         typing(["8"], [shape(code=["REPEAT 8 [FD 60 RT 45]"], label="octagon", fail="octagon")], "Draws an octagon when 8 is typed",
                                "When 8 is typed, your program should draw an octagon with sides of 60. Use :sides, not the number 5.")],
              "solution": ["PRINT [How many sides?]", "MAKE \"sides READWORD", "REPEAT :sides [FD 60 RT 360 / :sides]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 7: quiz and Guess my number project
GAME1 = ["MAKE \"secret 37", "MAKE \"guess 0", "WHILE [:guess <> :secret] [", "  PRINT [Guess my number]", "  MAKE \"guess READWORD",
         "  IF :guess > :secret [PRINT [Too high]]", "  IF :guess < :secret [PRINT [Too low]]", "]", "PRINT [You got it!]"]
GAME2 = ["MAKE \"secret 1 + RANDOM 100", "MAKE \"guess 0", "MAKE \"tries 0", "WHILE [:guess <> :secret] [", "  PRINT [Guess a number from 1 to 100]", "  MAKE \"guess READWORD",
         "  MAKE \"tries :tries + 1", "  IF :guess > :secret [PRINT [Too high]]", "  IF :guess < :secret [PRINT [Too low]]", "]", "PRINT [You got it!]", "PRINT SE [Tries:] :tries"]
UP = [str(n) for n in range(1, 101)]
DOWN = list(reversed(UP))
L7 = {
    "id": "section-4-quiz-and-project",
    "title": "Section 4 Quiz and Project: Guess My Number",
    "summary": "Check what you know about WHILE, UNTIL, FOR, RANDOM and READWORD. Then build a Guess my number game that says too high or too low and counts your tries.",
    "steps": [
        {"type": "quiz", "ask": "Which loop runs a set number of times?", "options": ["FOR [i 1 10] [ ... ]", "WHILE [:guess <> 7] [ ... ]", "UNTIL [XCOR > 100] [ ... ]", "UNTIL [OUTSIDE] [ ... ]"], "answer": 0,
         "explain": "FOR counts from 1 to 10, so it is count-controlled. The others keep going until a question changes its answer."},
        {"type": "quiz", "ask": "What does FOR [i 20 5 -5] [PRINT :i] print?", "options": ["20, 15, 10, 5", "5, 10, 15, 20", "20, 15, 10", "Nothing"], "answer": 0,
         "explain": "The step is -5, so the loop counts down from 20 to 5, and the end number is included."},
        {"type": "quiz", "ask": "Which word in Cambridge pseudocode ends a WHILE loop?", "options": ["ENDWHILE", "NEXT", "UNTIL", "ENDIF"], "answer": 0,
         "explain": "WHILE ... DO ends with ENDWHILE. NEXT ends a FOR loop, UNTIL ends a REPEAT loop, and ENDIF ends an IF."},
        {"type": "quiz", "ask": "A loop never stops. What is the most likely cause?", "options": ["Nothing inside it changes the answer to its question", "It uses READWORD", "It has a FOR inside it", "Its question uses AND"], "answer": 0,
         "explain": "If nothing inside the loop can change the answer, the question stays the same forever. That is an infinite loop."},
        {"type": "quiz", "ask": "A WHILE loop is a pre-condition loop.", "options": ["True", "False"], "answer": 0,
         "explain": "True. WHILE asks its question before the commands, so it can run zero times."},
        {"type": "quiz", "ask": "RANDOM 10 can give the number 10.", "options": ["True", "False"], "answer": 1,
         "explain": "False. RANDOM 10 gives 0 to 9. Use 1 + RANDOM 10 for 1 to 10."},
        {"type": "learn", "title": "Plan the game",
         "html": "<p>Now for a project: <strong>Guess my number</strong>. The computer thinks of a number. You guess. After each guess it says <em>Too high</em> or <em>Too low</em>, until you get it. A message that tells the user how they did is called <strong>feedback</strong>.</p><!--term-->"
                 "<p><strong>Step 1: decompose.</strong> There are four jobs: choose the secret number, read a guess, give feedback, and repeat until the guess is right.</p>"
                 "<p><strong>Step 2: choose the loop.</strong> Nobody knows how many guesses it will take, so you need a condition-controlled loop: <em>while the guess is not the secret</em>.</p>"
                 "<p><strong>Step 3: start <code>:guess</code> at 0.</strong> The secret is never 0, so the question is true the first time and the loop runs.</p>",
         "image": img("logo2-guess-plan.svg", "A flowchart for Guess my number. Choose the secret. Set :guess to 0. Then a WHILE loop asks: is :guess not equal to :secret? If yes, read a guess, print Too high or Too low, and ask again. If no, print You got it!"),
         "pseudo": ["Secret ← 37", "Guess ← 0", "WHILE Guess <> Secret DO", "  INPUT Guess", "  IF Guess > Secret", "    THEN", "      OUTPUT \"Too high\"", "  ENDIF",
                    "  IF Guess < Secret", "    THEN", "      OUTPUT \"Too low\"", "  ENDIF", "ENDWHILE", "OUTPUT \"You got it!\""],
         "terms": [{"word": "Feedback", "say": "A message that tells the user how they did.", "eg": "PRINT [Too high]"}],
         "cheat": [{"code": "WHILE [:guess <> :secret] [ ... ]", "say": "Keep going until the guess is right."}]},
        {"type": "learn", "title": "Test with a number you know",
         "html": "<p>A real game picks a random secret. But then you cannot predict what the program should say, so it is hard to test. Programmers first test with a value they choose themselves. A value you choose so you know the right result is a <strong>fixed test value</strong>.</p><!--term-->"
                 "<p>In part 1 the secret is always <strong>37</strong>. The picture shows a test plan: if you type 50, 25 and 37, the game should say <em>Too high</em>, <em>Too low</em>, and then <em>You got it!</em></p>"
                 "<p>In part 2 you swap 37 for <code>1 + RANDOM 100</code>.</p>",
         "image": img("logo2-guess-test.svg", "A test plan with the fixed test value 37. Guess 50 should give Too high. Guess 25 should give Too low. Guess 37 should give You got it!. Each guess halves what is left: 1 to 100, then 26 to 49."),
         "terms": [{"word": "Fixed test value", "say": "A value you choose yourself, so you know what the program should do.", "eg": "MAKE \"secret 37", "mark": "37"}],
         "cheat": [{"code": "MAKE \"secret 37", "say": "Test first with a fixed value. Swap in RANDOM later."}]},
        {"type": "fill", "ask": "Finish the feedback lines. The secret is 37.",
         "code": ["MAKE \"secret 37", "MAKE \"guess 50", "IF :guess [[>]] :secret [PRINT [Too high]]", "IF :guess [[<]] :secret [PRINT [Too low]]"], "extra": ["=", "<>"],
         "explain": "A guess more than the secret is too high, so the first sign is >. A guess less than the secret is too low, so the second sign is <."},
        {"type": "code", "project": True, "title": "Project part 1: the game with a fixed secret",
         "html": "<p>The first two lines are done. Write the rest of the game:</p>"
                 "<ol><li>A <code>WHILE</code> loop that keeps going while <code>:guess</code> is not <code>:secret</code>.</li>"
                 "<li>Inside: print <strong>Guess my number</strong>, read <code>:guess</code> with <code>READWORD</code>, then print <strong>Too high</strong> or <strong>Too low</strong>.</li>"
                 "<li>After the loop: print <strong>You got it!</strong></li></ol>"
                 "<p>Press ▶ Run and play. The secret is 37.</p>",
         "inputs": ["50", "25", "37"],
         "starter": ["MAKE \"secret 37", "MAKE \"guess 0", "; WHILE :guess is not :secret:", ";   print Guess my number and read :guess", ";   print Too high or Too low", "; After the loop, print You got it!"],
         "hint": "WHILE [:guess <> :secret] [ ... ]. Inside: PRINT [Guess my number], MAKE \"guess READWORD, IF :guess > :secret [PRINT [Too high]], IF :guess < :secret [PRINT [Too low]]. After the ], PRINT [You got it!].",
         "checks": [VALID, out(["Too high", "Too low", "You got it!"], "Says Too high, Too low, You got it! for 50, 25, 37", "For 50, 25 and 37 the game should print Too high, then Too low, then You got it!", extra=True),
                    typing(["10", "90", "37"], [out(["Too low", "Too high", "You got it!"], "a", "a", extra=True)], "Says Too low, Too high, You got it! for 10, 90, 37",
                           "For 10, 90 and 37 the game should print Too low, then Too high, then You got it!"),
                    has(r"\bREADWORD\b|\bRW\b", "Reads each guess with READWORD", "Read each guess with MAKE \"guess READWORD, inside the loop."),
                    loop(["WHILE", "UNTIL"], "Uses a condition-controlled loop", "Use WHILE [:guess <> :secret] [ ... ].")],
         "solution": GAME1},
        {"type": "code", "project": True, "title": "Project part 2: a random secret and a tries counter",
         "html": "<p>Now make it a real game. Start from your part 1 code, which is here for you:</p>"
                 "<ol><li>Change the secret to <code>1 + RANDOM 100</code>, and the question to <strong>Guess a number from 1 to 100</strong>.</li>"
                 "<li>Start <code>:tries</code> at 0 before the loop. Add 1 to it after each guess.</li>"
                 "<li>After <strong>You got it!</strong>, print the tries with <code>PRINT SE [Tries:] :tries</code>.</li></ol>"
                 "<p><strong>Submit tests your program for you.</strong> It plays two games. In one it guesses 1, 2, 3 and so on, so it should never hear <em>Too high</em>. In the other it guesses 100, 99, 98 and so on, so it should never hear <em>Too low</em>. Use ▶ Run to play yourself. Can you always win in 7 tries?</p>",
         "starter": GAME1,
         "hint": "MAKE \"secret 1 + RANDOM 100 and MAKE \"tries 0 at the top. Inside the loop, after READWORD: MAKE \"tries :tries + 1. At the end: PRINT SE [Tries:] :tries.",
         "checks": [VALID, has(r"\bRANDOM\b", "Picks the secret at random", "Make the secret 1 + RANDOM 100."),
                    has(r":tries\s*\+\s*1", "Adds 1 to :tries for each guess", "Add 1 to :tries inside the loop, with MAKE \"tries :tries + 1."),
                    typing(UP, [out_has("You got it", "a", "a"), out_has("Tries", "a", "a"), out_lacks("Too high", "a", "a")],
                           "Guessing 1, 2, 3 ... wins, prints the tries, and never says Too high",
                           "When the guesses go up 1, 2, 3 ..., the game should only say Too low, then You got it! and the tries. Check your secret and your feedback."),
                    typing(DOWN, [out_has("You got it", "a", "a"), out_lacks("Too low", "a", "a")],
                           "Guessing 100, 99, 98 ... wins and never says Too low",
                           "When the guesses go down 100, 99, 98 ..., the game should only say Too high, then You got it!")],
         "solution": GAME2},
        {"type": "learn", "title": "Well done, programmer!",
         "html": "<p>You made a real game that talks to its player:</p>"
                 "<ul><li>You used <strong>condition-controlled loops</strong>, <code>WHILE</code> and <code>UNTIL</code>, that stop when you say, and kept them from becoming <strong>infinite loops</strong>.</li>"
                 "<li>You counted with <code>FOR</code> and a <strong>step</strong>, and let <code>RANDOM</code> make choices with a <strong>stopping rule</strong>.</li>"
                 "<li>You read <strong>input</strong> with <code>READWORD</code>, checked it with <strong>validation</strong>, and tested with a <strong>fixed test value</strong>.</li></ul>"
                 "<p>Want more? Add a range check, so a guess under 1 or over 100 is not counted. Or let the turtle move up 10 for each try, to draw a bar of your score. In Section 5 you will keep many values in a list.</p>"},
    ],
}

data = {"lessons": [L1, L2, L3, L4, L5, L6, L7]}
(ROOT / "section-4.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote section-4.json:", sum(len(l["steps"]) for l in data["lessons"]), "steps")
