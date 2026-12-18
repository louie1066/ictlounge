# Source of content/logo-course-2/section-7.json. Edit the JSON directly for small changes.
"""Writes content/logo-course-2/section-7.json (Logo Course 2, Section 7: Recursion and Fractals).
Reading level about 11 to 12 years. No Cambridge pseudocode panel in this section (it is approved only for Sections 1, 3, 4 and 8);
Grown-up corners show the call stack and stack overflow (L1) and Python and Cambridge pseudocode for FACT (L2).
Engine facts used here (probed, see the PR 7 handover):
  - a procedure can call itself. Logo stops a program after 400 waiting calls (LIMIT_DEPTH) with a friendly message;
  - STOP and OUTPUT work inside nested calls; STOP ends only the call it is in;
  - a command may take a sum as its input without brackets (COUNTDOWN :n - 1), but a function used as a value needs round brackets:
    FACT (:n - 1). Without them FACT :n - 1 is (FACT :n) - 1, which never gets smaller;
  - FACT 20 is 2432902008176640000, FACT 25 prints in the form 1.55e+25, so keep FACT inputs small;
  - Koch level 5 has 1024 lines (curve) or 3072 (snowflake), Sierpinski level 4 has 243 lines, a size < 5 tree about 250 lines: all
    far below the 60,000-event limit. A tree that stops too late (size < 1) hits that limit, and now the message mentions it;
  - a global MAKE inside a recursive procedure is shared by every call: use LOCAL for a value that each call needs for itself;
  - RANDOM 5 gives 0 to 4; the target of a shape check is drawn with every RANDOM = 0, so random drawings use other checks;
  - SIERP uses PU FD :size PD to move between the three corners, so only the small triangles are drawn."""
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


def proc(name, label, fail, inputs=None, used=None):
    c = {"type": "proc", "name": name, "label": label, "fail": fail}
    if inputs is not None:
        c["inputs"] = inputs
    if used is not None:
        c["used"] = used
    return c


def reports(name, cases, label, fail):
    return {"type": "reports", "name": name, "cases": cases, "label": label, "fail": fail}


def ends(x, y, label, fail, tol=2, heading=None):
    c = {"type": "ends_at", "tol": tol, "label": label, "fail": fail}
    if x is not None:
        c["x"] = x
    if y is not None:
        c["y"] = y
    if heading is not None:
        c["heading"] = heading
    return c


def cols(colour, label, fail):
    return {"type": "colours", "colour": colour, "label": label, "fail": fail}


def task(step, outline="off"):
    """A code task with a dotted target: the outline starts hidden (Show outline brings it back), or showing on project parts."""
    step["outline"] = outline
    return step


def grownup(text):
    return f'<aside class="lc-grownup"><p class="lc-grownup-title">Grown-up corner</p>{text}</aside>'


PREDICT = "Predict what happens. Choose your answer, then run the code to check."
NO_LOOPS = r"\b(REPEAT|FOR|WHILE|UNTIL|FOREACH|FOREVER)\b"

COUNTDOWN = ["TO COUNTDOWN :n", "  IF :n = 0 [PRINT [Go!] STOP]", "  PRINT :n", "  COUNTDOWN :n - 1", "END"]
DOWN = ["TO DOWN :n", "  IF :n = 0 [PRINT [bottom] STOP]", "  PRINT :n", "  DOWN :n - 1", "  PRINT :n", "END"]
SPIRAL = ["TO SPIRAL :size", "  IF :size > 100 [STOP]", "  FD :size", "  RT 90", "  SPIRAL :size + 6", "END"]
STAIRS = ["TO STAIRS :steps", "  IF :steps = 0 [STOP]", "  FD 20 RT 90 FD 20 LT 90", "  STAIRS :steps - 1", "END"]
FACT = ["TO FACT :n", "  IF :n = 0 [OUTPUT 1]", "  OUTPUT :n * FACT (:n - 1)", "END"]
SUMTO = ["TO SUMTO :n", "  IF :n = 0 [OUTPUT 0]", "  OUTPUT :n + SUMTO (:n - 1)", "END"]
KOCH = ["TO KOCH :len :level", "  IF :level = 0 [FD :len STOP]", "  KOCH :len / 3 :level - 1", "  LT 60", "  KOCH :len / 3 :level - 1", "  RT 120",
        "  KOCH :len / 3 :level - 1", "  LT 60", "  KOCH :len / 3 :level - 1", "END"]
SNOWFLAKE = ["TO SNOWFLAKE :len :level", "  REPEAT 3 [KOCH :len :level RT 120]", "END"]
SIERP = ["TO SIERP :size :level", "  IF :level = 0 [REPEAT 3 [FD :size LT 120] STOP]", "  REPEAT 3 [SIERP :size / 2 :level - 1 PU FD :size PD LT 120]", "END"]
TRIANGLES = ["TO TRIANGLES :level", "  IF :level = 0 [OUTPUT 1]", "  OUTPUT 3 * TRIANGLES (:level - 1)", "END"]
LINES = ["TO LINES :level", "  IF :level = 0 [OUTPUT 1]", "  OUTPUT 4 * LINES (:level - 1)", "END"]
TREE = ["TO TREE :size", "  IF :size < 5 [STOP]", "  FD :size", "  LT 30", "  TREE :size * 0.7", "  RT 60", "  TREE :size * 0.7", "  LT 30", "  BK :size", "END"]
RTREE = ["TO TREE :size", "  IF :size < 6 [STOP]", "  LOCAL \"a", "  MAKE \"a 15 + RANDOM 25", "  IFELSE :size < 12 [SETPC green] [SETPC brown]", "  FD :size", "  LT :a",
         "  TREE :size * 0.7", "  RT :a * 2", "  TREE :size * 0.7", "  LT :a", "  BK :size", "END"]
GROUND = "PU SETXY 0 -100 PD"

