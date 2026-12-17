# Source of content/logo-course-2/section-1.json. Edit the JSON directly for small changes.
"""Writes content/logo-course-2/section-1.json (Logo Course 2, Section 1: Plan Before You Draw).
Reading level about 11 to 12 years. Cambridge pseudocode sits beside the Logo where it helps (approved for Sections 1, 3, 4 and 8).
In pseudocode the turtle commands are written as procedures: CALL Forward(100), CALL Right(90).
Outline (dotted target): off by default; on only for the "draw this" project parts (plan section 1)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content" / "logo-course-2"


def img(name, alt):
    return {"src": f"logo-course-2/{name}", "alt": alt, "width": 640, "height": 480}


VALID = {"type": "valid", "label": "Runs with no mistakes", "fail": "Logo found a mistake. Read the yellow Fix this box under the drawing."}


def shape(label="Draws the picture you were asked for", fail="Your drawing is not the same as the one asked for yet. Check your numbers and the order of your steps. Press Show outline to see the target."):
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


def out(lines, label, fail):
    return {"type": "output", "lines": lines, "label": label, "fail": fail}


def colour(name, label, fail):
    return {"type": "colours", "colour": name, "label": label, "fail": fail}


def task(step, outline="off"):
    """A code task with a dotted target: the outline starts hidden (Show outline brings it back), or showing on project parts."""
    step["outline"] = outline
    return step


def grownup(text):
    return f'<aside class="lc-grownup"><p class="lc-grownup-title">Grown-up corner</p>{text}</aside>'


PREDICT = "Predict what happens. Choose your answer, then run the code to check."

# ---------------------------------------------------------------- Lesson 1: algorithms
L1 = {
    "id": "algorithms",
    "title": "Algorithms: Steps in Order",
    "summary": "Learn what an algorithm is, why the order of the steps matters, and how the same algorithm can be written in English, in pseudocode and in Logo.",
    "steps": [
        {"type": "learn", "title": "What is an algorithm?",
         "html": "<p>Before a programmer writes any code, they work out the <strong>steps</strong> that solve the problem. A list of steps like this is called an <strong>algorithm</strong>.</p><!--term-->"
                 "<p>You already follow algorithms every day. A recipe, the directions to a friend's house and the rules of a game are all algorithms.</p>"
                 "<p>The picture shows an algorithm for a square, first in English, then in Logo. The English is for people. The Logo is the same steps in a language the turtle understands, so we call it <strong>code</strong>.</p><!--term-->",
         "image": img("logo2-algorithm-vs-code.svg", "One algorithm written two ways. In English: 1, forward 100 steps. 2, turn right 90. 3, do steps 1 and 2 four times in all. In Logo: REPEAT 4 [FD 100 RT 90]. Both draw the same square."),
         "code": ["REPEAT 4 [FD 100 RT 90]"],
         "after": "<ul><li>Try it. The turtle follows the steps and draws a square.</li><li>The algorithm did not change when we wrote it in Logo. Only the language changed.</li></ul>",
         "terms": [{"word": "Algorithm", "say": "A set of steps, in order, that solves a problem or does a job.", "eg": "1. Forward 100. 2. Turn right 90. 3. Do it 4 times."},
                   {"word": "Code", "say": "An algorithm written in a programming language, so a computer can run it.", "eg": "REPEAT 4 [FD 100 RT 90]", "mark": "REPEAT 4 [FD 100 RT 90]"}],
         "cheat": [{"code": "algorithm", "say": "The steps, in order, that solve a problem. Plan it before you code it."}]},
        {"type": "learn", "title": "The order matters",
         "html": "<p>An algorithm is not just a bag of steps. The steps must come in the right <strong>order</strong>. Running steps one after another, from the top down, is called <strong>sequence</strong>.</p><!--term-->"
                 "<p>Look at the picture. Order A and Order B use the same three steps. But they are in a different order, so the turtle draws something different.</p>",
         "image": img("logo2-order-matters.svg", "Order A is FD 100, RT 90, FD 60. It draws an L shape: up, then right. Order B has the same three steps in another order: RT 90, FD 100, FD 60. It draws one long line to the right."),
         "code": ["FD 100", "RT 90", "FD 60"],
         "after": "<ul><li>Try it. You get Order A, the L shape.</li><li>Now move the line <code>RT 90</code> to the top and run it again. The same steps make a straight line.</li></ul>",
         "terms": [{"word": "Sequence", "say": "Steps that run one after another, in the order they are written.", "eg": "FD 100\nRT 90\nFD 60"}],
         "cheat": [{"code": "FD 100\nRT 90\nFD 60", "say": "Sequence: the steps run from the top down, one at a time."}]},
        {"type": "learn", "title": "Three ways to write one algorithm",
         "html": "<p>Programmers often plan in <strong>pseudocode</strong> before they write real code. Pseudocode looks a bit like a program, but it is written for people, not for a computer.</p><!--term-->"
                 "<p>Exams such as Cambridge IGCSE Computer Science use their own pseudocode. In this course you will often see it next to the Logo. To write turtle commands in pseudocode, we pretend they are procedures called <code>Forward</code> and <code>Right</code>, and we use <code>CALL</code> to run them.</p>",
         "image": img("logo2-three-ways.svg", "A triangle algorithm written three ways. English: do this 3 times, go forward 100, turn right 120. Pseudocode: FOR S from 1 to 3, CALL Forward(100), CALL Right(120), NEXT S. Logo: REPEAT 3 [FD 100 RT 120]. All three say the same steps in the same order, but only the Logo can run."),
         "code": ["REPEAT 3 [", "  FD 100", "  RT 120", "]"],
         "pseudo": ["FOR Side ← 1 TO 3", "  CALL Forward(100)", "  CALL Right(120)", "NEXT Side"],
         "after": "<ul><li>Try it. The Logo draws a triangle.</li><li>The pseudocode's <code>FOR ... NEXT</code> does the same job as Logo's <code>REPEAT</code>: it runs the steps inside it 3 times.</li></ul>",
         "terms": [{"word": "Pseudocode", "say": "A way to write an algorithm that looks like code but is meant for people to read. It cannot run.", "eg": "CALL Forward(100)", "mark": "CALL"}],
         "cheat": [{"code": "CALL Forward(100)", "say": "Pseudocode for FD 100. CALL runs a procedure."}, {"code": "FOR Side ← 1 TO 3 ... NEXT Side", "say": "Pseudocode for REPEAT 3 [ ... ]."}],
         "remember": ["An <strong>algorithm</strong> is a set of steps, in order, that solves a problem.", "The order of the steps (the <strong>sequence</strong>) changes what happens.",
                      "The same algorithm can be written in English, in <strong>pseudocode</strong> or in Logo. Only the Logo can run."]},
        {"type": "quiz", "ask": "What is an algorithm?", "options": ["A set of steps, in order, that solves a problem", "Any program that draws a picture", "A mistake in a program", "A list of colour names"], "answer": 0,
         "explain": "An algorithm is the plan: the steps and their order. Code is that plan written in a programming language."},
        {"type": "quiz", "ask": "Which step is exact enough for the turtle to follow?", "options": ["Go forward 80 steps", "Draw a nice shape", "Go forward a bit", "Turn round a little"], "answer": 0,
         "explain": "A computer cannot guess. Every step must say exactly what to do, with numbers where they are needed. \"Go forward 80 steps\" is exact. The others are not."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["RT 90", "FD 100", "LT 90", "FD 50"],
         "options": ["A line to the right, then a line up", "A line up, then a line to the right", "One long line to the right", "A line to the left, then a line up"], "answer": 0,
         "explain": "The turtle turns right first, so the first line goes right. Then it turns left to face up again, so the second line goes up."},
        {"type": "quiz", "ask": "The order of the steps in an algorithm does not change the result.", "options": ["True", "False"], "answer": 1,
         "explain": "False. The same steps in a different order can do something different, as Order A and Order B showed."},
        {"type": "fill", "ask": "Finish the code for this algorithm: forward 120, turn right 90, forward 60, turn right 90, forward 120.",
         "code": ["FD [[120]]", "RT 90", "FD [[60]]", "[[RT]] 90", "FD 120"], "extra": ["LT", "90"],
         "explain": "Each line of Logo matches one step of the algorithm, in the same order. The result is three sides of a rectangle."},
        task({"type": "code", "title": "Spot the bug: steps in the wrong order",
              "html": "<p>The algorithm is: <strong>1.</strong> forward 100, <strong>2.</strong> turn right 90, <strong>3.</strong> forward 60. It should draw an L shape that goes up, then right.</p>"
                      "<p>The code below has the right steps, but not in the right order. Press ▶ Run, then fix it.</p>",
              "starter": ["RT 90", "FD 100", "FD 60"], "trace": ["FD 100", "RT 90", "FD 60"],
              "hint": "The first step in the algorithm is forward 100. Move RT 90 so it comes after FD 100.",
              "checks": [VALID, shape("Draws the L shape: up 100, then right 60", "Your drawing is not the L shape yet. Put the three steps in the same order as the algorithm.")],
              "solution": ["FD 100", "RT 90", "FD 60"]}),
        task({"type": "code", "title": "Your turn: from English to Logo",
              "html": "<p>Turn this algorithm into Logo. It draws two steps of a staircase.</p>"
                      "<ol><li>Go forward 50.</li><li>Turn right 90.</li><li>Go forward 50.</li><li>Turn left 90.</li><li>Go forward 50.</li><li>Turn right 90.</li><li>Go forward 50.</li></ol>"
                      "<p>Write one line of Logo for each step, in the same order.</p>",
              "starter": ["; Write one line of Logo for each step"], "trace": ["FD 50", "RT 90", "FD 50", "LT 90", "FD 50", "RT 90", "FD 50"],
              "hint": "Step 1 is FD 50. Step 2 is RT 90. Step 4 turns the other way, so it is LT 90.",
              "checks": [VALID, shape("Draws the two steps of the staircase", "Your drawing is not the staircase yet. Check each line against its step, and check the turn in step 4.")],
              "solution": ["FD 50", "RT 90", "FD 50", "LT 90", "FD 50", "RT 90", "FD 50"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 2: decomposition
WALLS = ["TO WALLS", "  REPEAT 4 [FD 80 RT 90]", "END"]
ROOF = ["TO ROOF", "  FD 80 RT 30", "  REPEAT 3 [FD 80 RT 120]", "  LT 30 BK 80", "END"]
HOUSE = ["TO HOUSE", "  WALLS", "  ROOF", "END"]
POLE = ["TO POLE", "  FD 150", "END"]
FLAG = ["TO FLAG", "  REPEAT 2 [RT 90 FD 80 RT 90 FD 50]", "END"]
L2 = {
    "id": "decomposition",
    "title": "Decomposition: Break It Into Parts",
    "summary": "Break a big picture into smaller parts, turn each part into a procedure, and build the whole picture from its parts.",
    "steps": [
        {"type": "learn", "title": "Big problems, small parts",
         "html": "<p>A robot picture looks hard to draw. But it is easy if you break it into parts: a head, a body, two arms and two legs. Breaking a problem into smaller parts is called <strong>decomposition</strong>.</p><!--term-->"
                 "<p>Each small part is a <strong>sub-problem</strong>. A sub-problem is easier to plan, easier to code and easier to test on its own.</p><!--term-->"
                 "<p>You can even break a part into smaller parts again. The arms are two of the same shape, so you only have to plan one arm.</p>",
         "image": img("logo2-decomposition-tree.svg", "Decomposition of a robot. The ROBOT at the top is broken into four parts below it: HEAD, a small square; BODY, a large rectangle; ARMS, two thin rectangles; and LEGS, two rectangles."),
         "terms": [{"word": "Decomposition", "say": "Breaking a big problem into smaller parts that are easier to solve.", "eg": "ROBOT = HEAD + BODY + ARMS + LEGS"},
                   {"word": "Sub-problem", "say": "One of the smaller parts of a big problem. Each sub-problem can be solved on its own.", "eg": "TO HEAD", "mark": "HEAD"}],
         "cheat": [{"code": "decomposition", "say": "Break a big picture into parts. Plan and code each part on its own."}]},
        {"type": "learn", "title": "One procedure for each part",
         "html": "<p>In Logo, each part becomes a <strong>procedure</strong>. A house has two parts, the walls and the roof, so it has two procedures: <code>WALLS</code> and <code>ROOF</code>.</p>"
                 "<p>A third procedure, <code>HOUSE</code>, puts the parts together. It is the <strong>main procedure</strong>: it does not draw anything itself, it just runs the parts in order.</p><!--term-->"
                 "<p>The pseudocode shows the same plan. In pseudocode, a procedure starts with <code>PROCEDURE</code> and ends with <code>ENDPROCEDURE</code>.</p>",
         "image": img("logo2-parts-to-procedures.svg", "Each part becomes a procedure. WALLS draws a square. ROOF draws a triangle. The main procedure HOUSE runs WALLS, then ROOF, and the two parts make a house."),
         "code": WALLS + ROOF + HOUSE + ["HOUSE"],
         "pseudo": ["PROCEDURE House", "  CALL Walls", "  CALL Roof", "ENDPROCEDURE", "", "CALL House"],
         "after": "<ul><li>Try it. <code>HOUSE</code> draws the walls, then the roof.</li><li>Notice that <code>ROOF</code> ends with the turtle back where it started. Each part tidies up after itself, so the next part starts in the right place.</li></ul>",
         "terms": [{"word": "Main procedure", "say": "The procedure that puts all the parts together by running them in order.", "eg": "TO HOUSE\n  WALLS\n  ROOF\nEND", "mark": "WALLS\n  ROOF"}],
         "cheat": [{"code": "TO HOUSE\n  WALLS\n  ROOF\nEND", "say": "A main procedure: it runs the part procedures in order."}, {"code": "PROCEDURE House ... ENDPROCEDURE", "say": "A procedure in pseudocode."}],
         "remember": ["<strong>Decomposition</strong> breaks a big problem into smaller <strong>sub-problems</strong>.", "In Logo, each part becomes a procedure.",
                      "A <strong>main procedure</strong> runs the parts in order.", "A part you need twice is written once and used twice."]},
        {"type": "quiz", "ask": "What is decomposition?", "options": ["Breaking a problem into smaller parts", "Writing all the code in one long list", "Rubbing out the drawing", "Turning the turtle round"], "answer": 0,
         "explain": "Decomposition means breaking a big problem into smaller sub-problems, so each one is easier to solve."},
        {"type": "quiz", "ask": "A robot is broken into HEAD, BODY, ARM and LEG. Which part is written once but used twice?", "options": ["ARM", "HEAD", "BODY", "ROBOT"], "answer": 0,
         "explain": "A robot has two arms (and two legs), so ARM can be one procedure that the main procedure uses twice. It has only one head and one body."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["TO STEP", "  FD 30 RT 90", "  FD 30 LT 90", "END", "STEP", "STEP", "STEP"],
         "options": ["A staircase with three steps", "A square", "One straight line", "A triangle"], "answer": 0,
         "explain": "STEP draws one stair: up, then across, then turns back to face up. Using STEP three times draws three stairs."},
        {"type": "quiz", "ask": "A sub-problem can be planned, coded and tested on its own.", "options": ["True", "False"], "answer": 0,
         "explain": "True. That is the point of decomposition: you can get one part working before you start the next."},
        {"type": "fill", "ask": "Finish the main procedure. A tree is a TRUNK, then LEAVES on top.",
         "code": ["TO TRUNK", "  FD 60", "END", "TO LEAVES", "  REPEAT 3 [LT 120 FD 40]", "END", "TO TREE", "  [[TRUNK]]", "  [[LEAVES]]", "END", "TREE"],
         "extra": ["TREE", "END"],
         "explain": "TREE is the main procedure. It runs TRUNK first, so the turtle ends at the top of the trunk, and then LEAVES draws on top."},
        {"type": "code", "title": "Spot the bug: a part with the wrong name",
         "html": "<p>This program should draw a house with the <code>WALLS</code> and <code>ROOF</code> procedures. Press ▶ Run and read the yellow box. Then fix the main procedure.</p>",
         "starter": WALLS + ROOF + ["TO HOUSE", "  WALL", "  ROOF", "END", "HOUSE"], "trace": WALLS + ROOF + HOUSE + ["HOUSE"], "outline": "off",
         "hint": "The procedure is called WALLS, with an S. The main procedure must use the exact name.",
         "checks": [VALID, proc("WALLS", "Uses the WALLS procedure", "The main procedure must run WALLS, spelled exactly the same as its TO line.", used=1), shape("Draws the whole house", "Your drawing is not the house yet.")],
         "solution": WALLS + ROOF + HOUSE + ["HOUSE"]},
        task({"type": "code", "title": "Your turn: a flag in two parts",
              "html": "<p>A flag has two parts: a <strong>pole</strong> and the <strong>flag</strong> itself. The <code>POLE</code> procedure is done. It draws a line up 150 and leaves the turtle at the top.</p>"
                      "<ol><li>Write a procedure <code>FLAG</code> that draws a rectangle <strong>80 wide</strong> and <strong>50 tall</strong>, going right from the top of the pole and down. Use <code>REPEAT 2 [RT 90 FD 80 RT 90 FD 50]</code>.</li>"
                      "<li>Write a main procedure <code>FLAGPOLE</code> that runs <code>POLE</code>, then <code>FLAG</code>.</li><li>On the last line, run <code>FLAGPOLE</code>.</li></ol>",
              "starter": POLE + ["; Write TO FLAG here", "", "; Write TO FLAGPOLE here", ""],
              "trace": POLE + FLAG + ["TO FLAGPOLE", "  POLE", "  FLAG", "END", "FLAGPOLE"],
              "hint": "TO FLAG, then the REPEAT line, then END. TO FLAGPOLE, then POLE and FLAG on their own lines, then END. Last line: FLAGPOLE.",
              "checks": [VALID, proc("FLAG", "Has a FLAG procedure that is used", "Write TO FLAG ... END, and make sure the main procedure runs it.", used=1),
                         proc("FLAGPOLE", "Has a main procedure FLAGPOLE that is used", "Write TO FLAGPOLE with POLE and FLAG inside, and run FLAGPOLE on the last line.", used=1),
                         shape("Draws the pole with the flag at the top", "Your drawing is not the flag on its pole yet. The flag starts at the top of the pole and goes right, then down.")],
              "solution": POLE + FLAG + ["TO FLAGPOLE", "  POLE", "  FLAG", "END", "FLAGPOLE"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 3: flowcharts
L3 = {
    "id": "flowcharts",
    "title": "Flowcharts for Turtle Programs",
    "summary": "Draw an algorithm as a flowchart, learn the five flowchart symbols, and turn a flowchart with a loop or a decision into Logo.",
    "steps": [
        {"type": "learn", "title": "Flowchart symbols",
         "html": "<p>A <strong>flowchart</strong> is a picture of an algorithm. Each step goes in a box, and arrows show which step comes next.</p><!--term-->"
                 "<p>The shape of the box tells you what kind of step it is. These are the symbols used in Cambridge IGCSE:</p>"
                 "<ul><li>A rounded box is a <strong>terminator</strong>: START or STOP.</li><li>A rectangle is a <strong>process</strong>: something to do, like FD 100.</li>"
                 "<li>A slanted box is <strong>input or output</strong>, like PRINT.</li><li>A diamond is a <strong>decision</strong>: a question with a Yes and a No way out.</li><li>Arrows are <strong>flow lines</strong>.</li></ul><!--term--><!--term-->",
         "image": img("logo2-flowchart-symbols.svg", "The flowchart symbols. A rounded box for START or STOP, called a terminator. A rectangle for a process, such as FD 100. A slanted box for input or output, such as PRINT XCOR. A diamond for a decision, such as Size > 50?, with two ways out. An arrow is a flow line that shows what comes next."),
         "terms": [{"word": "Flowchart", "say": "A picture of an algorithm. Boxes show the steps and arrows show the order."},
                   {"word": "Process", "say": "A flowchart step that does something. It goes in a rectangle.", "eg": "FD 100"},
                   {"word": "Decision", "say": "A flowchart step that asks a question with two answers, Yes and No. It goes in a diamond.", "eg": "Count = 4?"}],
         "cheat": [{"code": "▭ process   ◇ decision", "say": "Rectangle: do something. Diamond: ask a Yes or No question."}, {"code": "⬭ START / STOP", "say": "Rounded boxes start and end a flowchart."}]},
        {"type": "learn", "title": "A flowchart for a square",
         "html": "<p>This flowchart draws a square. It uses a <strong>counter</strong> called Count to remember how many sides are done.</p>"
                 "<p>After each side, the diamond asks <strong>Count = 4?</strong> If the answer is No, the arrow goes back up and the turtle draws another side. If the answer is Yes, the flowchart stops.</p>"
                 "<p>An arrow that goes back up makes a <strong>loop</strong>. In Logo, the whole loop is one line: <code>REPEAT 4 [FD 100 RT 90]</code>. The pseudocode shows the loop with <code>REPEAT ... UNTIL</code>.</p><!--term-->",
         "image": img("logo2-flowchart-square.svg", "A flowchart that draws a square. START. Count is set to 0. Forward 100 and right 90. Count goes up by 1. A diamond asks: Count = 4? If No, an arrow goes back up to the forward step. If Yes, the flowchart goes to STOP. Next to it, the square it draws."),
         "code": ["REPEAT 4 [FD 100 RT 90]"],
         "pseudo": ["Count ← 0", "REPEAT", "  CALL Forward(100)", "  CALL Right(90)", "  Count ← Count + 1", "UNTIL Count = 4"],
         "after": "<ul><li>Try it. The Logo and the flowchart draw the same square.</li><li>Logo's REPEAT keeps its own count, so you do not have to.</li></ul>",
         "terms": [{"word": "Loop", "say": "Part of an algorithm that runs again and again. In a flowchart, it is an arrow that goes back up.", "eg": "REPEAT 4 [FD 100 RT 90]", "mark": "REPEAT 4"}],
         "cheat": [{"code": "Count ← Count + 1", "say": "Pseudocode: add 1 to a counter."}, {"code": "REPEAT ... UNTIL Count = 4", "say": "Pseudocode: a loop that stops when its question is true."}]},
        {"type": "learn", "title": "A decision in a flowchart",
         "html": "<p>A decision lets the algorithm <strong>choose</strong>. In this flowchart, the turtle draws in red if Size is more than 50, and in blue if it is not.</p>"
                 "<p>In Logo, a decision with two ways out is <code>IFELSE</code>. The first <code>[ ]</code> is the Yes way. The second <code>[ ]</code> is the No way.</p>",
         "image": img("logo2-flowchart-decision.svg", "A flowchart with a decision. Size is set to 80. A diamond asks: Size > 50? Yes leads to pen red. No leads to pen blue. Both ways join again at FD Size. Next to it, the Logo: MAKE size 80, IFELSE :size > 50 [SETPC red] [SETPC blue], FD :size. 80 is more than 50, so the line is red."),
         "code": ["MAKE \"size 80", "IFELSE :size > 50 [SETPC red] [SETPC blue]", "FD :size"],
         "pseudo": ["Size ← 80", "IF Size > 50", "  THEN", "    CALL PenColour(\"red\")", "  ELSE", "    CALL PenColour(\"blue\")", "ENDIF", "CALL Forward(Size)"],
         "after": "<ul><li>Try it. The line is red, because 80 is more than 50.</li><li>Change <code>80</code> to <code>30</code> and run it again. Now the line is short and blue.</li></ul>",
         "cheat": [{"code": "IFELSE :size > 50 [SETPC red] [SETPC blue]", "say": "A decision with two ways out: the first [ ] for Yes, the second [ ] for No."}],
         "remember": ["A <strong>flowchart</strong> shows an algorithm as boxes and arrows.", "Rectangle: a <strong>process</strong>. Diamond: a <strong>decision</strong>. Rounded box: START or STOP.",
                      "An arrow that goes back up makes a <strong>loop</strong>.", "A decision in Logo is <code>IF</code> or <code>IFELSE</code>."]},
        {"type": "quiz", "ask": "Which flowchart symbol shows a decision?", "options": ["A diamond", "A rectangle", "A rounded box", "A slanted box"], "answer": 0,
         "explain": "A decision is a diamond. It holds a question with two ways out, Yes and No."},
        {"type": "quiz", "ask": "In a flowchart, what does an arrow that goes back up to an earlier box show?", "options": ["A loop", "A mistake", "The end of the program", "An input"], "answer": 0,
         "explain": "Going back to an earlier step means those steps run again. That is a loop."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"size 30", "IFELSE :size > 50 [SETPC red] [SETPC blue]", "FD :size"],
         "options": ["A short blue line", "A short red line", "A long red line", "Nothing, because there is a mistake"], "answer": 0,
         "explain": "30 is not more than 50, so the answer to the question is No. The second [ ] runs and the pen turns blue. The line is 30 long."},
        {"type": "quiz", "ask": "A process box (a rectangle) can have two arrows coming out of it: Yes and No.", "options": ["True", "False"], "answer": 1,
         "explain": "False. Only a decision (a diamond) has two ways out. A process box has one arrow out."},
        {"type": "fill", "ask": "This flowchart draws a hexagon: forward 60, turn right 60, and stop when Count = 6. Finish the Logo.",
         "code": ["REPEAT [[6]] [FD 60 RT [[60]]]"], "extra": ["4", "90"],
         "explain": "The loop runs 6 times, once for each side, and each turn is 360 / 6 = 60."},
        {"type": "code", "title": "Spot the bug: the code does not match the flowchart",
         "html": "<p>A flowchart says: <strong>START</strong>, then <strong>Count ← 0</strong>. Then <strong>FD 60, RT 60</strong> and <strong>Count ← Count + 1</strong>. Then the decision <strong>Count = 6?</strong> No goes back up. Yes goes to <strong>STOP</strong>.</p>"
                 "<p>It should draw a hexagon, but the code below draws something else. Press ▶ Run, then fix the code so it matches the flowchart.</p>",
         "starter": ["REPEAT 6 [FD 60 RT 90]"], "trace": ["REPEAT 6 [FD 60 RT 60]"], "outline": "off",
         "pseudo": ["Count ← 0", "REPEAT", "  CALL Forward(60)", "  CALL Right(60)", "  Count ← Count + 1", "UNTIL Count = 6"],
         "hint": "Look at the turn in the flowchart. It is RT 60, not RT 90.",
         "checks": [VALID, shape("Draws a hexagon with sides of 60", "Your drawing is not the hexagon yet. Check the turn.")],
         "solution": ["REPEAT 6 [FD 60 RT 60]"]},
        task({"type": "code", "title": "Your turn: code a flowchart with a decision",
              "html": "<p>Turn this flowchart into Logo:</p>"
                      "<ol><li><strong>START</strong></li><li><strong>Size ← 120</strong></li><li>Decision: <strong>Size > 100?</strong> Yes: pen <strong>red</strong>. No: pen <strong>blue</strong>.</li>"
                      "<li>Draw a square with sides of length <strong>Size</strong>.</li><li><strong>STOP</strong></li></ol>"
                      "<p>The first line is done for you. Use <code>IFELSE</code> for the decision, and <code>:size</code> for the length of each side.</p>",
              "starter": ["MAKE \"size 120"], "trace": ["MAKE \"size 120", "REPEAT 4 [FD :size RT 90]"],
              "pseudo": ["Size ← 120", "IF Size > 100", "  THEN", "    CALL PenColour(\"red\")", "  ELSE", "    CALL PenColour(\"blue\")", "ENDIF", "FOR Side ← 1 TO 4", "  CALL Forward(Size)", "  CALL Right(90)", "NEXT Side"],
              "hint": "IFELSE :size > 100 [SETPC red] [SETPC blue], then REPEAT 4 [FD :size RT 90].",
              "checks": [VALID, has(r"\bIFELSE\b", "Uses IFELSE for the decision", "Use IFELSE with a question and two [ ] lists, like IFELSE :size > 100 [SETPC red] [SETPC blue]."),
                         colour("red", "Draws in red (120 is more than 100)", "The square should be red, because 120 is more than 100. Check the question and the first [ ]."),
                         shape("Draws a square with sides of 120", "Your drawing is not a square with sides of 120 yet. Use :size for each side.")],
              "solution": ["MAKE \"size 120", "IFELSE :size > 100 [SETPC red] [SETPC blue]", "REPEAT 4 [FD :size RT 90]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 4: tracing
L4 = {
    "id": "tracing",
    "title": "Tracing: Dry Run a Program",
    "summary": "Follow a program on paper with a trace table, check where the turtle ends with PRINT, and trace a loop one pass at a time.",
    "steps": [
        {"type": "learn", "title": "A dry run with a trace table",
         "html": "<p>Good programmers can say what a program will do <strong>before</strong> they run it. They follow the code on paper, one line at a time. This is called a <strong>dry run</strong>.</p><!--term-->"
                 "<p>To keep track, they use a <strong>trace table</strong>. It has one column for each value you care about. For the turtle, that is <strong>x</strong> (across), <strong>y</strong> (up) and <strong>heading</strong> (the way it faces). Each row shows the values after one line of code.</p><!--term-->"
                 "<p>The turtle starts at x 0, y 0, facing up (heading 0). <code>FD 100</code> changes y. <code>RT 90</code> changes the heading to 90, so the turtle faces right. Now <code>FD 50</code> changes x.</p>",
         "image": img("logo2-trace-table.svg", "A trace table for four lines of code: FD 100, RT 90, FD 50, LT 90. It has columns for Line, x, y and heading. At the start: 0, 0, 0. After line 1: 0, 100, 0. After line 2: 0, 100, 90. After line 3: 50, 100, 90. After line 4: 50, 100, 0."),
         "code": ["FD 100", "RT 90", "FD 50", "LT 90"],
         "after": "<ul><li>Try it. Press <strong>Show grid</strong> under the drawing to check: the turtle ends at x 50, y 100, facing up.</li></ul>"
                  + grownup("<p>A trace table for the turtle is a gentle first trace table: the values are easy to see on the grid. Section 2 onwards traces variables, which is what IGCSE exam questions ask for.</p>"),
         "terms": [{"word": "Dry run", "say": "Following a program on paper, one line at a time, without running it on a computer."},
                   {"word": "Trace table", "say": "A table that records the values after each line of a dry run.", "eg": "Line | x | y | heading"}],
         "cheat": [{"code": "Line | x | y | heading", "say": "The columns of a turtle trace table. Fill in one row per line of code."}]},
        {"type": "learn", "title": "Check with PRINT",
         "html": "<p>After a dry run, you can check your answers. <code>PRINT</code> writes a value in the <strong>Output</strong> panel under the drawing.</p><!--term-->"
                 "<p><code>XCOR</code>, <code>YCOR</code> and <code>HEADING</code> give the turtle's x, y and heading. Put <code>PRINT</code> in front of each one to see it.</p>",
         "image": img("logo2-output-panel.svg", "PRINT shows a value in the Output panel. The code FD 100, RT 90, FD 50, then PRINT XCOR, PRINT YCOR and PRINT HEADING. The turtle draws up 100 and right 50. The Output panel under the drawing shows 50, 100 and 90."),
         "code": ["FD 100", "RT 90", "FD 50", "PRINT XCOR", "PRINT YCOR", "PRINT HEADING"],
         "pseudo": ["CALL Forward(100)", "CALL Right(90)", "CALL Forward(50)", "OUTPUT XCor", "OUTPUT YCor", "OUTPUT Heading"],
         "after": "<ul><li>Try it. The Output panel shows <code>50</code>, <code>100</code> and <code>90</code>.</li><li>In pseudocode, showing a value is <code>OUTPUT</code>. In Logo it is <code>PRINT</code>.</li></ul>",
         "terms": [{"word": "PRINT", "say": "Shows a value (a number or some words) in the Output panel under the drawing.", "eg": "PRINT XCOR", "mark": "PRINT"}],
         "cheat": [{"code": "PRINT XCOR", "say": "Shows how far across the turtle is (x)."}, {"code": "PRINT YCOR", "say": "Shows how far up the turtle is (y)."}, {"code": "PRINT HEADING", "say": "Shows the way the turtle faces: 0 up, 90 right, 180 down, 270 left."}]},
        {"type": "learn", "title": "Tracing a loop",
         "html": "<p>In a loop, the same lines run many times. A trace table for a loop has a row for each <strong>pass</strong> (each time round).</p>"
                 "<p>This square has a <code>PRINT HEADING</code> inside the loop, so it prints the heading after every pass. Do a dry run first: what will the four numbers be?</p>"
                 "<div class=\"pc-trace-wrap\"><table class=\"pc-trace\"><thead><tr><th>Pass</th><th>x</th><th>y</th><th>heading</th></tr></thead><tbody>"
                 "<tr><td>1</td><td>0</td><td>50</td><td>90</td></tr><tr><td>2</td><td>50</td><td>50</td><td>180</td></tr>"
                 "<tr><td>3</td><td>50</td><td>0</td><td>270</td></tr><tr><td>4</td><td>0</td><td>0</td><td>0</td></tr></tbody></table></div>",
         "code": ["REPEAT 4 [FD 50 RT 90 PRINT HEADING]"],
         "pseudo": ["FOR Pass ← 1 TO 4", "  CALL Forward(50)", "  CALL Right(90)", "  OUTPUT Heading", "NEXT Pass"],
         "after": "<ul><li>Try it. The Output panel shows 90, 180, 270 and 0, one for each pass.</li><li>After the fourth turn, the heading is 360, which is the same as 0: facing up again.</li></ul>",
         "cheat": [{"code": "REPEAT 4 [FD 50 RT 90 PRINT HEADING]", "say": "PRINT inside a loop shows a value on every pass."}],
         "remember": ["A <strong>dry run</strong> follows the code on paper, one line at a time.", "A <strong>trace table</strong> has a column for each value and a row for each line (or each pass of a loop).",
                      "<code>PRINT</code> shows a value in the Output panel, so you can check your dry run."]},
        {"type": "quiz", "ask": "What is a dry run?", "options": ["Following a program on paper, line by line, without a computer", "Running a program very fast", "A program with no mistakes", "Deleting the drawing"], "answer": 0,
         "explain": "In a dry run you work out what the program does yourself, writing the values in a trace table."},
        {"type": "quiz", "ask": "The turtle starts at x 0, y 0, facing up. It runs FD 100, RT 90, FD 50. Where is it now?", "options": ["x 50, y 100", "x 100, y 50", "x 0, y 150", "x 50, y 0"], "answer": 0,
         "explain": "FD 100 takes it up to y 100. RT 90 makes it face right. FD 50 takes it 50 across, so x is 50 and y is still 100."},
        {"type": "quiz", "predict": True, "ask": "Predict what the Output panel shows. Choose your answer, then run the code to check.", "code": ["RT 90", "FD 80", "LT 90", "FD 30", "PRINT XCOR"],
         "options": ["80", "30", "110", "0"], "answer": 0,
         "explain": "The turtle goes 80 to the right, so x is 80. Then it turns to face up and goes 30 up. That changes y, not x, so XCOR is still 80."},
        {"type": "quiz", "ask": "In a trace table for a loop, each row shows the values after one pass of the loop.", "options": ["True", "False"], "answer": 0,
         "explain": "True. A loop runs the same lines again and again, so you write a new row each time round."},
        {"type": "fill", "ask": "Print how far across the turtle is, then how far up it is.",
         "code": ["FD 60", "RT 90", "FD 40", "PRINT [[XCOR]]", "PRINT [[YCOR]]"], "extra": ["HEADING", "FD"],
         "explain": "XCOR is the x value (40 here) and YCOR is the y value (60 here)."},
        task({"type": "code", "title": "Spot the bug: the turtle ends in the wrong place",
              "html": "<p>The turtle should end at <strong>x 100, y 0</strong>, facing <strong>right</strong> (heading 90). The PRINT lines show where it really ends.</p>"
                      "<p>Press ▶ Run and look at the Output panel. Do a dry run to see what goes wrong, then fix the code. Keep the three PRINT lines.</p>",
              "starter": ["FD 100", "RT 90", "PRINT XCOR", "PRINT YCOR", "PRINT HEADING"],
              "trace": ["RT 90", "FD 100"],
              "hint": "The turtle must face right before it moves. Swap the first two lines.",
              "checks": [VALID, {"type": "ends_at", "x": 100, "y": 0, "heading": 90, "label": "Ends at x 100, y 0, facing right", "fail": "The turtle does not end at x 100, y 0 facing right yet. Turn first, then move."},
                         out(["100", "0", "90"], "Prints 100, then 0, then 90", "The Output panel should show 100, 0 and 90. Keep the three PRINT lines at the end.")],
              "solution": ["RT 90", "FD 100", "PRINT XCOR", "PRINT YCOR", "PRINT HEADING"]}),
        task({"type": "code", "title": "Your turn: dry run, then check",
              "html": "<p>Write code that draws three sides of a rectangle: <strong>RT 90</strong>, then <strong>forward 120</strong>, <strong>left 90</strong>, <strong>forward 60</strong>, <strong>left 90</strong>, <strong>forward 120</strong>.</p>"
                      "<p>Before you run it, do a dry run on paper: where will the turtle end, and which way will it face? Then add <code>PRINT XCOR</code>, <code>PRINT YCOR</code> and <code>PRINT HEADING</code> at the end to check your trace table.</p>",
              "starter": ["RT 90", "FD 120"], "trace": ["RT 90", "FD 120", "LT 90", "FD 60", "LT 90", "FD 120"],
              "hint": "After the last FD 120 the turtle faces left (heading 270). It is back above where it started, so x is 0 and y is 60.",
              "checks": [VALID, shape("Draws the three sides", "Your drawing is not the three sides yet. Check the order of the steps."),
                         out(["0", "60", "270"], "Prints XCOR, YCOR and HEADING: 0, 60 and 270", "Add PRINT XCOR, PRINT YCOR and PRINT HEADING at the end, in that order.")],
              "solution": ["RT 90", "FD 120", "LT 90", "FD 60", "LT 90", "FD 120", "PRINT XCOR", "PRINT YCOR", "PRINT HEADING"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 5: debugging
L5 = {
    "id": "debugging",
    "title": "Debugging: Find and Fix Errors",
    "summary": "Tell syntax errors from logic errors, and use a step-by-step way to find and fix both.",
    "steps": [
        {"type": "learn", "title": "Two kinds of error",
         "html": "<p>A mistake in a program is called a <strong>bug</strong>. There are two main kinds.</p><!--term-->"
                 "<p>A <strong>syntax error</strong> breaks the rules of the language, like a spelling mistake or a missing bracket. Logo cannot read the code, so the program stops and the yellow <strong>Fix this</strong> box tells you the line.</p><!--term-->"
                 "<p>A <strong>logic error</strong> is harder to find. The code follows the rules, so it runs, but it does the wrong thing. Logo cannot spot it, because it does not know what you wanted. You have to compare the result with your plan.</p><!--term-->",
         "image": img("logo2-error-types.svg", "Two kinds of error. Syntax error: the code FD100 has no space, so Logo cannot read it and does not run it. The Fix this box says: put a space between FD and 100. Logic error: REPEAT 3 [FD 60 RT 60] runs, but it draws half a hexagon instead of a triangle, because RT 60 should be RT 120."),
         "code": ["REPEAT 3 [FD 60 RT 60]"],
         "after": "<ul><li>Try it. It runs with no yellow box, but it is not a triangle. That is a logic error.</li><li>Now change it to <code>FD60</code> and run it. The yellow box appears. That is a syntax error.</li></ul>",
         "terms": [{"word": "Bug", "say": "A mistake in a program that stops it working the way it should."},
                   {"word": "Syntax error", "say": "A mistake that breaks the rules of the language, so the code cannot run.", "eg": "FD100", "mark": "FD100"},
                   {"word": "Logic error", "say": "A mistake that lets the code run, but makes it do the wrong thing.", "eg": "REPEAT 3 [FD 60 RT 60]", "mark": "RT 60"}],
         "cheat": [{"code": "syntax error", "say": "Breaks the rules (spelling, spaces, brackets). Logo shows the Fix this box."}, {"code": "logic error", "say": "Runs, but does the wrong thing. Compare the result with your plan."}]},
        {"type": "learn", "title": "How to debug",
         "html": "<p>Finding and fixing bugs is called <strong>debugging</strong>. It works best as a cycle:</p><!--term-->"
                 "<ol><li><strong>Run it.</strong></li><li><strong>Spot it.</strong> Is there a yellow box (syntax)? Or is the drawing different from the plan (logic)?</li>"
                 "<li><strong>Find the line.</strong> The yellow box gives the line number. For a logic error, do a dry run or add <code>PRINT</code> lines to see where things go wrong.</li>"
                 "<li><strong>Fix one thing</strong>, then run it again.</li></ol>"
                 "<p>Change one thing at a time. If you change lots of things at once, you will not know which change fixed the bug, or which one made a new bug.</p>",
         "image": img("logo2-debug-cycle.svg", "Debugging is a cycle of four steps: 1, run it. 2, spot it. 3, find the line, using the Fix this box, a trace table or PRINT. 4, fix one thing. Then run it again, and repeat until it works."),
         "code": ["REPEAT 3 [FD 80 RT 90 PRINT HEADING]"],
         "after": "<ul><li>This should be a triangle, but it is not. Try it and look at the Output panel.</li><li>A triangle turns 120 each time, so the headings should be 120, 240 and 0. The PRINT lines show 90, 180 and 270. Now you know the bug is the turn.</li></ul>",
         "terms": [{"word": "Debugging", "say": "Finding and fixing the bugs in a program, one at a time.", "eg": "PRINT HEADING ; check the turn", "mark": "PRINT HEADING"}],
         "cheat": [{"code": "PRINT HEADING", "say": "Debugging trick: print a value to see where a program goes wrong."}],
         "remember": ["A <strong>syntax error</strong> breaks the rules. The code does not run, and the Fix this box shows the line.", "A <strong>logic error</strong> runs, but does the wrong thing. Compare the result with your plan.",
                      "<strong>Debugging</strong>: run it, spot it, find the line, fix one thing, run it again."]},
        {"type": "quiz", "ask": "Which of these is a syntax error?", "options": ["FD100 with no space", "RT 60 in a triangle, which should be RT 120", "A square that is too big", "REPEAT 5 for a square"], "answer": 0,
         "explain": "FD100 breaks the rules of Logo (it needs a space), so Logo cannot read it. The others run, but do the wrong thing, so they are logic errors."},
        {"type": "quiz", "ask": "What is a logic error?", "options": ["The code runs, but does the wrong thing", "The code cannot run because of a spelling mistake", "The computer is broken", "The code has too many lines"], "answer": 0,
         "explain": "With a logic error the code follows the rules, so it runs. But the steps are wrong, so the result is not what was planned."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["REPEAT 3 [FD 80 RT 60]"],
         "options": ["Half of a hexagon, not a triangle", "A triangle", "A square", "Nothing: Logo shows a Fix this box"], "answer": 0,
         "explain": "The code runs, because it follows the rules. But a turn of 60 is the turn for a hexagon, so 3 sides give half a hexagon. This is a logic error."},
        {"type": "quiz", "ask": "Logo always shows the yellow Fix this box when a program has a logic error.", "options": ["True", "False"], "answer": 1,
         "explain": "False. Logo cannot know what you wanted, so it cannot see a logic error. You find logic errors by comparing the result with your plan."},
        {"type": "fill", "ask": "Fix the two syntax errors. Choose the words that are spelled the right way.",
         "code": ["[[FORWARD]] 50", "[[RIGHT]] 90", "FD 50"], "extra": ["FORWRD", "RIHGT"],
         "explain": "Logo only knows words that are spelled exactly right: FORWARD and RIGHT (or FD and RT)."},
        {"type": "code", "title": "Spot the bugs: one syntax, one logic",
         "html": "<p>This code should draw a triangle with sides of 100. It has <strong>two</strong> bugs: one syntax error and one logic error.</p>"
                 "<p>Press ▶ Run and fix the syntax error first (read the yellow box). Then run it again and fix the logic error.</p>",
         "starter": ["; A triangle with sides of 100", "REPEAT 3 [FD 100 RT 60"], "trace": ["REPEAT 3 [FD 100 RT 120]"], "outline": "off",
         "hint": "The [ has no ] to close it. And a triangle turns 120 at each corner, not 60.",
         "checks": [VALID, shape("Draws a triangle with sides of 100", "Your drawing is not the triangle yet. Check the turn at each corner.")],
         "solution": ["; A triangle with sides of 100", "REPEAT 3 [FD 100 RT 120]"]},
        task({"type": "code", "title": "Your turn: debug a house on your own",
              "html": "<p>This code should draw a <strong>green</strong> house: a square of 80 with a triangle roof on top. It has <strong>three</strong> bugs.</p>"
                      "<p>Use the debugging cycle: run it, spot it, find the line, fix one thing, and run it again. Keep going until the house is right.</p>",
              "starter": ["SETPC gren", "REPEAT 4 [FD 80 RT 90]", "FD 80 RT 30", "REPEAT 3 [FD 80 RT 60]", "LT 30 BK 8"],
              "trace": ["SETPC green", "REPEAT 4 [FD 80 RT 90]", "FD 80 RT 30", "REPEAT 3 [FD 80 RT 120]", "LT 30 BK 80"],
              "hint": "Bug 1: the colour name is spelled wrong. Bug 2: the roof is a triangle, so it turns 120. Bug 3: the turtle should go back 80, all the way down the wall.",
              "checks": [VALID, colour("green", "Draws in green", "The house should be green. Check the spelling of the colour."),
                         shape("Draws the house: a square of 80 with a triangle roof", "Your drawing is not the house yet. Check the roof's turn."),
                         {"type": "ends_at", "x": 0, "y": 0, "label": "Ends back where it started", "fail": "The turtle should end back at the start, at the bottom of the wall. Check the number in the last BK."}],
              "solution": ["SETPC green", "REPEAT 4 [FD 80 RT 90]", "FD 80 RT 30", "REPEAT 3 [FD 80 RT 120]", "LT 30 BK 80"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 6: quiz and Robot project
RECT = ["TO RECT :w :h", "  REPEAT 2 [FD :h RT 90 FD :w RT 90]", "END"]
HEAD = ["TO HEAD", "  PU SETXY -30 40 PD", "  RECT 60 60", "END"]
BODY = ["TO BODY", "  PU SETXY -50 -80 PD", "  RECT 100 120", "END"]
ARMS = ["TO ARMS", "  PU SETXY -70 -40 PD", "  RECT 20 70", "  PU SETXY 50 -40 PD", "  RECT 20 70", "END"]
LEGS = ["TO LEGS", "  PU SETXY -40 -150 PD", "  RECT 30 70", "  PU SETXY 10 -150 PD", "  RECT 30 70", "END"]
ROBOT = ["TO ROBOT", "  BODY", "  HEAD", "  ARMS", "  LEGS", "END"]
PART1 = RECT + HEAD + BODY + ["BODY", "HEAD"]
PART2 = RECT + HEAD + BODY + ARMS + LEGS + ROBOT + ["ROBOT"]
L6 = {
    "id": "section-1-quiz-and-project",
    "title": "Section 1 Quiz and Project: Robot",
    "summary": "Check what you know about algorithms, decomposition, flowcharts, tracing and debugging. Then plan a robot and draw it with one procedure for each part.",
    "steps": [
        {"type": "quiz", "ask": "Which word means breaking a big problem into smaller parts?", "options": ["Decomposition", "Sequence", "Debugging", "Pseudocode"], "answer": 0,
         "explain": "Decomposition breaks a problem into sub-problems. Sequence is the order of steps, debugging is fixing bugs, and pseudocode is a way of writing algorithms."},
        {"type": "quiz", "ask": "In a flowchart, what shape is a process, such as FD 100?", "options": ["A rectangle", "A diamond", "A rounded box", "A circle"], "answer": 0,
         "explain": "A process (something to do) is a rectangle. A diamond is a decision, and a rounded box is START or STOP."},
        {"type": "quiz", "ask": "The turtle starts at x 0, y 0, facing up. It runs RT 90, FD 70, RT 90, FD 20. What is YCOR now?", "options": ["-20", "20", "70", "0"], "answer": 0,
         "explain": "RT 90 faces right and FD 70 moves to x 70. The second RT 90 faces down (heading 180), so FD 20 moves down to y -20."},
        {"type": "quiz", "ask": "A program draws a square with 5 sides drawn on top of each other. It runs with no yellow box. What kind of error is this?", "options": ["A logic error", "A syntax error", "No error", "A spelling mistake"], "answer": 0,
         "explain": "The code runs, so it is not a syntax error. But it does the wrong thing (REPEAT 5 instead of 4), so it is a logic error."},
        {"type": "quiz", "ask": "Which pseudocode line means the same as the Logo line FD 100?", "options": ["CALL Forward(100)", "OUTPUT 100", "Forward ← 100", "IF Forward = 100"], "answer": 0,
         "explain": "In our pseudocode the turtle commands are procedures, and CALL runs a procedure. So FD 100 is CALL Forward(100)."},
        {"type": "quiz", "ask": "Pseudocode can be run by the computer, just like Logo.", "options": ["True", "False"], "answer": 1,
         "explain": "False. Pseudocode is for people: it helps you plan. Only real code, like Logo, can run."},
        {"type": "learn", "title": "Project: plan the robot",
         "html": "<p>Time to put it all together! You will draw a robot with <strong>one procedure for each part</strong>.</p>"
                 "<p><strong>Step 1: decompose.</strong> The robot has a head, a body, two arms and two legs. Every part is a rectangle, so one helper procedure, <code>RECT :w :h</code>, can draw them all. It draws a rectangle <code>:w</code> wide and <code>:h</code> tall, starting at its bottom-left corner.</p>"
                 "<p><strong>Step 2: plan.</strong> The picture is the plan. Each red dot is where a part starts (its bottom-left corner), and the table gives each part's size.</p>"
                 "<div class=\"pc-trace-wrap\"><table class=\"pc-trace\"><thead><tr><th>Part</th><th>Starts at</th><th>Size (w h)</th></tr></thead><tbody>"
                 "<tr><td>BODY</td><td>-50 -80</td><td>100 120</td></tr><tr><td>HEAD</td><td>-30 40</td><td>60 60</td></tr>"
                 "<tr><td>ARMS</td><td>-70 -40 and 50 -40</td><td>20 70</td></tr><tr><td>LEGS</td><td>-40 -150 and 10 -150</td><td>30 70</td></tr></tbody></table></div>"
                 "<p><strong>Step 3: code and test one part at a time.</strong> Each part lifts the pen, jumps to its start with <code>SETXY</code>, puts the pen down, then uses <code>RECT</code>.</p>",
         "image": img("logo2-robot-plan.svg", "The robot plan. The body is 100 wide and 120 tall, with its bottom-left corner at -50 -80. The head is 60 by 60 at -30 40. The arms are 20 by 70, at -70 -40 and at 50 -40. The legs are 30 by 70, at -40 -150 and at 10 -150. Every part is drawn with RECT :w :h."),
         "code": RECT + ["RECT 100 120"],
         "after": "<ul><li>Try it. <code>RECT 100 120</code> draws the body's shape at the turtle's start.</li></ul>",
         "cheat": [{"code": "TO RECT :w :h\n  REPEAT 2 [FD :h RT 90 FD :w RT 90]\nEND", "say": "A helper procedure: a rectangle :w wide and :h tall, from its bottom-left corner."},
                   {"code": "PU SETXY -50 -80 PD", "say": "Jump to a part's start without drawing a line."}]},
        {"type": "fill", "ask": "Finish RECT so it draws a rectangle :w wide and :h tall. Then use it to draw the body's shape: 100 wide and 120 tall.",
         "code": ["TO RECT :w :h", "  REPEAT 2 [FD :[[h]] RT 90 FD :[[w]] RT 90]", "END", "RECT [[100]] [[120]]"], "extra": ["size", "60"],
         "explain": "The turtle faces up, so the first FD goes up by the height :h, and after RT 90 the next FD goes across by the width :w. RECT 100 120 gives w = 100 and h = 120, in the same order as the TO line."},
        task({"type": "code", "project": True, "title": "Project part 1: the head and the body",
              "html": "<p><code>RECT</code> is done for you. Use the plan to write two part procedures:</p>"
                      "<ul><li><code>HEAD</code>: jump to <strong>-30 40</strong>, then draw <code>RECT 60 60</code>.</li><li><code>BODY</code>: jump to <strong>-50 -80</strong>, then draw <code>RECT 100 120</code>.</li></ul>"
                      "<p>Then run <code>BODY</code> and <code>HEAD</code> on the last lines to test them. The dotted lines show where they go.</p>",
              "starter": RECT + ["; Write TO HEAD here", "", "; Write TO BODY here", ""], "trace": PART1,
              "hint": "TO HEAD, then PU SETXY -30 40 PD, then RECT 60 60, then END. BODY is the same with -50 -80 and RECT 100 120.",
              "checks": [VALID, proc("HEAD", "Has a HEAD procedure that is used", "Write TO HEAD ... END, and run HEAD on a line of its own.", used=1),
                         proc("BODY", "Has a BODY procedure that is used", "Write TO BODY ... END, and run BODY on a line of its own.", used=1),
                         shape("Draws the head and body in the right places", "Your drawing is not the head and body from the plan yet. Check the SETXY numbers and the sizes.")],
              "solution": PART1}, outline="on"),
        task({"type": "code", "project": True, "title": "Project part 2: the whole robot",
              "html": "<p>Your <code>HEAD</code> and <code>BODY</code> are here. Now finish the robot:</p>"
                      "<ol><li>Write <code>ARMS</code>: two <code>RECT 20 70</code>, at <strong>-70 -40</strong> and at <strong>50 -40</strong>.</li>"
                      "<li>Write <code>LEGS</code>: two <code>RECT 30 70</code>, at <strong>-40 -150</strong> and at <strong>10 -150</strong>.</li>"
                      "<li>Write the main procedure <code>ROBOT</code>, which runs <code>BODY</code>, <code>HEAD</code>, <code>ARMS</code> and <code>LEGS</code>.</li>"
                      "<li>Run <code>ROBOT</code> on the last line, instead of BODY and HEAD.</li></ol>"
                      "<p>Test each new part as soon as you write it. If something goes wrong, use the debugging cycle.</p>",
              "starter": PART1, "trace": PART2,
              "hint": "TO ARMS has two pairs of lines: PU SETXY -70 -40 PD then RECT 20 70, and PU SETXY 50 -40 PD then RECT 20 70. LEGS is the same idea. The last line is ROBOT.",
              "checks": [VALID, proc("ARMS", "Has an ARMS procedure", "Write TO ARMS ... END with both arms in it.", used=1), proc("LEGS", "Has a LEGS procedure", "Write TO LEGS ... END with both legs in it.", used=1),
                         proc("ROBOT", "Has a main procedure ROBOT that is used", "Write TO ROBOT with the four parts inside, and run ROBOT on the last line.", used=1),
                         shape("Draws the whole robot from the plan", "Your drawing is not the robot from the plan yet. Press Show outline and check each part.")],
              "solution": PART2}, outline="on"),
        {"type": "learn", "title": "Well done, programmer!",
         "html": "<p>You planned a program before you wrote it, just like a real programmer:</p>"
                 "<ul><li>You used an <strong>algorithm</strong> and a <strong>plan</strong>.</li><li>You used <strong>decomposition</strong>: one procedure for each part, and a main procedure to join them.</li>"
                 "<li>You tested each part, and used <strong>debugging</strong> when something went wrong.</li></ul>"
                 "<p>Want more? Give the robot eyes, a mouth or an aerial. Plan each new part first, then add it as a new procedure. In Section 2 you will make procedures that give back answers, and print them in the Output panel.</p>"},
    ],
}

data = {"lessons": [L1, L2, L3, L4, L5, L6]}
(ROOT / "section-1.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote section-1.json:", sum(len(l["steps"]) for l in data["lessons"]), "steps")
