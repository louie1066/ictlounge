# Source of content/logo-course-2/notes-1.json. Edit the JSON directly for small changes.
"""Writes content/logo-course-2/notes-1.json: the Section 1 notes page of Logo Intermediate (Plan Before You Draw).
One concept per lesson: what it is, key words, step by step, diagrams, a worked example (Try it), common mistakes and practice
tasks (Easy, Medium, Challenge) with starter code and a hidden solution. Reading level about 11 to 12 years."""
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


notes = {
    "title": "Section 1 Notes: Plan Before You Draw",
    "summary": "Detailed notes for Section 1 of Logo Intermediate: algorithms and sequence, pseudocode, decomposition, flowcharts, dry runs with trace tables, PRINT, and syntax and logic errors, with diagrams, worked examples, common mistakes and practice tasks.",
    "concepts": [
        {
            "id": "algorithms", "lesson": "algorithms", "title": "Algorithms and sequence",
            "intro": "<p>An algorithm is the plan for a program: the steps that solve a problem, in the right order. You can write the same algorithm in English, in pseudocode or in Logo. Only the Logo can run, but planning in English or pseudocode first helps you get the steps right.</p>",
            "terms": [{"term": "An algorithm", "say": "is a set of steps, in order, that solves a problem or does a job."},
                      {"term": "Sequence", "say": "means the steps run one after another, in the order they are written."},
                      {"term": "Pseudocode", "say": "is a way of writing an algorithm that looks like code but is meant for people. It cannot run."}],
            "steps": ["Write down what the program must do, for example <em>draw a staircase with two steps</em>.",
                      "Break it into exact steps, with numbers: <em>forward 50, turn right 90</em> and so on.",
                      "Check the order. Swapping two steps can change the whole drawing.",
                      "Write one line of Logo for each step, in the same order, then run it and compare it with your plan."],
            "images": [img("logo2-algorithm-vs-code.svg", "One algorithm written two ways: numbered steps in English, and REPEAT 4 [FD 100 RT 90] in Logo. Both draw the same square."),
                       img("logo2-order-matters.svg", "Order A, FD 100, RT 90, FD 60, draws an L shape. Order B has the same steps in a different order, RT 90, FD 100, FD 60, and draws one straight line."),
                       img("logo2-three-ways.svg", "A triangle algorithm in English, in Cambridge pseudocode with FOR, CALL Forward(100), CALL Right(120) and NEXT, and in Logo as REPEAT 3 [FD 100 RT 120].")],
            "example": {"title": "an algorithm for a zigzag", "intro": "<p>Algorithm: turn right 45, then three times: forward 40, turn left 90, forward 40, turn right 90.</p>",
                        "code": ["RT 45", "REPEAT 3 [FD 40 LT 90 FD 40 RT 90]"],
                        "explain": ["Each step of the algorithm becomes one command, in the same order.", "The three repeats become one REPEAT 3.",
                                    "Try moving <code>RT 45</code> to the end. The zigzag now points straight up the screen, because the first turn happens too late."]},
            "mistakes": [{"wrong": "Draw a square", "why": "This is not an algorithm the turtle can follow. It does not say how far to go or how much to turn.", "right": "Forward 100, turn right 90, four times"},
                         {"wrong": "RT 90\nFD 100\nFD 60", "why": "The steps are right but the order is wrong, so the turtle draws one long line, not an L shape.", "right": "FD 100\nRT 90\nFD 60"},
                         {"wrong": "Forward(100)", "why": "In Cambridge pseudocode a procedure is run with CALL.", "right": "CALL Forward(100)"}],
            "practice": [
                {"level": "Easy", "title": "A capital L", "task": "<p>Algorithm: forward 120, turn right 90, forward 60. Write it in Logo.</p>",
                 "starter": ["; forward 120, turn right 90, forward 60"], "solution": ["FD 120", "RT 90", "FD 60"],
                 "explain": pts("One line of Logo for each step.", "The turn comes between the two lines.")},
                {"level": "Medium", "title": "A T shape", "task": "<p>Algorithm: forward 100, turn left 90, forward 50, back 100. Predict the shape first, then write it and run it.</p>",
                 "starter": ["FD 100"], "solution": ["FD 100", "LT 90", "FD 50", "BK 100"],
                 "explain": pts("After LT 90 the turtle faces left.", "BK 100 goes back past the top of the line, so the top bar is 100 long: a T shape.")},
                {"level": "Challenge", "title": "Write the algorithm yourself", "task": "<p>Write an algorithm in English for a rectangle 120 wide and 60 tall. Then write it in Logo with one REPEAT. Check that the turtle ends where it started.</p>",
                 "starter": ["; Plan: ...", ""], "solution": ["; Plan: twice: forward 60, right 90, forward 120, right 90", "REPEAT 2 [FD 60 RT 90 FD 120 RT 90]"],
                 "explain": pts("A rectangle is two of the same pair of sides, so REPEAT 2 works.", "Each pass has two lines and two turns.")}]
        },
        {
            "id": "decomposition", "lesson": "decomposition", "title": "Decomposition and procedures",
            "intro": "<p>Decomposition means breaking a big problem into smaller parts. Each part is a sub-problem that you can plan, code and test on its own. In Logo, each part becomes a procedure, and a main procedure runs the parts in order.</p>",
            "terms": [{"term": "Decomposition", "say": "is breaking a big problem into smaller parts that are easier to solve."},
                      {"term": "A sub-problem", "say": "is one of the smaller parts. It can be solved on its own."},
                      {"term": "A main procedure", "say": "puts the parts together by running their procedures in order."}],
            "steps": ["Look at the whole picture and name its parts: a house is WALLS and ROOF.",
                      "Write one procedure for each part, with <code>TO</code> and <code>END</code>.",
                      "Test each part on its own before you go on.",
                      "Write a main procedure that runs the parts in order, then run the main procedure."],
            "images": [img("logo2-decomposition-tree.svg", "A ROBOT broken into four parts: HEAD, BODY, ARMS and LEGS."),
                       img("logo2-parts-to-procedures.svg", "WALLS draws a square and ROOF draws a triangle. The main procedure HOUSE runs WALLS, then ROOF, to draw a house.")],
            "example": {"title": "a tree from two parts", "intro": "<p>A tree is a trunk and a triangle of leaves on top.</p>",
                        "code": ["TO TRUNK", "  FD 60", "END", "TO LEAVES", "  RT 90", "  REPEAT 3 [FD 30 LT 120]", "  LT 90", "END", "TO TREE", "  TRUNK", "  LEAVES", "END", "TREE"],
                        "explain": ["TRUNK leaves the turtle at the top of the trunk, ready for the leaves.", "LEAVES starts and ends facing up, so it can be used again anywhere.",
                                    "TREE is the main procedure: it only runs the parts."]},
            "mistakes": [{"wrong": "TO HOUSE\n  WALL\n  ROOF\nEND", "why": "The procedure is called WALLS. A main procedure must use each part's exact name, or Logo does not know it.", "right": "TO HOUSE\n  WALLS\n  ROOF\nEND"},
                         {"wrong": "TO ROOF\n  REPEAT 3 [FD 80 RT 120]", "why": "A procedure needs END on its own line at the end.", "right": "TO ROOF\n  REPEAT 3 [FD 80 RT 120]\nEND"},
                         {"wrong": "One long list of 40 commands", "why": "It works, but it is hard to read, test and fix. Break it into parts.", "right": "TO HOUSE\n  WALLS\n  ROOF\nEND"}],
            "practice": [
                {"level": "Easy", "title": "A lollipop", "task": "<p>Write <code>STICK</code> (FD 80) and <code>SWEET</code> (REPEAT 36 [FD 8 RT 10]). Then write <code>LOLLY</code>, which runs STICK then SWEET, and run it.</p>",
                 "starter": ["TO STICK", "  FD 80", "END"], "solution": ["TO STICK", "  FD 80", "END", "TO SWEET", "  REPEAT 36 [FD 8 RT 10]", "END", "TO LOLLY", "  STICK", "  SWEET", "END", "LOLLY"],
                 "explain": pts("STICK leaves the turtle at the top of the stick.", "LOLLY is the main procedure.")},
                {"level": "Medium", "title": "Two trees", "task": "<p>Use the TREE procedure from the worked example twice, with <code>PU SETXY -80 0 PD</code> before the first and <code>PU SETXY 60 0 PD</code> before the second.</p>",
                 "starter": ["TO TRUNK", "  FD 60", "END", "TO LEAVES", "  RT 90", "  REPEAT 3 [FD 30 LT 120]", "  LT 90", "END", "TO TREE", "  TRUNK", "  LEAVES", "END"],
                 "solution": ["TO TRUNK", "  FD 60", "END", "TO LEAVES", "  RT 90", "  REPEAT 3 [FD 30 LT 120]", "  LT 90", "END", "TO TREE", "  TRUNK", "  LEAVES", "END", "PU SETXY -80 0 PD", "TREE", "PU SETXY 60 0 PD", "TREE"],
                 "explain": pts("A part written once can be used as many times as you like.", "SETXY moves the turtle to where the next tree starts.")},
                {"level": "Challenge", "title": "Decompose a car", "task": "<p>Plan a car as BODY (a rectangle) and WHEELS (two circles). Write each part as a procedure, then a main procedure CAR.</p>",
                 "starter": ["; Plan: CAR = BODY + WHEELS", ""],
                 "solution": ["TO BODY", "  RT 90", "  REPEAT 2 [FD 160 LT 90 FD 50 LT 90]", "  LT 90", "END", "TO WHEELS", "  PU SETXY 40 -20 PD", "  REPEAT 36 [FD 4 RT 10]", "  PU SETXY 120 -20 PD", "  REPEAT 36 [FD 4 RT 10]", "END", "TO CAR", "  BODY", "  WHEELS", "END", "CAR"],
                 "explain": pts("Each part has its own procedure.", "WHEELS uses SETXY so each wheel starts in its own place.")}]
        },
        {
            "id": "flowcharts", "lesson": "flowcharts", "title": "Flowcharts",
            "intro": "<p>A flowchart is a picture of an algorithm. The shape of each box tells you what kind of step it is, and arrows show the order. A loop is an arrow that goes back up. A decision is a diamond with a Yes and a No way out.</p>",
            "terms": [{"term": "A flowchart", "say": "is a picture of an algorithm made of boxes and arrows."},
                      {"term": "A process", "say": "is a step that does something. It goes in a rectangle."},
                      {"term": "A decision", "say": "is a step that asks a Yes or No question. It goes in a diamond."},
                      {"term": "A loop", "say": "is part of an algorithm that runs again and again."}],
            "steps": ["Start with a rounded START box and end with a rounded STOP box.",
                      "Put each thing to do in a rectangle, joined by arrows in order.",
                      "For a question, use a diamond with two arrows out, marked Yes and No.",
                      "For a loop, use a counter and a decision, with the No arrow going back up.",
                      "To turn the flowchart into Logo: a counted loop becomes <code>REPEAT</code>, and a decision becomes <code>IF</code> or <code>IFELSE</code>."],
            "images": [img("logo2-flowchart-symbols.svg", "The flowchart symbols: rounded box for START and STOP, rectangle for a process, slanted box for input or output, diamond for a decision, arrow for a flow line."),
                       img("logo2-flowchart-square.svg", "A flowchart for a square with a counter. Count = 4? No goes back to the forward step. Yes goes to STOP."),
                       img("logo2-flowchart-decision.svg", "A decision: Size > 50? Yes, pen red. No, pen blue. Then FD Size. In Logo: IFELSE :size > 50 [SETPC red] [SETPC blue].")],
            "example": {"title": "a flowchart with a loop and a decision", "intro": "<p>Flowchart: set Size to 40. Then six times: if Size > 60 the pen is red, otherwise blue; draw a side of length Size; turn right 60; add 10 to Size.</p>",
                        "code": ["MAKE \"size 40", "REPEAT 6 [", "  IFELSE :size > 60 [SETPC red] [SETPC blue]", "  FD :size RT 60", "  MAKE \"size :size + 10", "]"],
                        "explain": ["The loop in the flowchart becomes REPEAT 6.", "The decision becomes IFELSE, inside the loop, so it is asked on every pass.",
                                    "The first sides are blue. Once Size is more than 60, the sides are red."]},
            "mistakes": [{"wrong": "A decision in a rectangle", "why": "A rectangle is a process. A question with two ways out must be a diamond.", "right": "A decision in a diamond"},
                         {"wrong": "IFELSE :size > 50 [SETPC red]", "why": "IFELSE needs two lists: one for Yes and one for No. With only a Yes list, use IF.", "right": "IFELSE :size > 50 [SETPC red] [SETPC blue]"},
                         {"wrong": "A loop with no decision", "why": "With no question, the arrow back up never stops. A loop needs a decision that can lead to STOP.", "right": "Count = 4? Yes: STOP"}],
            "practice": [
                {"level": "Easy", "title": "An octagon from a flowchart", "task": "<p>Flowchart: Count ← 0. Then: forward 50, right 45, Count ← Count + 1, until Count = 8. Write it as one REPEAT.</p>",
                 "starter": ["REPEAT"], "solution": ["REPEAT 8 [FD 50 RT 45]"], "explain": pts("Count = 8 means 8 sides.", "Each turn is 360 / 8 = 45.")},
                {"level": "Medium", "title": "Big or small?", "task": "<p>Flowchart: Size ← 70. Is Size > 60? Yes: draw a square of side Size. No: draw a triangle of side Size.</p>",
                 "starter": ["MAKE \"size 70"], "solution": ["MAKE \"size 70", "IFELSE :size > 60 [REPEAT 4 [FD :size RT 90]] [REPEAT 3 [FD :size RT 120]]"],
                 "explain": pts("The Yes list draws the square.", "Change 70 to 40 to see the No way.")},
                {"level": "Challenge", "title": "Draw your own flowchart", "task": "<p>Draw a flowchart on paper for a staircase of 5 steps, each 20 across and 20 up, using a counter. Then write the Logo.</p>",
                 "starter": ["; Draw the flowchart first", ""], "solution": ["REPEAT 5 [FD 20 RT 90 FD 20 LT 90]"],
                 "explain": pts("Each pass of the loop is one step: up, then across.", "The decision is Count = 5?")}]
        },
        {
            "id": "tracing", "lesson": "tracing", "title": "Dry runs, trace tables and PRINT",
            "intro": "<p>A dry run means following a program on paper, one line at a time. You write the values in a trace table: one column for each value and one row for each line (or each pass of a loop). Then you check your answers with PRINT.</p>",
            "terms": [{"term": "A dry run", "say": "is following a program on paper, line by line, without running it."},
                      {"term": "A trace table", "say": "records the values after each line or each pass of a loop."},
                      {"term": "PRINT", "say": "shows a value in the Output panel under the drawing."}],
            "steps": ["Draw a table with columns <strong>Line</strong>, <strong>x</strong>, <strong>y</strong> and <strong>heading</strong>.",
                      "Write the start row: x 0, y 0, heading 0 (facing up).",
                      "For each line, work out what changes. FD and BK change x or y. RT and LT change the heading.",
                      "Write a new row after every line. Copy the values that do not change.",
                      "Add <code>PRINT XCOR</code>, <code>PRINT YCOR</code> and <code>PRINT HEADING</code> at the end, run the code and compare."],
            "images": [img("logo2-trace-table.svg", "A trace table for FD 100, RT 90, FD 50, LT 90, with x, y and heading after each line. It ends at x 50, y 100, heading 0."),
                       img("logo2-output-panel.svg", "PRINT XCOR, PRINT YCOR and PRINT HEADING show 50, 100 and 90 in the Output panel under the drawing.")],
            "example": {"title": "trace a path, then check it", "intro": "<p>Do a dry run first. Where will the turtle end?</p>",
                        "code": ["RT 90", "FD 60", "LT 90", "FD 40", "RT 90", "FD 20", "PRINT XCOR", "PRINT YCOR", "PRINT HEADING"],
                        "explain": ["After FD 60 facing right: x 60, y 0.", "After LT 90 and FD 40: x 60, y 40.", "After RT 90 and FD 20: x 80, y 40, heading 90. The Output panel shows 80, 40 and 90."]},
            "mistakes": [{"wrong": "FD 50 changes x", "why": "It depends on the heading. Facing up (0), FD changes y. Facing right (90), FD changes x.", "right": "Check the heading before each FD"},
                         {"wrong": "LT 90 from heading 0 gives -90", "why": "Headings go from 0 to 359. Turning left 90 from 0 gives 270.", "right": "heading 270"},
                         {"wrong": "PRINT XCOR at the top", "why": "PRINT shows the value at the moment it runs. At the top, the turtle has not moved yet.", "right": "Put PRINT after the moves"}],
            "practice": [
                {"level": "Easy", "title": "Where does it end?", "task": "<p>Do a dry run of <code>FD 80 RT 90 FD 30</code>. Then add PRINT lines to check x and y.</p>",
                 "starter": ["FD 80", "RT 90", "FD 30"], "solution": ["FD 80", "RT 90", "FD 30", "PRINT XCOR", "PRINT YCOR"],
                 "explain": pts("x is 30 and y is 80.")},
                {"level": "Medium", "title": "Trace a loop", "task": "<p>Make a trace table with one row per pass for <code>REPEAT 3 [FD 40 RT 90]</code>. Then add <code>PRINT HEADING</code> inside the loop to check the headings.</p>",
                 "starter": ["REPEAT 3 [FD 40 RT 90]"], "solution": ["REPEAT 3 [FD 40 RT 90 PRINT HEADING]"],
                 "explain": pts("The headings are 90, 180 and 270.", "After 3 passes the turtle is at x 40, y 0.")},
                {"level": "Challenge", "title": "Backwards and left", "task": "<p>Trace <code>LT 90 BK 50 RT 180 FD 20</code>. Which way does the turtle face at the end, and where is it? Check with PRINT.</p>",
                 "starter": ["LT 90", "BK 50", "RT 180", "FD 20"], "solution": ["LT 90", "BK 50", "RT 180", "FD 20", "PRINT XCOR", "PRINT YCOR", "PRINT HEADING"],
                 "explain": pts("LT 90 faces left (270). BK 50 moves right, to x 50.", "RT 180 faces right (90). FD 20 moves to x 70.")}]
        },
        {
            "id": "debugging", "lesson": "debugging", "title": "Syntax errors, logic errors and debugging",
            "intro": "<p>A bug is a mistake in a program. A syntax error breaks the rules, so the code cannot run, and Logo shows the Fix this box with the line number. A logic error lets the code run, but it does the wrong thing, so you must compare the result with your plan to find it.</p>",
            "terms": [{"term": "A bug", "say": "is a mistake that stops a program working the way it should."},
                      {"term": "A syntax error", "say": "breaks the rules of the language (spelling, spaces or brackets), so the code cannot run."},
                      {"term": "A logic error", "say": "lets the code run, but makes it do the wrong thing."},
                      {"term": "Debugging", "say": "is finding and fixing bugs, one at a time."}],
            "steps": ["<strong>Run it.</strong>", "<strong>Spot it:</strong> a yellow Fix this box means a syntax error. A wrong drawing means a logic error.",
                      "<strong>Find the line:</strong> the Fix this box gives it. For a logic error, do a dry run or add PRINT lines.",
                      "<strong>Fix one thing</strong>, then run it again. Repeat until it works."],
            "images": [img("logo2-error-types.svg", "A syntax error, FD100, does not run, and the Fix this box explains it. A logic error, REPEAT 3 [FD 60 RT 60], runs but draws half a hexagon instead of a triangle."),
                       img("logo2-debug-cycle.svg", "The debugging cycle: run it, spot it, find the line, fix one thing, then run it again.")],
            "example": {"title": "finding a logic error with PRINT", "intro": "<p>This should be a pentagon (5 sides), but the turtle does not get back to the start.</p>",
                        "code": ["REPEAT 5 [FD 70 RT 60 PRINT HEADING]"],
                        "explain": ["The PRINT lines show 60, 120, 180, 240 and 300.", "After 5 turns a closed shape should face up again (0 or 360), so each turn is wrong.",
                                    "A pentagon turns 360 / 5 = 72. Change RT 60 to RT 72 and the headings end at 0."]},
            "mistakes": [{"wrong": "REPEAT 4 [FD 50 RT 90", "why": "The [ has no ] to close it. This is a syntax error, and the Fix this box points to the line.", "right": "REPEAT 4 [FD 50 RT 90]"},
                         {"wrong": "SETPC gren", "why": "Logo does not know the colour gren. This is a spelling (syntax) error.", "right": "SETPC green"},
                         {"wrong": "Changing five things at once", "why": "If it then works, or breaks in a new way, you do not know which change did it.", "right": "Fix one thing, then run it again"}],
            "practice": [
                {"level": "Easy", "title": "Fix the syntax errors", "task": "<p>Run this code, read the Fix this box, and fix each mistake in turn until it draws a square.</p>",
                 "starter": ["REPAET 4 [FD 80 RT90]"], "solution": ["REPEAT 4 [FD 80 RT 90]"],
                 "explain": pts("REPAET is spelled wrong.", "RT90 needs a space.")},
                {"level": "Medium", "title": "Fix the logic error", "task": "<p>This should draw a hexagon, but it does not close. Use PRINT HEADING to find the bug, then fix it.</p>",
                 "starter": ["REPEAT 6 [FD 50 RT 50]"], "solution": ["REPEAT 6 [FD 50 RT 60]"],
                 "explain": pts("A hexagon turns 360 / 6 = 60 at each corner.")},
                {"level": "Challenge", "title": "Three bugs", "task": "<p>This should be a blue star with 5 points, ending back at the start. Find and fix all three bugs.</p>",
                 "starter": ["SETPC bleu", "REPEAT 5 [FD 100 RT 72", "HOME"], "solution": ["SETPC blue", "REPEAT 5 [FD 100 RT 144]"],
                 "explain": pts("bleu is not a colour name (syntax).", "The [ is not closed (syntax).", "A five-point star turns 144, not 72 (logic). With 144 the turtle ends back at the start, so HOME is not needed.")}]
        },
    ],
}

(ROOT / "notes-1.json").write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-1.json:", len(notes["concepts"]), "concepts")