# ---------------------------------------------------------------- Lesson 1: Recursion again, base case and call stack
L1 = {
    "id": "recursion-base-case-call-stack",
    "title": "Recursion: Base Case and the Call Stack",
    "summary": "Write procedures that call themselves, make them stop with a base case, and see how Logo keeps track of the waiting calls.",
    "steps": [
        {"type": "learn", "title": "A procedure that calls itself",
         "html": "<p>A procedure can call another procedure. It can also call <strong>itself</strong>. This is called <strong>recursion</strong>.</p><!--term-->"
                 "<p>A recursive procedure has two parts. The <strong>base case</strong> is the easy case. The procedure just stops, because there is nothing left to do.</p><!--term-->"
                 "<p>The <strong>recursive case</strong> does a small piece of work. Then it calls the procedure again with a <strong>smaller</strong> input, so it gets closer to the base case.</p><!--term-->"
                 "<p><code>COUNTDOWN</code> is a small example. Its base case is <code>:n = 0</code>.</p>",
         "image": img("logo2-base-case.svg", "A flow chart for a recursive procedure. A question asks: is it the base case? If yes, stop. If no, do a small piece of work, then call the procedure again with a smaller input, and go back to the question."),
         "code": COUNTDOWN + ["COUNTDOWN 3"],
         "after": "<ul><li>Try it. The Output panel shows <code>3</code>, <code>2</code>, <code>1</code> and <code>Go!</code>.</li>"
                  "<li><code>COUNTDOWN 3</code> prints 3, then calls <code>COUNTDOWN 2</code>. That prints 2 and calls <code>COUNTDOWN 1</code>, and so on.</li>"
                  "<li>When <code>:n</code> reaches 0, the base case prints Go! and <code>STOP</code> ends the procedure.</li></ul>",
         "terms": [{"word": "Recursion", "say": "A procedure that uses itself to do a smaller copy of its own job.", "eg": "COUNTDOWN :n - 1", "mark": "COUNTDOWN"},
                   {"word": "Base case", "say": "The easy case, where the procedure stops and does not call itself.", "eg": "IF :n = 0 [PRINT [Go!] STOP]", "mark": "IF :n = 0"},
                   {"word": "Recursive case", "say": "The part that calls the procedure again with a smaller input.", "eg": "PRINT :n COUNTDOWN :n - 1", "mark": ":n - 1"}],
         "cheat": [{"code": "IF :n = 0 [STOP]", "say": "The base case: stop when there is nothing left to do."}, {"code": "COUNTDOWN :n - 1", "say": "The recursive case: call yourself with a smaller input."}]},
        {"type": "learn", "title": "The call stack",
         "html": "<p>When <code>DOWN 3</code> calls <code>DOWN 2</code>, the first call has not finished. It must <strong>wait</strong>. Logo keeps a list of every waiting call. This list is the <strong>call stack</strong>.</p><!--term-->"
                 "<p>Think of a pile of plates. You put each new plate on top, and you take the top plate off first. The <strong>newest</strong> call finishes first, and the oldest call finishes last.</p>"
                 "<p><code>DOWN</code> prints <code>:n</code> twice: once on the way down, and once more when its call finishes.</p>"
                 + grownup("<p>The call stack is a real part of how computers run programs. Each waiting call uses a little memory. If a program calls itself too many times, the stack runs out of room. This is called a <strong>stack overflow</strong>. Logo stops after 400 waiting calls and shows a friendly message. Python stops at about 1,000 and shows a <code>RecursionError</code>.</p>"),
         "image": img("logo2-call-stack.svg", "The call stack for DOWN 3. Four boxes pile up: DOWN 3 at the bottom, then DOWN 2, DOWN 1 and DOWN 0 on top. Going down, the calls print 3, 2 and 1, and the top call prints bottom. Coming back, the top call finishes first, so the numbers 1, 2 and 3 print as the boxes are taken off the pile."),
         "code": DOWN + ["DOWN 3"],
         "after": "<ul><li>Try it. The Output panel shows <code>3 2 1 bottom 1 2 3</code>.</li>"
                  "<li>The first three numbers print on the way down. Then <code>bottom</code> prints, because <code>DOWN 0</code> is the base case.</li>"
                  "<li>The last three numbers print as the waiting calls finish, newest first: <code>DOWN 1</code>, then <code>DOWN 2</code>, then <code>DOWN 3</code>.</li>"
                  "<li>If there is no base case, the pile of calls just keeps growing until Logo stops the program.</li></ul>",
         "terms": [{"word": "Call stack", "say": "The list of calls that are waiting to finish. The newest call finishes first.", "eg": "DOWN :n - 1", "mark": "DOWN"}],
         "cheat": [{"code": "PRINT :n", "say": "A line after the recursive call runs when the call comes back."}]},
        {"type": "learn", "title": "Getting closer to the base case",
         "html": "<p>Every call must get <strong>closer to the base case</strong>. In <code>COUNTDOWN</code>, <code>:n</code> gets smaller until it reaches 0. In a drawing, the size can also <em>grow</em> until it passes a limit.</p>"
                 "<p><code>SPIRAL</code> draws longer and longer sides. Its base case is a size above 100.</p>",
         "code": SPIRAL + ["SPIRAL 6"],
         "after": "<ul><li>Try it. The turtle draws a square spiral.</li><li>Each call draws one side, turns, and calls <code>SPIRAL</code> with a size 6 bigger.</li><li>When the size is above 100, the base case runs <code>STOP</code>.</li>"
                  "<li>Change <code>+ 6</code> to <code>+ 3</code>. The spiral gets tighter and needs twice as many calls.</li></ul>",
         "remember": ["<strong>Recursion</strong> is a procedure that calls itself.", "The <strong>base case</strong> says when to stop. Without it, the calls never end.", "The <strong>recursive case</strong> calls the procedure again with an input that is closer to the base case.",
                      "The <strong>call stack</strong> holds the waiting calls. The newest call finishes first.", "Logo stops a program after 400 waiting calls."],
         "cheat": [{"code": "IF :size > 100 [STOP]", "say": "Stop when the size has grown past the limit."}]},
        {"type": "quiz", "ask": "What is the base case of a recursive procedure?", "options": ["The case where it stops without calling itself", "The first line of the procedure", "The case where it calls itself again", "The biggest number it can use"], "answer": 0,
         "explain": "The base case is the easy case. The procedure just stops, so the chain of calls can end."},
        {"type": "quiz", "ask": "In DOWN 3, which call finishes first?", "options": ["DOWN 0, because it is on top of the call stack", "DOWN 3, because it started first", "DOWN 1 and DOWN 2 at the same time", "Every call finishes together"], "answer": 0,
         "explain": "The newest call is on top of the pile, and the top call finishes first. DOWN 3 is at the bottom, so it finishes last."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": DOWN + ["DOWN 2"],
         "options": ["2, 1, bottom, 1, 2", "2, 1, bottom", "bottom, 1, 2", "2, 1, 1, 2"], "answer": 0,
         "explain": "Going down it prints 2 and 1, then DOWN 0 prints bottom. Coming back, DOWN 1 prints 1 and DOWN 2 prints 2."},
        {"type": "quiz", "ask": "A recursive procedure with no base case never stops by itself.", "options": ["True", "False"], "answer": 0,
         "explain": "True. Every call makes another call, so the pile of waiting calls keeps growing. Logo stops the program after 400 calls."},
        {"type": "quiz", "ask": "COUNTDOWN starts at 3. Which line makes each call closer to the base case?", "options": ["COUNTDOWN :n - 1", "COUNTDOWN :n + 1", "COUNTDOWN :n", "COUNTDOWN 3"], "answer": 0,
         "explain": "The base case is :n = 0. Taking 1 off each time brings :n closer to 0. The other lines keep :n the same or make it bigger."},
        {"type": "quiz", "ask": "The call stack finishes the oldest call first.", "options": ["True", "False"], "answer": 1,
         "explain": "False. The call stack finishes the newest call first, like taking the top plate off a pile."},
        {"type": "fill", "ask": "Finish the code. COUNTDOWN should stop when :n reaches 0, and take 1 off each time.",
         "code": ["TO COUNTDOWN :n", "  IF :n = [[0]] [PRINT [Go!] [[STOP]]]", "  PRINT :n", "  COUNTDOWN :n [[-]] 1", "END", "COUNTDOWN 3"], "extra": ["+", "1", "OUTPUT"],
         "explain": "The base case tests :n = 0 and uses STOP to end the procedure. The recursive case takes 1 off with a minus sign."},
        {"type": "code", "title": "Spot the bug: the countdown that never stops",
         "html": "<p>This countdown should print 3, 2, 1 and Go!, and then stop. But it never stops by itself.</p>"
                 "<p>Press ▶ Run and read the message in the yellow box. Then fix the bug.</p>",
         "starter": ["TO COUNTDOWN :n", "  IF :n = 0 [PRINT [Go!]]", "  PRINT :n", "  COUNTDOWN :n - 1", "END", "COUNTDOWN 3"],
         "hint": "The base case prints Go! but it does not stop the procedure, so the next lines still run. Add STOP inside the square brackets.",
         "checks": [VALID, out(["3", "2", "1", "Go!"], "Prints 3, 2, 1 and Go!", "The Output panel should show 3, 2, 1 and Go!, and nothing else."), has(r"\bSTOP\b", "Uses STOP in the base case", "Add STOP after the PRINT [Go!] in the base case."),
                    proc("COUNTDOWN", "COUNTDOWN calls itself until the base case", "COUNTDOWN 3 should call COUNTDOWN 2, 1 and 0, four calls in all.", inputs=1, used=4)],
         "solution": ["TO COUNTDOWN :n", "  IF :n = 0 [PRINT [Go!] STOP]", "  PRINT :n", "  COUNTDOWN :n - 1", "END", "COUNTDOWN 3"]},
        task({"type": "code", "title": "Your turn: a recursive staircase",
              "html": "<p>Write the inside of <code>STAIRS :steps</code>. It draws a staircase, one step for each call, with <strong>no loop</strong>. One step is:</p>"
                      "<p><code>FD 20 RT 90 FD 20 LT 90</code></p>"
                      "<ol><li>Base case: when <code>:steps</code> is 0, <code>STOP</code>.</li><li>Draw one step.</li><li>Call <code>STAIRS</code> again with one step fewer.</li></ol>"
                      "<p>The last line draws 5 steps.</p>",
              "starter": ["TO STAIRS :steps", "  ; base case: stop when :steps is 0", "  ; draw one step", "  ; call STAIRS again with one step fewer", "END", "PU SETXY -60 -60 PD", "STAIRS 5"],
              "trace": ["PU SETXY -60 -60 PD", "REPEAT 5 [FD 20 RT 90 FD 20 LT 90]"],
              "hint": "IF :steps = 0 [STOP] on the first line. Then FD 20 RT 90 FD 20 LT 90. Then STAIRS :steps - 1.",
              "checks": [VALID, shape("Draws a staircase of 5 steps", "You need five steps going up and to the right. Each call draws one step, then calls STAIRS with one step fewer."),
                         proc("STAIRS", "STAIRS calls itself 6 times (5 steps and the base case)", "STAIRS 5 should call STAIRS 4, 3, 2, 1 and 0, six calls in all.", inputs=1, used=6),
                         has(r"\bSTOP\b", "Has a base case with STOP", "Start STAIRS with IF :steps = 0 [STOP]."), lacks(NO_LOOPS, "Uses recursion, not a loop", "This one is about recursion. Call STAIRS from inside STAIRS instead of using a loop.")],
              "solution": STAIRS + ["PU SETXY -60 -60 PD", "STAIRS 5"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 2: Recursive functions with OUTPUT
L2 = {
    "id": "recursive-functions",
    "title": "Recursive Functions that Give Answers",
    "summary": "Use OUTPUT with recursion to work out a factorial and a running total, and compare recursion with a loop.",
    "steps": [
        {"type": "learn", "title": "FACT: a function that uses itself",
         "html": "<p>You know that <code>OUTPUT</code> gives an answer back. A recursive procedure can give answers back too.</p>"
                 "<p>The <strong>factorial</strong> of a number multiplies it by every smaller whole number, down to 1. Factorial 5 is 5 &times; 4 &times; 3 &times; 2 &times; 1 = 120.</p><!--term-->"
                 "<p>Look for a smaller copy of the same job: FACT 5 is <code>5 * FACT 4</code>. That is the recursive case. The base case is FACT 0, which is 1.</p>"
                 "<p>There is one new thing to watch. The input <code>(:n - 1)</code> needs <strong>round brackets</strong>. Without them, Logo reads <code>FACT :n - 1</code> as <code>(FACT :n) - 1</code>, and the number never gets smaller.</p>"
                 + grownup("<p>Python writes the same function like this: <code>def fact(n):</code> then <code>if n == 0: return 1</code> then <code>return n * fact(n - 1)</code>. In Cambridge pseudocode it is <code>FUNCTION Fact(n : INTEGER) RETURNS INTEGER</code> with <code>RETURN 1</code> in the base case and <code>RETURN n * Fact(n - 1)</code> in the recursive case.</p>"),
         "image": img("logo2-fact-unfold.svg", "FACT 4 unfolding. Going down: FACT 4 is 4 times FACT 3, which is 3 times FACT 2, which is 2 times FACT 1, which is 1 times FACT 0. FACT 0 is the base case and gives 1. Coming back up: FACT 1 gives 1, FACT 2 gives 2, FACT 3 gives 6 and FACT 4 gives 24."),
         "code": FACT + ["PRINT FACT 5", "PRINT FACT 10"],
         "after": "<ul><li>Try it. The Output panel shows <code>120</code> and <code>3628800</code>.</li><li>The calls go down to <code>FACT 0</code>, which gives 1. Then each call multiplies on the way back up.</li>"
                  "<li>Keep the input small. Factorials grow very fast, and Logo shows big answers in a short form.</li></ul>",
         "terms": [{"word": "Factorial", "say": "A number multiplied by every smaller whole number down to 1. Factorial 5 is 120.", "eg": "OUTPUT :n * FACT (:n - 1)", "mark": "FACT (:n - 1)"}],
         "cheat": [{"code": "OUTPUT :n * FACT (:n - 1)", "say": "The recursive case. Round brackets go round the sum."}, {"code": "IF :n = 0 [OUTPUT 1]", "say": "The base case gives back 1."}]},
        {"type": "learn", "title": "SUMTO: adding up",
         "html": "<p>Here is another one. <code>SUMTO 4</code> adds 4 + 3 + 2 + 1. The smaller copy is <code>4 + SUMTO 3</code>. The base case is <code>SUMTO 0</code>, which is 0.</p>",
         "image": img("logo2-sumto-unfold.svg", "SUMTO 4 unfolding. Going down: SUMTO 4 is 4 plus SUMTO 3, then 3 plus SUMTO 2, then 2 plus SUMTO 1, then 1 plus SUMTO 0. SUMTO 0 is the base case and gives 0. Coming back up the answers are 0, 1, 3, 6 and 10."),
         "code": SUMTO + ["PRINT SUMTO 4", "PRINT SUMTO 100"],
         "after": "<ul><li>Try it. The Output panel shows <code>10</code> and <code>5050</code>.</li><li>Every recursive function has the same two lines: a base case that gives a simple answer, and a recursive case that uses a smaller copy.</li></ul>",
         "cheat": [{"code": "OUTPUT :n + SUMTO (:n - 1)", "say": "Add :n to the sum of everything smaller."}]},
        {"type": "learn", "title": "Loop or recursion?",
         "html": "<p>A loop can do the same job. Repeating steps with a loop is called <strong>iteration</strong>.</p><!--term-->"
                 "<p>This code adds 1 + 2 + 3 + 4 two ways. Both print 10.</p>",
         "image": img("logo2-loop-vs-recursion.svg", "Two ways to add 1 + 2 + 3 + 4. A loop keeps one running total: 0, 1, 3, 6, 10, in one box that changes. Recursion makes a pile of waiting calls, SUMTO 4 down to SUMTO 0, and the answers come back up 0, 1, 3, 6, 10."),
         "code": ["MAKE \"total 0", "FOR [i 1 4 1] [MAKE \"total :total + :i]", "PRINT :total"] + SUMTO + ["PRINT SUMTO 4"],
         "after": "<ul><li>Try it. Both lines print <code>10</code>.</li><li>A loop is usually shorter and faster, and it never runs out of room on the call stack.</li>"
                  "<li>Recursion shines when a job is made of smaller copies of itself. That is exactly what fractals are, in the next lessons.</li>"
                  "<li><code>PRINT SUMTO 390</code> works, but <code>PRINT SUMTO 401</code> uses too many waiting calls.</li></ul>",
         "terms": [{"word": "Iteration", "say": "Repeating steps with a loop, such as REPEAT, FOR or WHILE.", "eg": "FOR [i 1 4 1] [ ... ]", "mark": "FOR"}],
         "remember": ["A recursive function has a <strong>base case</strong> that gives a simple answer with <code>OUTPUT</code>.", "Its <strong>recursive case</strong> uses a smaller copy: <code>OUTPUT :n + SUMTO (:n - 1)</code>.",
                      "Put <strong>round brackets</strong> round a sum that is the input of a function: <code>FACT (:n - 1)</code>.", "<strong>Iteration</strong> repeats with a loop. Recursion repeats by calling itself.", "A very deep recursion can run out of room on the call stack."],
         "cheat": [{"code": "FOR [i 1 4 1] [MAKE \"total :total + :i]", "say": "Iteration: add up with a loop."}]},
        {"type": "quiz", "ask": "What does FACT 4 give back?", "options": ["24", "10", "16", "12"], "answer": 0,
         "explain": "4 * 3 * 2 * 1 = 24."},
        {"type": "quiz", "ask": "What does FACT 0 give back?", "options": ["1", "0", "An error", "It never finishes"], "answer": 0,
         "explain": "FACT 0 is the base case, and the base case gives back 1. That is how the multiplying can start."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": SUMTO + ["PRINT SUMTO 3"],
         "options": ["6", "3", "0", "9"], "answer": 0,
         "explain": "SUMTO 3 is 3 + 2 + 1 + 0, which is 6."},
        {"type": "quiz", "ask": "FACT :n - 1 and FACT (:n - 1) mean the same thing.", "options": ["True", "False"], "answer": 1,
         "explain": "False. Without brackets, Logo works out FACT :n first and then takes 1 off the answer. The input never gets smaller, so the calls never stop."},
        {"type": "quiz", "ask": "Which line is the base case of SUMTO?", "options": ["IF :n = 0 [OUTPUT 0]", "OUTPUT :n + SUMTO (:n - 1)", "TO SUMTO :n", "PRINT SUMTO 4"], "answer": 0,
         "explain": "The base case gives a simple answer without calling SUMTO again. The other lines either call SUMTO or are not part of the rule."},
        {"type": "quiz", "ask": "A FOR loop is an example of iteration.", "options": ["True", "False"], "answer": 0,
         "explain": "True. Iteration means repeating steps with a loop. REPEAT, FOR, WHILE and UNTIL are all iteration."},
        {"type": "fill", "ask": "Finish the code. SUMTO should give 0 when :n is 0, and add :n to the sum of everything smaller.",
         "code": ["TO SUMTO :n", "  IF :n = [[0]] [OUTPUT [[0]]]", "  OUTPUT :n + SUMTO ([[:n - 1]])", "END", "PRINT SUMTO 4"], "extra": [":n + 1", "1"],
         "explain": "The base case is :n = 0, and SUMTO 0 gives 0. The recursive case calls SUMTO with :n - 1, in round brackets."},
        {"type": "code", "title": "Spot the bug: the missing brackets",
         "html": "<p>This <code>FACT</code> should print 120, but Logo stops it with a message about using itself too many times.</p>"
                 "<p>Press ▶ Run and read the yellow box. Then fix the bug.</p>",
         "starter": ["TO FACT :n", "  IF :n = 0 [OUTPUT 1]", "  OUTPUT :n * FACT :n - 1", "END", "PRINT FACT 5"],
         "hint": "Put round brackets round the sum that goes into FACT: FACT (:n - 1).",
         "checks": [VALID, out(["120"], "Prints 120", "PRINT FACT 5 should print 120."), reports("FACT", [[[0], 1], [[1], 1], [[5], 120], [[7], 5040]], "FACT gives back the right answers", "FACT 5 should give 120. Check the line after OUTPUT."),
                    has(r"FACT\s*\(\s*:n\s*-\s*1\s*\)", "Has round brackets round :n - 1", "Write FACT (:n - 1) with round brackets.")],
         "solution": FACT + ["PRINT FACT 5"]},
        task({"type": "code", "title": "Your turn: write SUMTO",
              "html": "<p>Write <code>SUMTO :n</code> as a recursive function that gives back 1 + 2 + ... + :n. Use <code>OUTPUT</code>, and <strong>no loop</strong>.</p>"
                      "<ol><li>Base case: when <code>:n</code> is 0, <code>OUTPUT 0</code>.</li><li>Recursive case: <code>OUTPUT</code> <code>:n</code> plus <code>SUMTO</code> of one less. Remember the round brackets.</li></ol>"
                      "<p>The last two lines print <code>SUMTO 4</code> and <code>SUMTO 100</code>.</p>",
              "starter": ["TO SUMTO :n", "  ; base case: SUMTO 0 gives 0", "  ; recursive case: :n plus SUMTO of one less", "END", "PRINT SUMTO 4", "PRINT SUMTO 100"],
              "hint": "IF :n = 0 [OUTPUT 0] and then OUTPUT :n + SUMTO (:n - 1).",
              "checks": [VALID, out(["10", "5050"], "Prints 10 and 5050", "SUMTO 4 is 10 and SUMTO 100 is 5050."), reports("SUMTO", [[[0], 0], [[1], 1], [[4], 10], [[10], 55], [[100], 5050]], "SUMTO gives back the right answers", "SUMTO 4 should give back 10. Check the sum after OUTPUT."),
                         proc("SUMTO", "SUMTO calls itself again and again", "SUMTO 100 should call SUMTO 99, SUMTO 98 and so on. Call SUMTO from inside SUMTO.", inputs=1, used=100), has(r"\bOUTPUT\b", "Uses OUTPUT twice", "Use OUTPUT in the base case and in the recursive case.", 2), lacks(NO_LOOPS, "Uses recursion, not a loop", "This one is about recursion. Call SUMTO from inside SUMTO instead of using a loop.")],
              "solution": SUMTO + ["PRINT SUMTO 4", "PRINT SUMTO 100"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 3: Koch curve and snowflake
KOCH_POS = ["PU SETXY -100 0 PD SETH 90"]
SNOW_POS = ["PU SETXY -60 35 PD SETH 90"]
L3 = {
    "id": "koch-curve-and-snowflake",
    "title": "The Koch Curve and Snowflake",
    "summary": "Draw a fractal by replacing every line with four smaller lines, then join three curves to make a snowflake.",
    "steps": [
        {"type": "learn", "title": "What is a fractal?",
         "html": "<p>A <strong>fractal</strong> is a shape that is made of smaller copies of itself. Look closer, and you find the same pattern again.</p><!--term-->"
                 "<p>The <strong>Koch curve</strong> starts as a straight line. Then you follow one rule again and again: <strong>replace every straight line with four shorter lines that make a bump</strong>.</p>"
                 "<p>Each new line is one third as long as the line it replaces. The pictures below show the first four <strong>levels</strong>.</p><!--term-->",
         "image": img("logo2-koch-levels.svg", "The Koch curve at levels 0, 1, 2 and 3. Level 0 is one straight line. Level 1 has 4 lines. Level 2 has 16 lines and level 3 has 64 lines. Each level has four times as many lines as the one before."),
         "terms": [{"word": "Fractal", "say": "A shape made of smaller copies of itself.", "eg": "KOCH :len / 3 :level - 1", "mark": "KOCH"},
                   {"word": "Level", "say": "How many times a fractal is split into smaller copies. Level 0 is the plainest shape.", "eg": "KOCH 200 3", "mark": "3"}],
         "cheat": [{"code": "KOCH :len / 3 :level - 1", "say": "A smaller Koch curve: one third as long, one level lower."}]},
        {"type": "learn", "title": "The KOCH procedure",
         "html": "<p>The base case is <strong>level 0</strong>: draw a plain straight line with <code>FD :len</code>.</p>"
                 "<p>The recursive case draws four smaller Koch curves. Each is <code>:len / 3</code> long and one level lower. The turtle turns between them to make the bump: left 60, right 120, then left 60.</p>"
                 "<p>The turns add up to 0 (60 - 120 + 60), so the turtle ends the curve facing the same way it started.</p>",
         "image": img("logo2-koch-rule.svg", "The Koch rule. A straight line of length len is replaced by four lines, each one third as long. The turtle goes straight, turns left 60, goes, turns right 120, goes, turns left 60, goes. The middle two lines make a pointed bump."),
         "code": KOCH + KOCH_POS + ["KOCH 200 2"],
         "after": "<ul><li>Try it. A Koch curve at level 2 is drawn.</li><li>Change the 2 in the last line to <code>0</code>, <code>1</code> and <code>3</code> and run it again. Level 0 is a plain line.</li>"
                  "<li>Every level uses the same procedure. Only <code>:level</code> changes.</li></ul>",
         "cheat": [{"code": "IF :level = 0 [FD :len STOP]", "say": "The base case: a plain line."}, {"code": "LT 60 ... RT 120 ... LT 60", "say": "The turns between the four smaller curves."}]},
        {"type": "learn", "title": "Watch it grow",
         "html": "<p><code>FOR</code> can draw all four levels one under the other. Each level has <strong>four times</strong> as many lines as the one before: 1, 4, 16 and 64.</p>",
         "code": KOCH + ["FOR [l 0 3 1] [PU SETXY -90 90 - :l * 60 PD SETH 90 KOCH 180 :l]"],
         "after": "<ul><li>Try it. Four curves appear, from level 0 at the top to level 3 at the bottom.</li><li>The number of lines is 4 for each level. It is a power of 4: 4 &times; 4 &times; 4 = 64.</li>"
                  "<li>The longest line is 180. At level 3, each tiny line is 180 / 27, which is about 6.7 long.</li></ul>",
         "cheat": [{"code": "FOR [l 0 3 1] [ ... KOCH 180 :l]", "say": "Draw every level from 0 to 3."}]},
        {"type": "learn", "title": "The snowflake",
         "html": "<p>Put three Koch curves together round a triangle and you get a <strong>Koch snowflake</strong>. The turtle draws one curve, turns right 120, and does it again. Three times.</p>"
                 "<p>The bumps point <em>outwards</em>, because the turtle goes clockwise and the bump turns left first.</p>",
         "image": img("logo2-koch-snowflake.svg", "Three Koch curves joined in a triangle make a snowflake. A plain triangle is drawn first with an arrow turning right 120 at each corner, then the snowflake at level 3 with a bump on every side."),
         "code": KOCH + SNOWFLAKE + SNOW_POS + ["SNOWFLAKE 120 3"],
         "after": "<ul><li>Try it. A snowflake with 192 tiny lines appears.</li><li>Change <code>3</code> to <code>1</code> and then <code>2</code> to see the snowflake build up.</li></ul>",
         "remember": ["A <strong>fractal</strong> is made of smaller copies of itself.", "The <strong>base case</strong> of KOCH is level 0: draw one straight line.", "The <strong>recursive case</strong> draws four Koch curves, one third as long and one level lower.",
                      "Each level has <strong>four times</strong> as many lines as the one before.", "Three curves with <code>RT 120</code> between them make a snowflake."],
         "cheat": [{"code": "REPEAT 3 [KOCH :len :level RT 120]", "say": "Three curves make a snowflake."}]},
        {"type": "quiz", "ask": "What is the base case of KOCH?", "options": ["Level 0: draw one straight line", "The length is 0", "Level 3: draw the snowflake", "The turtle is back at home"], "answer": 0,
         "explain": "When :level is 0, KOCH just draws a plain line with FD :len and stops. That ends the chain of calls."},
        {"type": "quiz", "ask": "How many straight lines does a Koch curve have at level 1?", "options": ["4", "3", "2", "1"], "answer": 0,
         "explain": "Level 1 replaces the one straight line with four shorter lines."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": LINES + ["PRINT LINES 3"],
         "options": ["64", "12", "16", "81"], "answer": 0,
         "explain": "Each level has 4 times as many lines as the one before: 1, 4, 16, 64. LINES 3 is 4 * 4 * 4 * 1 = 64."},
        {"type": "quiz", "ask": "Each of the four new lines in the Koch rule is one third as long as the line it replaces.", "options": ["True", "False"], "answer": 0,
         "explain": "True. That is why the procedure calls KOCH :len / 3."},
        {"type": "quiz", "ask": "Which turns does KOCH make between its four curves?", "options": ["Left 60, right 120, left 60", "Right 60, left 120, right 60", "Left 90, right 90, left 90", "Left 120 three times"], "answer": 0,
         "explain": "Left 60, right 120 and left 60 make the bump. Together they add up to 0, so the turtle faces its starting way again."},
        {"type": "quiz", "ask": "Level 3 of the Koch curve has fewer lines than level 2.", "options": ["True", "False"], "answer": 1,
         "explain": "False. Level 3 has 64 lines and level 2 has 16. Every level has four times as many as the last."},
        {"type": "fill", "ask": "Finish the turns in KOCH. The turtle turns left, then right a bigger turn, then left again.",
         "code": KOCH[:3] + ["  LT [[60]]", "  KOCH :len / 3 :level - 1", "  RT [[120]]"] + KOCH[6:] + KOCH_POS + ["KOCH 200 2"], "extra": ["90", "30"],
         "explain": "The turns are left 60, right 120 and left 60. They make the bump and add up to 0."},
        {"type": "code", "title": "Spot the bug: the crooked curve",
         "html": "<p>This curve should be a neat Koch curve at level 2, but it looks wrong.</p>"
                 "<p>Press ▶ Run and look at the bump. Then fix the bug.</p>",
         "starter": KOCH[:5] + ["  RT 60"] + KOCH[6:] + KOCH_POS + ["KOCH 200 2"],
         "hint": "The turn between the second and third curve should be RT 120, not RT 60.",
         "checks": [VALID, shape("Draws a Koch curve at level 2", "The bump is not right yet. The turns should be left 60, right 120 and left 60.", code=KOCH + KOCH_POS + ["KOCH 200 2"]), has(r"\bRT\s+120\b", "Turns right 120 in the middle", "Change RT 60 to RT 120.")],
         "solution": KOCH + KOCH_POS + ["KOCH 200 2"]},
        task({"type": "code", "title": "Your turn: the snowflake procedure",
              "html": "<p><code>KOCH</code> is made for you. Write the inside of <code>SNOWFLAKE :len :level</code>:</p>"
                      "<ol><li>Draw a Koch curve of length <code>:len</code> and level <code>:level</code>.</li><li>Turn right 120.</li><li>Do both three times in all.</li></ol>"
                      "<p>The last line draws a snowflake at level 3.</p>",
              "starter": KOCH + ["TO SNOWFLAKE :len :level", "  ; three curves, turning right 120 after each one", "END"] + SNOW_POS + ["SNOWFLAKE 120 3"],
              "trace": KOCH + SNOW_POS + ["REPEAT 3 [KOCH 120 3 RT 120]"],
              "hint": "REPEAT 3 [KOCH :len :level RT 120]",
              "checks": [VALID, shape("Draws a snowflake", "You need three Koch curves with a right turn of 120 after each one.", code=KOCH + SNOW_POS + ["REPEAT 3 [KOCH 120 3 RT 120]"]),
                         proc("SNOWFLAKE", "SNOWFLAKE has two inputs and is used", "Write TO SNOWFLAKE :len :level ... END and call it with SNOWFLAKE 120 3.", inputs=2, used=1),
                         proc("KOCH", "SNOWFLAKE uses KOCH", "Call KOCH :len :level inside SNOWFLAKE.", inputs=2, used=3)],
              "solution": KOCH + SNOWFLAKE + SNOW_POS + ["SNOWFLAKE 120 3"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 4: Sierpinski triangle
SIERP_POS = ["PU SETXY -80 -70 PD SETH 90"]
L4 = {
    "id": "sierpinski-triangle",
    "title": "The Sierpinski Triangle",
    "summary": "Draw a triangle made of three smaller triangles, again and again, and count how fast the triangles grow.",
    "steps": [
        {"type": "learn", "title": "Three copies in the corners",
         "html": "<p>The <strong>Sierpinski triangle</strong> follows a new rule. Start with a triangle. Replace it with <strong>three triangles, each half the size</strong>, one in each corner. Then do the same to every small triangle.</p>"
                 "<p>Look at any small part of the picture. It looks like the whole picture. A shape like this is <strong>self-similar</strong>.</p><!--term-->",
         "image": img("logo2-sierp-levels.svg", "The Sierpinski triangle at levels 0, 1, 2 and 3. Level 0 is one triangle. Level 1 has 3 triangles, level 2 has 9 and level 3 has 27. Each level replaces every triangle with three triangles half the size, one in each corner."),
         "terms": [{"word": "Self-similar", "say": "A shape where each small part looks like the whole shape.", "eg": "SIERP :size / 2 :level - 1", "mark": "SIERP"}],
         "cheat": [{"code": "SIERP :size / 2 :level - 1", "say": "A smaller Sierpinski triangle: half the size, one level lower."}]},
        {"type": "learn", "title": "The SIERP procedure",
         "html": "<p>The base case is level 0: draw one plain triangle with <code>REPEAT 3 [FD :size LT 120]</code>.</p>"
                 "<p>The recursive case makes three half-size Sierpinski triangles. After each one, <code>PU FD :size PD</code> moves the turtle along to the next corner <strong>without drawing</strong>, and <code>LT 120</code> turns it.</p>",
         "code": SIERP + SIERP_POS + ["SIERP 160 3"],
         "after": "<ul><li>Try it. A Sierpinski triangle at level 3 appears, made of 27 tiny triangles.</li><li>Change the <code>3</code> to <code>0</code>, <code>1</code> and <code>2</code>. Each level adds more holes.</li>"
                  "<li>Every smaller triangle starts at a corner of the bigger one and has the same direction.</li></ul>",
         "cheat": [{"code": "REPEAT 3 [SIERP :size / 2 :level - 1 PU FD :size PD LT 120]", "say": "Three half-size copies, one in each corner."}]},
        {"type": "learn", "title": "Counting triangles",
         "html": "<p>Each level has <strong>three times</strong> as many triangles as the one before. A function can count them. It is the same pattern as <code>FACT</code> and <code>SUMTO</code>.</p>",
         "code": TRIANGLES + ["FOR [l 0 5 1] [PRINT TRIANGLES :l]"],
         "after": "<ul><li>Try it. The Output panel shows <code>1 3 9 27 81 243</code>.</li><li>Level 5 has 243 tiny triangles. Level 10 would have 59,049! Fractals grow very fast.</li></ul>",
         "remember": ["The Sierpinski triangle is made of <strong>three half-size copies</strong> of itself, one in each corner.", "The <strong>base case</strong> of SIERP is level 0: draw one triangle.", "The <strong>recursive case</strong> calls SIERP three times with <code>:size / 2</code> and <code>:level - 1</code>.",
                      "<code>PU FD :size PD</code> moves to the next corner without drawing.", "Each level has <strong>three times</strong> as many triangles as the one before."],
         "cheat": [{"code": "OUTPUT 3 * TRIANGLES (:level - 1)", "say": "Three times as many as the level below."}]},
        {"type": "quiz", "ask": "How many smaller triangles does SIERP draw in its recursive case?", "options": ["3, each half the size", "2, each half the size", "3, each the same size", "4, each a quarter of the size"], "answer": 0,
         "explain": "SIERP draws three triangles, one in each corner, and each is half the size of the big one."},
        {"type": "quiz", "ask": "How many tiny triangles does level 3 have?", "options": ["27", "9", "12", "81"], "answer": 0,
         "explain": "The count goes 1, 3, 9, 27. Each level has three times as many as the one before."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": TRIANGLES + ["PRINT TRIANGLES 4"],
         "options": ["81", "12", "64", "27"], "answer": 0,
         "explain": "TRIANGLES 4 is 3 * 3 * 3 * 3 = 81."},
        {"type": "quiz", "ask": "Every smaller triangle in SIERP is half the size of the triangle it is inside.", "options": ["True", "False"], "answer": 0,
         "explain": "True. That is why the procedure calls SIERP :size / 2."},
        {"type": "quiz", "ask": "What does PU FD :size PD do inside SIERP?", "options": ["Moves to the next corner without drawing", "Draws the side of the big triangle", "Stops the procedure", "Makes the pen thicker"], "answer": 0,
         "explain": "PU lifts the pen, FD moves the turtle to the next corner, and PD puts the pen down again."},
        {"type": "quiz", "ask": "If SIERP forgets to take 1 off :level, the base case is still reached.", "options": ["True", "False"], "answer": 1,
         "explain": "False. :level never gets closer to 0, so the calls never stop and Logo ends the program with a message."},
        {"type": "fill", "ask": "Finish the recursive case. Each smaller triangle is half the size and one level lower.",
         "code": SIERP[:2] + ["  REPEAT 3 [SIERP :size / [[2]] :level - [[1]] PU FD :size PD LT 120]", "END"] + SIERP_POS + ["SIERP 160 2"], "extra": ["3", "0"],
         "explain": "Divide the size by 2 for half the size, and take 1 off the level to get closer to the base case."},
        {"type": "code", "title": "Spot the bug: the triangle that never ends",
         "html": "<p>This Sierpinski triangle should be drawn at level 2, but Logo stops the program with a message.</p>"
                 "<p>Press ▶ Run and read the yellow box. Then fix the bug.</p>",
         "starter": SIERP[:2] + ["  REPEAT 3 [SIERP :size / 2 :level PU FD :size PD LT 120]", "END"] + SIERP_POS + ["SIERP 160 2"],
         "hint": "Each call must get closer to the base case. Take 1 off :level in the recursive case.",
         "checks": [VALID, shape("Draws a Sierpinski triangle at level 2", "You need 9 small triangles in three groups of three.", code=SIERP + SIERP_POS + ["SIERP 160 2"]), has(r":level\s*-\s*1", "Takes 1 off the level", "Write :level - 1 so every call gets closer to level 0.")],
         "solution": SIERP + SIERP_POS + ["SIERP 160 2"]},
        task({"type": "code", "title": "Your turn: write the recursive case",
              "html": "<p>The base case of <code>SIERP</code> is made for you. Write the recursive case on the line that is missing:</p>"
                      "<ol><li>Repeat 3 times.</li><li>Draw a smaller <code>SIERP</code> with half the size and one level lower.</li><li>Move to the next corner without drawing, and turn left 120.</li></ol>"
                      "<p>The last line draws level 4. That is 81 tiny triangles.</p>",
              "starter": ["TO SIERP :size :level", "  IF :level = 0 [REPEAT 3 [FD :size LT 120] STOP]", "  ; the recursive case: three half-size copies", "END"] + SIERP_POS + ["SIERP 160 4"],
              "trace": SIERP + SIERP_POS + ["SIERP 160 4"],
              "hint": "REPEAT 3 [SIERP :size / 2 :level - 1 PU FD :size PD LT 120]",
              "checks": [VALID, shape("Draws a Sierpinski triangle at level 4", "You need 81 tiny triangles. Each copy is half the size and one level lower.", code=SIERP + SIERP_POS + ["SIERP 160 4"]),
                         proc("SIERP", "SIERP calls itself", "SIERP must call SIERP inside itself.", inputs=2, used=100)],
              "solution": SIERP + SIERP_POS + ["SIERP 160 4"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 5: Random trees
L5 = {
    "id": "random-trees",
    "title": "Random Trees",
    "summary": "Draw a fractal tree where each branch splits in two, then use RANDOM and LOCAL so that every tree is different.",
    "steps": [
        {"type": "learn", "title": "A fractal tree",
         "html": "<p>A tree is a fractal too. The trunk splits into two <strong>branches</strong>. Each branch is a smaller tree, and it splits into two smaller branches again.</p><!--term-->"
                 "<p>Here is the rule. Draw the trunk. Turn left and draw a smaller tree. Turn right and draw another smaller tree. Then walk back down the trunk.</p>"
                 "<p>Each branch is <code>0.7</code> times as long as the one before. The base case is a branch shorter than 5: it is too small, so <code>STOP</code>.</p>",
         "image": img("logo2-tree-branching.svg", "A fractal tree. The trunk is 50 long and splits into two branches that are 35 long. Each of those splits into two branches 24.5 long, and so on. Each branch is 0.7 times the length of the one before. The branches stop when they are shorter than 5."),
         "code": TREE + [GROUND, "TREE 50"],
         "after": "<ul><li>Try it. A tree with 127 branches grows from the middle of the ground.</li><li>Change <code>0.7</code> to <code>0.8</code> for a bushier tree, or <code>0.6</code> for a thinner one.</li><li>Change <code>LT 30</code> and <code>RT 60</code> to make the branches spread wider.</li></ul>",
         "terms": [{"word": "Branch", "say": "A line in the tree that splits into two smaller branches.", "eg": "TREE :size * 0.7", "mark": "0.7"}],
         "cheat": [{"code": "IF :size < 5 [STOP]", "say": "The base case: a branch that is too small."}, {"code": "TREE :size * 0.7", "say": "A smaller tree: 0.7 times as long."}]},
        {"type": "learn", "title": "Walking back",
         "html": "<p>Look at the last line of <code>TREE</code>: <code>BK :size</code>. Why is it there?</p>"
                 "<p>The call stack finishes the newest call first. Each call must leave the turtle <strong>exactly where it started</strong> and facing the same way. Then the call that is waiting can carry on from the right place.</p>"
                 "<p>The turns add up to zero (30 left, 60 right, 30 left), and <code>BK :size</code> walks back down the branch.</p>",
         "image": img("logo2-tree-return.svg", "The path of the turtle for one branch of the tree. It goes forward along the branch, turns left and draws the left tree, turns right and draws the right tree, turns left to face the same way as at the start, then goes back the same length to where it began."),
         "code": TREE + [GROUND, "TREE 50", "SHOW POS", "PRINT HEADING"],
         "after": "<ul><li>Try it. After the whole tree is drawn, the turtle is back at <code>[0 -100]</code>, facing heading <code>0</code>.</li><li>Delete <code>BK :size</code> and run it again. The tree falls apart, because each call ends in the wrong place.</li></ul>",
         "cheat": [{"code": "BK :size", "say": "Walk back, so the call ends where it began."}]},
        {"type": "learn", "title": "Make every tree different",
         "html": "<p><code>RANDOM 25</code> gives a whole number from 0 to 24. Use it to pick a different branch angle for every call.</p><!--term-->"
                 "<p>There is one trap. Each call needs <strong>its own</strong> angle <code>:a</code>. If <code>:a</code> were shared, a call deeper in the tree would change it for the calls that are still waiting. <code>LOCAL \"a</code> gives each call its own copy.</p>"
                 "<p>The trunk and big branches are brown. Small branches (shorter than 12) are green leaves.</p>",
         "code": RTREE + [GROUND, "TREE 50"],
         "after": "<ul><li>Try it. Then press Try it again. Every tree is different, because the angles are random.</li><li>The turtle still returns to where it started, because the two <code>LT :a</code> turns and <code>RT :a * 2</code> add up to zero.</li></ul>",
         "terms": [{"word": "RANDOM", "say": "RANDOM n gives a whole number from 0 up to n - 1. It can be different every time.", "eg": "MAKE \"a 15 + RANDOM 25", "mark": "RANDOM 25"}],
         "remember": ["A <strong>fractal tree</strong> draws a branch, then two smaller trees, then walks back.", "The <strong>base case</strong> is a branch that is too small: <code>IF :size < 6 [STOP]</code>.", "Each call must end <strong>where it started</strong>, so the call stack works.",
                      "<code>RANDOM 25</code> gives a number from 0 to 24.", "Use <code>LOCAL</code> for a value that each call needs for itself."],
         "cheat": [{"code": "LOCAL \"a", "say": "Each call gets its own :a."}, {"code": "MAKE \"a 15 + RANDOM 25", "say": "A random angle from 15 to 39."}]},
        {"type": "quiz", "ask": "What is the base case of TREE?", "options": ["The branch is too small, so STOP", "The branch is 50 long", "The tree is green", "The turtle is back at home"], "answer": 0,
         "explain": "When :size is below the limit, the branch is too small to draw. TREE stops, and the chain of calls ends."},
        {"type": "quiz", "ask": "Why does TREE end with BK :size?", "options": ["So the turtle goes back to where the branch started", "To make the branch longer", "To draw the leaves", "To stop the tree early"], "answer": 0,
         "explain": "Every call must end where it began. Then the waiting call carries on from the right place."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["TO SIZES :size", "  IF :size < 10 [STOP]", "  PRINT :size", "  SIZES :size / 2", "END", "SIZES 80"],
         "options": ["80, 40, 20, 10", "80, 40, 20", "80, 40, 20, 10, 5", "40, 20, 10"], "answer": 0,
         "explain": "The size halves each time: 80, 40, 20, 10. At 10 it is not below 10, so it prints. Then 5 is below 10, so SIZES stops."},
        {"type": "quiz", "ask": "Two runs of the same random tree program can draw different trees.", "options": ["True", "False"], "answer": 0,
         "explain": "True. RANDOM gives a different number each time, so the angles are different."},
        {"type": "quiz", "ask": "Why does the angle :a in TREE need LOCAL?", "options": ["Each call needs its own :a, or deeper calls change it for waiting calls", "LOCAL makes the tree green", "LOCAL makes RANDOM work", "Without LOCAL, the tree stops early"], "answer": 0,
         "explain": "A shared :a is overwritten by every call. The waiting calls would turn by the wrong angle and the tree would not return to its start."},
        {"type": "quiz", "ask": "RANDOM 25 can give the number 25.", "options": ["True", "False"], "answer": 1,
         "explain": "False. RANDOM 25 gives a number from 0 up to 24."},
        {"type": "fill", "ask": "Finish the tree. It should stop when the branch is shorter than 5, and every smaller tree is 0.7 times as long.",
         "code": ["TO TREE :size", "  IF :size [[<]] 5 [ [[STOP]] ]", "  FD :size", "  LT 30", "  TREE :size [[*]] 0.7", "  RT 60", "  TREE :size * 0.7", "  LT 30", "  BK :size", "END", GROUND, "TREE 50"], "extra": [">", "/"],
         "explain": "The base case is :size < 5 and uses STOP. Times 0.7 makes each smaller tree 70 per cent as long."},
        {"type": "code", "title": "Spot the bug: the tree that falls apart",
         "html": "<p>This random tree should end back where it started, at <code>[0 -100]</code>. But the angle is not <code>LOCAL</code>, so the waiting calls turn by the wrong angle.</p>"
                 "<p>Press ▶ Run a few times and look at the tree. Then fix the bug.</p>",
         "starter": ["TO TREE :size", "  IF :size < 8 [STOP]", "  MAKE \"a 15 + RANDOM 25", "  FD :size", "  LT :a", "  TREE :size * 0.7", "  RT :a * 2", "  TREE :size * 0.7", "  LT :a", "  BK :size", "END", GROUND, "TREE 50"],
         "hint": "Add LOCAL \"a on the line before MAKE \"a, so every call has its own angle.",
         "checks": [VALID, has(r"LOCAL\s+\"a\b", "Uses LOCAL for :a", "Add LOCAL \"a before MAKE \"a."), ends(0, -100, "Ends back at the start of the trunk", "The turtle should end at [0 -100], facing 0.", heading=0),
                    proc("TREE", "TREE calls itself many times", "TREE 50 should call TREE many times.", inputs=1, used=20)],
         "solution": ["TO TREE :size", "  IF :size < 8 [STOP]", "  LOCAL \"a", "  MAKE \"a 15 + RANDOM 25", "  FD :size", "  LT :a", "  TREE :size * 0.7", "  RT :a * 2", "  TREE :size * 0.7", "  LT :a", "  BK :size", "END", GROUND, "TREE 50"]},
        task({"type": "code", "title": "Your turn: an autumn tree",
              "html": "<p>The tree is made for you, but it has one colour. Make it look like a real tree:</p>"
                      "<ol><li>Branches shorter than 12 are <strong>green</strong> leaves.</li><li>The bigger branches are <strong>brown</strong>.</li></ol>"
                      "<p>Add one <code>IFELSE</code> line before <code>FD :size</code>. Use <code>SETPC</code> for the colours.</p>",
              "starter": ["TO TREE :size", "  IF :size < 6 [STOP]", "  LOCAL \"a", "  MAKE \"a 15 + RANDOM 25", "  ; brown or green: add one IFELSE line here", "  FD :size", "  LT :a", "  TREE :size * 0.7", "  RT :a * 2", "  TREE :size * 0.7", "  LT :a", "  BK :size", "END", GROUND, "TREE 50"],
              "hint": "IFELSE :size < 12 [SETPC green] [SETPC brown]",
              "checks": [VALID, cols("brown", "Uses brown for the trunk", "The trunk and big branches should be brown."), cols("green", "Uses green for the leaves", "Branches shorter than 12 should be green."),
                         has(r"\bIFELSE\b", "Uses IFELSE", "Use IFELSE :size < 12 [SETPC green] [SETPC brown]."), ends(0, -100, "Ends back at the start of the trunk", "The turtle should end at [0 -100], facing 0.", heading=0)],
              "solution": RTREE + [GROUND, "TREE 50"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 6: quiz and project
FOREST_PROC = ["TO FOREST :count", "  FOR [i 1 :count 1] [", "    MAKE \"x -120 + RANDOM 240", "    PU SETXY :x -100 PD SETH 0", "    TREE 30 + RANDOM 16", "  ]", "END"]
FOREST_ONE = ["TO FOREST :count", "  FOR [i 1 :count 1] [MAKE \"x -120 + RANDOM 240 PU SETXY :x -100 PD SETH 0 TREE 30 + RANDOM 16]", "END"]
GROUND_LINE = ["SETPC green", "PU SETXY -190 -100 PD SETXY 190 -100"]
L6 = {
    "id": "section-7-quiz-and-project",
    "title": "Section 7 Quiz and Project: Fractal Forest",
    "summary": "Check what you know about recursion, factorials, the Koch curve, the Sierpinski triangle and random trees. Then plant a whole forest of random trees.",
    "steps": [
        {"type": "quiz", "ask": "Which two parts does every recursive procedure need?", "options": ["A base case, and a recursive case that gets closer to it", "A loop, and a variable", "An OUTPUT line, and a PRINT line", "A random number, and a colour"], "answer": 0,
         "explain": "The base case ends the chain of calls. The recursive case calls the procedure again with an input that is closer to the base case."},
        {"type": "quiz", "ask": "What does the call stack keep track of?", "options": ["The calls that are waiting to finish", "The colours the turtle has used", "The lines the turtle has drawn", "The numbers the user typed"], "answer": 0,
         "explain": "Every call that has started but not finished waits on the call stack. The newest call finishes first."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["TO DOUBLE :n", "  IF :n = 0 [OUTPUT 0]", "  OUTPUT 2 + DOUBLE (:n - 1)", "END", "PRINT DOUBLE 4"],
         "options": ["8", "6", "4", "16"], "answer": 0,
         "explain": "DOUBLE 4 is 2 + 2 + 2 + 2 + 0 = 8. It adds 2 once for each step down to the base case."},
        {"type": "quiz", "ask": "How many straight lines does a Koch curve have at level 2?", "options": ["16", "8", "12", "64"], "answer": 0,
         "explain": "Level 0 has 1 line, level 1 has 4 and level 2 has 4 * 4 = 16."},
        {"type": "quiz", "ask": "The Sierpinski triangle at level 3 has 27 tiny triangles.", "options": ["True", "False"], "answer": 0,
         "explain": "True. The count goes 1, 3, 9, 27. Each level has three times as many as the one before."},
        {"type": "quiz", "ask": "Why does a fractal tree stop growing new branches?", "options": ["Branches shorter than the limit reach the base case", "Logo runs out of green", "The call stack is empty", "RANDOM gives 0"], "answer": 0,
         "explain": "Each branch is 0.7 times as long as the one before, so it soon drops below the limit. Then the base case runs STOP."},
        {"type": "quiz", "ask": "FACT :n - 1 still gets smaller, so it is a fine way to write the recursive case.", "options": ["True", "False"], "answer": 1,
         "explain": "False. Logo works out FACT :n first, and then takes 1 off the answer. The input never gets smaller. Write FACT (:n - 1)."},
        {"type": "fill", "ask": "Finish the code. HALVE prints a number, halves it, and stops when the number is below 1.",
         "code": ["TO HALVE :n", "  IF :n [[<]] 1 [ [[STOP]] ]", "  PRINT :n", "  HALVE :n [[/]] 2", "END", "HALVE 8"], "extra": [">", "*"],
         "explain": "The base case tests :n < 1. Dividing by 2 halves the number, so it gets closer to the base case: 8, 4, 2, 1."},
        {"type": "fill", "ask": "Finish the code. It puts 4 posts at random places along the ground. The place is a random x from -120 to 119.",
         "code": ["TO PLANT", "  MAKE \"x -120 + [[RANDOM]] 240", "  PU SETXY [[:x]] -100 PD SETH 0", "  FD 30", "END", "REPEAT 4 [PLANT]"], "extra": ["REPCOUNT", ":y"],
         "explain": "RANDOM 240 gives 0 to 239, so -120 + RANDOM 240 gives -120 to 119. SETXY then uses :x and the ground height -100."},
        {"type": "learn", "title": "Plan the forest",
         "html": "<p>Now for a project: a <strong>forest</strong> of random trees. This is a big program, so <strong>break it into four small jobs</strong> and do them one at a time:</p>"
                 "<ol><li><code>TREE :size</code>: a recursive procedure with random angles, and a base case.</li><li>Colours: brown trunk, green leaves.</li><li>Place: pick a random x along the ground and move there.</li><li><code>FOREST :count</code>: a <code>FOR</code> loop that plants many trees.</li></ol>"
                 "<p>You will do jobs 1 and 2 in part 1, and jobs 3 and 4 in part 2.</p>",
         "image": img("logo2-forest-plan.svg", "A plan for the forest in four boxes with arrows. 1 TREE: a recursive procedure with random angles. 2 Colours: brown trunk and green leaves. 3 Place: pick a random x and move there. 4 FOREST: a FOR loop that plants many trees. Four small jobs, one at a time."),
         "cheat": [{"code": "TO FOREST :count", "say": "A procedure that plants :count trees."}]},
        task({"type": "code", "project": True, "title": "Project part 1: one random tree",
              "html": "<p>Write <code>TREE :size</code>. It must:</p>"
                      "<ol><li>Stop when <code>:size</code> is below 6 (the base case).</li><li>Give each call its own random angle: <code>LOCAL \"a</code> and <code>MAKE \"a 15 + RANDOM 25</code>.</li>"
                      "<li>Use brown for branches 12 or longer and green for shorter ones, with <code>IFELSE</code> and <code>SETPC</code>.</li><li>Draw the trunk, a smaller tree to the left, a smaller tree to the right (0.7 times as long), and walk back.</li></ol>"
                      "<p>The ground and the last line are made for you.</p>",
              "starter": ["TO TREE :size", "  ; base case: stop when :size is below 6", "  ; LOCAL angle :a, 15 + RANDOM 25", "  ; brown or green", "  ; FD, LT, smaller tree, RT, smaller tree, LT, BK", "END"] + GROUND_LINE + [GROUND, "TREE 50"],
              "trace": TREE + GROUND_LINE + [GROUND, "TREE 50"],
              "hint": "IF :size < 6 [STOP]. LOCAL \"a. MAKE \"a 15 + RANDOM 25. IFELSE :size < 12 [SETPC green] [SETPC brown]. FD :size LT :a TREE :size * 0.7 RT :a * 2 TREE :size * 0.7 LT :a BK :size.",
              "checks": [VALID, proc("TREE", "TREE has one input and calls itself many times", "TREE 50 should call TREE many times. Each branch calls TREE twice.", inputs=1, used=50), has(r"\bSTOP\b", "Has a base case with STOP", "Start TREE with IF :size < 6 [STOP]."),
                         has(r"LOCAL\s+\"a\b", "Uses LOCAL for the angle", "Add LOCAL \"a before MAKE \"a."), has(r"\bRANDOM\b", "Uses RANDOM for the angle", "Make the angle random with RANDOM 25."),
                         cols("brown", "Uses brown for the trunk", "The trunk and big branches should be brown."), cols("green", "Uses green for the leaves", "Branches shorter than 12 should be green."),
                         ends(0, -100, "Ends back at the start of the trunk", "The turtle should end at [0 -100], facing 0. Check the turns and BK :size.", heading=0)],
              "solution": RTREE + GROUND_LINE + [GROUND, "TREE 50"]}, outline="on"),
        task({"type": "code", "project": True, "title": "Project part 2: plant the forest",
              "html": "<p><code>TREE</code> and the ground are made for you. Write the inside of <code>FOREST :count</code>:</p>"
                      "<ol><li>Use <code>FOR [i 1 :count 1]</code> to plant <code>:count</code> trees.</li><li>For each tree, pick a random x with <code>MAKE \"x -120 + RANDOM 240</code>.</li>"
                      "<li>Move there without drawing: <code>PU SETXY :x -100 PD SETH 0</code>.</li><li>Draw a tree with a random size: <code>TREE 30 + RANDOM 16</code>.</li></ol>"
                      "<p>The last line plants 6 trees.</p>",
              "starter": RTREE + GROUND_LINE + ["TO FOREST :count", "  ; FOR each tree: random x, move there, TREE with a random size", "END", "FOREST 6"],
              "trace": TREE + GROUND_LINE + ["PU SETXY -90 -100 PD TREE 40", "PU SETXY 10 -100 PD TREE 45", "PU SETXY 90 -100 PD TREE 35"],
              "hint": "FOR [i 1 :count 1] [MAKE \"x -120 + RANDOM 240 PU SETXY :x -100 PD SETH 0 TREE 30 + RANDOM 16]",
              "checks": [VALID, proc("FOREST", "FOREST has one input and is used", "Write TO FOREST :count ... END and call it with FOREST 6.", inputs=1, used=1), proc("TREE", "TREE is called for every tree", "FOREST 6 should call TREE six times, and each tree calls TREE many times.", inputs=1, used=150),
                         has(r"\b(FOR|REPEAT)\b", "Plants the trees with a loop", "Use FOR [i 1 :count 1] [ ... ] to plant :count trees."), has(r"TO\s+FOREST\b[\s\S]*?\bRANDOM\b", "Uses RANDOM inside FOREST", "Use RANDOM inside FOREST to pick each tree's x."),
                         cols("green", "Draws green leaves", "The trees should have green leaves."), ends(None, -100, "Ends on the ground", "The last tree should be planted on the ground, where y is -100.", tol=3)],
              "solution": RTREE + GROUND_LINE + FOREST_PROC + ["FOREST 6"]}, outline="off"),
        {"type": "learn", "title": "Well done, programmer!",
         "image": img("logo2-forest-finished.svg", "A finished forest: six trees of different sizes and shapes standing on a ground line, with brown trunks and green leaves."),
         "html": "<p>You planted a whole forest from one small recursive procedure:</p>"
                 "<ul><li>You wrote procedures that call themselves, with a <strong>base case</strong> and a <strong>recursive case</strong>, and you saw the <strong>call stack</strong> at work.</li>"
                 "<li>You used <code>OUTPUT</code> with recursion for <strong>factorials</strong> and running totals.</li>"
                 "<li>You drew <strong>fractals</strong>: the Koch snowflake, the Sierpinski triangle and random trees.</li></ul>"
                 "<p>Want more? Plant 20 trees, or make some trees autumn red. In Section 8 you will watch algorithms work: searching and sorting, drawn as bars you can see.</p>"},
    ],
}

data = {"lessons": [L1, L2, L3, L4, L5, L6]}
for lesson in data["lessons"]:
    for s in lesson["steps"]:
        s.pop("html_after", None)
        if len(s.get("remember", [])) > 4:  # a Remember box holds 1 to 4 points: join the last two
            s["remember"][3:] = [" ".join(s["remember"][3:])]
(ROOT / "section-7.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote section-7.json:", sum(len(l["steps"]) for l in data["lessons"]), "steps")
