# Source of content/logo-course-2/notes-2.json. Edit the JSON directly for small changes.
"""Writes content/logo-course-2/notes-2.json: the Section 2 notes page of Logo Intermediate (Functions That Give Answers).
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


DOUBLE = ["TO DOUBLE :n", "  OUTPUT :n * 2", "END"]

notes = {
    "title": "Section 2 Notes: Functions That Give Answers",
    "summary": "Detailed notes for Section 2 of Logo Intermediate: PRINT, SE, TYPE and SHOW, functions and OUTPUT, using functions inside commands, local and global variables, and useful shape functions with test cases, with diagrams, worked examples, common mistakes and practice tasks.",
    "concepts": [
        {
            "id": "print-output", "lesson": "print-and-show", "title": "PRINT, SE, TYPE and SHOW",
            "intro": "<p>A program can show results as text. In Logo the text goes to the Output panel under the drawing. <code>PRINT</code> shows a value and starts a new line. Words in square brackets are text, and a sum without brackets is worked out first. <code>SE</code> joins a label to a value, <code>TYPE</code> stays on the same line, and <code>SHOW</code> keeps the brackets of a list.</p>",
            "terms": [{"term": "Output", "say": "is everything a program shows as text: words and numbers."},
                      {"term": "PRINT", "say": "shows a value in the Output panel, then starts a new line."},
                      {"term": "SE", "say": "is short for sentence. It joins words and numbers into one line."},
                      {"term": "TYPE", "say": "shows a value but stays on the same line."},
                      {"term": "SHOW", "say": "is like PRINT, but it keeps the square brackets of a list."}],
            "steps": ["Decide what you want to show: a message, a number, or a label with a number.",
                      "For a message, put the words in square brackets: <code>PRINT [Hello]</code>. For an answer, leave the brackets off: <code>PRINT 6 * 7</code>.",
                      "For a label and a value, join them with <code>SE</code>: <code>PRINT SE [Side:] :side</code>. Put any sum in brackets: <code>(:side * 4)</code>.",
                      "Run the program and check the Output panel against what you expected."],
            "images": [img("logo2-text-or-sum.svg", "PRINT [Hello, turtle!] shows text. PRINT 2 + 3 shows the answer 5. PRINT [2 + 3] shows the text 2 + 3, because the square brackets make it text."),
                       img("logo2-join-text.svg", "SE joins a label and a value. PRINT SE [Side:] :side shows Side: 40. PRINT SE [Perimeter:] (:side * 4) works out the brackets first and shows Perimeter: 160."),
                       img("logo2-print-type-show.svg", "TYPE [Side: ] then PRINT 40 shows Side: 40 on one line. PRINT [red green] shows red green. SHOW [red green] shows [red green] with the brackets.")],
            "example": {"title": "a square with a labelled perimeter", "intro": "<p>The side is stored in a variable, so the drawing and the facts always match.</p>",
                        "code": ["MAKE \"side 50", "REPEAT 4 [FD :side RT 90]", "PRINT SE [Side:] :side", "PRINT SE [Perimeter:] (:side * 4)"],
                        "explain": ["The turtle draws the square, and then the Output panel shows two lines.", "Change <code>50</code> to <code>80</code> and run it again. Both the drawing and the numbers change, because they all use <code>:side</code>.",
                                    "The perimeter is 4 times the side, so the sum <code>(:side * 4)</code> is in brackets."]},
            "mistakes": [{"wrong": "PRINT [Side:] :side", "why": "PRINT shows one thing. The second value is left over, and Logo shows a mistake. Join the label and the value with SE.", "right": "PRINT SE [Side:] :side"},
                         {"wrong": "PRINT SE [Perimeter:] :side * 4", "why": "Logo joins first, and then tries to multiply the joined line by 4. Put the sum in brackets.", "right": "PRINT SE [Perimeter:] (:side * 4)"},
                         {"wrong": "PRINT [3 * 4]", "why": "Square brackets make the sum into text, so Logo shows 3 * 4 and does not work it out.", "right": "PRINT 3 * 4"}],
            "practice": [
                {"level": "Easy", "title": "A message and a sum", "task": "<p>Print <code>Hello</code> on one line, and then the answer to <code>7 * 8</code> on the next line.</p>",
                 "starter": ["; Two PRINT lines"], "solution": ["PRINT [Hello]", "PRINT 7 * 8"],
                 "explain": pts("The word goes in square brackets, so it is text.", "The sum has no brackets, so Logo shows 56.")},
                {"level": "Medium", "title": "A labelled area", "task": "<p>The width is 12 and the height is 5. Print three lines: <code>Width: 12</code>, <code>Height: 5</code> and <code>Area: 60</code>. Store the numbers in variables.</p>",
                 "starter": ["MAKE \"w 12", "MAKE \"h 5", "; Print the three lines"], "solution": ["MAKE \"w 12", "MAKE \"h 5", "PRINT SE [Width:] :w", "PRINT SE [Height:] :h", "PRINT SE [Area:] (:w * :h)"],
                 "explain": pts("Each line joins a label and a value with SE.", "The area is a sum, so it goes in brackets.")},
                {"level": "Challenge", "title": "A triangle and its facts", "task": "<p>Store the side 70 in <code>:side</code>. Draw a triangle with REPEAT 3. Then print <code>Perimeter: 210</code> and <code>Heading: 0</code>. The heading must come from <code>HEADING</code>, not typed in.</p>",
                 "starter": ["MAKE \"side 70", "; Draw the triangle, then print the two lines"],
                 "solution": ["MAKE \"side 70", "REPEAT 3 [FD :side RT 120]", "PRINT SE [Perimeter:] (:side * 3)", "PRINT SE [Heading:] HEADING"],
                 "explain": pts("A triangle has 3 sides, so the perimeter is 3 times the side.", "After a closed shape the turtle faces up again, so HEADING is 0.")}]
        },
        {
            "id": "functions-output", "lesson": "output", "title": "Functions and OUTPUT",
            "intro": "<p>A command does a job. A function works out an answer and gives it back. A procedure becomes a function when it uses <code>OUTPUT</code>. The answer must go somewhere: <code>PRINT</code> shows it, <code>MAKE</code> stores it, and a command such as <code>FD</code> can use it.</p>",
            "terms": [{"term": "A function", "say": "is a procedure that works out an answer and gives it back."},
                      {"term": "OUTPUT", "say": "gives a value back to the line that used the function, and ends the function."},
                      {"term": "A parameter", "say": "is the name of an input in the TO line, such as :n."},
                      {"term": "An argument", "say": "is the actual value you give a function when you use it, such as 4 in DOUBLE 4."}],
            "steps": ["Decide what the function must work out, and what it needs as inputs.",
                      "Write <code>TO</code>, the name, and one parameter for each input: <code>TO AREA :w :h</code>.",
                      "On the next line, use <code>OUTPUT</code> with the sum: <code>OUTPUT :w * :h</code>. Then write <code>END</code>.",
                      "Use the function with arguments, in the same order as the parameters, and send the answer somewhere: <code>PRINT AREA 3 4</code>."],
            "images": [img("logo2-function-machine.svg", "A function is a machine. The input 4 goes into TO DOUBLE :n, which has the line OUTPUT :n * 2, and the answer 8 comes out."),
                       img("logo2-command-vs-function.svg", "A command such as SQUARE 50 does a job and gives nothing back. A function such as DOUBLE 4 gives back 8, and the answer goes to PRINT, MAKE or another command such as FD."),
                       img("logo2-two-inputs.svg", "In AREA 3 4, the first argument 3 goes into the parameter :w and the second argument 4 goes into :h, so the function gives back 3 times 4, which is 12.")],
            "example": {"title": "a function that squares a number", "intro": "<p>The square of a number is the number times itself.</p>",
                        "code": ["TO SQUARED :n", "  OUTPUT :n * :n", "END", "PRINT SQUARED 7", "PRINT SQUARED 12", "FD SQUARED 9"],
                        "explain": ["The Output panel shows 49 and 144.", "The turtle moves forward 81, because <code>SQUARED 9</code> gives back 81.", "The function does not print or draw anything itself. That is why you can use it in so many places."]},
            "mistakes": [{"wrong": "TO DOUBLE :n\n  MAKE \"answer :n * 2\nEND", "why": "MAKE stores the answer, but it does not give it back, so this is not a function. When you try to use its answer, Logo says that DOUBLE does not give back a value.", "right": "TO DOUBLE :n\n  OUTPUT :n * 2\nEND"},
                         {"wrong": "DOUBLE 4", "why": "The function gives back 8, but nothing uses it. Logo shows a mistake. The answer must go somewhere.", "right": "PRINT DOUBLE 4"},
                         {"wrong": "TO DOUBLE :n\n  OUTPUT :n * 2\n  PRINT [done]\nEND", "why": "OUTPUT ends the function, so the PRINT line never runs.", "right": "TO DOUBLE :n\n  PRINT [working]\n  OUTPUT :n * 2\nEND"}],
            "practice": [
                {"level": "Easy", "title": "Half of a number", "task": "<p>Write a function <code>HALF :n</code> that gives back half of its input. Print <code>HALF 30</code>.</p>",
                 "starter": ["; Write TO HALF :n here"], "solution": ["TO HALF :n", "  OUTPUT :n / 2", "END", "PRINT HALF 30"],
                 "explain": pts("The Output panel shows 15.", "OUTPUT gives the answer back, and PRINT shows it.")},
                {"level": "Medium", "title": "Add two numbers", "task": "<p>Write a function <code>ADD :a :b</code> that gives back the sum of its two inputs. Print <code>ADD 4 9</code> and <code>ADD 10 10</code>.</p>",
                 "starter": ["; Write TO ADD :a :b here"], "solution": ["TO ADD :a :b", "  OUTPUT :a + :b", "END", "PRINT ADD 4 9", "PRINT ADD 10 10"],
                 "explain": pts("The Output panel shows 13, then 20.", "The first argument goes into :a, and the second goes into :b.")},
                {"level": "Challenge", "title": "The middle number", "task": "<p>Write a function <code>MIDDLE :a :b</code> that gives back the number halfway between its inputs. Print <code>MIDDLE 10 20</code>, then move the turtle forward by <code>MIDDLE 10 50</code>.</p>",
                 "starter": ["; Write TO MIDDLE :a :b here"], "solution": ["TO MIDDLE :a :b", "  OUTPUT (:a + :b) / 2", "END", "PRINT MIDDLE 10 20", "FD MIDDLE 10 50"],
                 "explain": pts("The number halfway between two numbers is their sum divided by 2.", "The sum is in brackets, so it is worked out before the division.", "The Output panel shows 15, and the turtle moves forward 30.")}]
        },
        {
            "id": "functions-in-commands", "lesson": "functions-in-commands", "title": "Using functions inside commands",
            "intro": "<p>A function gives back a value, so you can use it anywhere you could type a number: after <code>FD</code>, <code>RT</code>, <code>REPEAT</code> and more. Logo works from the inside out. A function takes only the next value, so use brackets when its input is a sum. You can also use one function inside another.</p>",
            "terms": [{"term": "To call a function", "say": "means to use it by writing its name and its inputs."},
                      {"term": "Round brackets", "say": "( ) make Logo work out what is inside them first."},
                      {"term": "Nesting", "say": "is putting one call inside another. Logo works out the inside one first."}],
            "steps": ["Write the command first, such as <code>FD</code>.",
                      "Where the number goes, write the function and its inputs: <code>FD DOUBLE 40</code>.",
                      "If the input is a sum, put it in brackets: <code>FD DOUBLE (30 + 20)</code>.",
                      "Read nested calls from the inside out. In <code>DOUBLE DOUBLE 5</code>, the inner call runs first."],
            "images": [img("logo2-function-in-command.svg", "FD DOUBLE 40 is worked out in steps: call DOUBLE 40, which gives back 80, then the line becomes FD 80, and the turtle moves forward 80."),
                       img("logo2-tight-function.svg", "DOUBLE 40 + 10 gives 90, because DOUBLE takes only the 40. DOUBLE (40 + 10) gives 100, because the brackets are worked out first."),
                       img("logo2-nested-functions.svg", "In DOUBLE DOUBLE 5, the inner call DOUBLE 5 gives 10, and then the outer call DOUBLE 10 gives 20.")],
            "example": {"title": "a staircase with a size function", "intro": "<p>One function sets the size of every step, so you can change the whole staircase in one place.</p>",
                        "code": ["TO STEP.SIZE :n", "  OUTPUT :n * 10", "END", "REPEAT 4 [FD STEP.SIZE 3 RT 90 FD STEP.SIZE 3 LT 90]"],
                        "explain": ["Each step goes up 30 and right 30. The turtle climbs four steps.", "Change <code>OUTPUT :n * 10</code> to <code>OUTPUT :n * 15</code> and run it again. All the steps get bigger at once."]},
            "mistakes": [{"wrong": "FD DOUBLE 30 + 20", "why": "DOUBLE takes only the 30 and gives 60. Then Logo adds 20, so the turtle moves 80, not 100.", "right": "FD DOUBLE (30 + 20)"},
                         {"wrong": "FD DOUBLE", "why": "DOUBLE needs an input. Logo shows a mistake, because there is no number for the function to work on.", "right": "FD DOUBLE 30"},
                         {"wrong": "PRINT DOUBLE (5 + 1", "why": "The bracket is never closed, so Logo cannot tell where the sum ends.", "right": "PRINT DOUBLE (5 + 1)"}],
            "practice": [
                {"level": "Easy", "title": "FD with a function", "task": "<p>Use <code>DOUBLE</code> to move the turtle forward twice 35.</p>",
                 "starter": DOUBLE + ["; Use DOUBLE after FD"], "solution": DOUBLE + ["FD DOUBLE 35"],
                 "explain": pts("DOUBLE 35 gives back 70, so the turtle moves forward 70.")},
                {"level": "Medium", "title": "Brackets for a sum", "task": "<p>Print double the sum of 6 and 4. The Output panel should show 20.</p>",
                 "starter": DOUBLE + ["; Print double (6 + 4)"], "solution": DOUBLE + ["PRINT DOUBLE (6 + 4)"],
                 "explain": pts("Without brackets, DOUBLE 6 + 4 would show 16.", "With brackets, Logo works out 6 + 4 first, and DOUBLE 10 gives 20.")},
                {"level": "Challenge", "title": "Build TREBLE from DOUBLE", "task": "<p>Write a function <code>TREBLE :n</code> that gives back three times its input. Use <code>DOUBLE</code> inside it. Print <code>TREBLE 5</code>.</p>",
                 "starter": DOUBLE + ["; Write TO TREBLE :n here, using DOUBLE"], "solution": DOUBLE + ["TO TREBLE :n", "  OUTPUT (DOUBLE :n) + :n", "END", "PRINT TREBLE 5"],
                 "explain": pts("Three times a number is double the number plus the number.", "The call <code>(DOUBLE :n)</code> is in brackets to make the order clear.", "The Output panel shows 15.")}]
        },
        {
            "id": "local-global", "lesson": "local-and-global", "title": "Local and global variables",
            "intro": "<p>A variable made with <code>MAKE</code> outside every procedure is global: the whole program can use it. The inputs of a procedure are local: they exist only while the procedure runs. <code>LOCAL</code> makes any other variable local. Using <code>MAKE</code> on a name inside a procedure, without <code>LOCAL</code>, changes the global variable.</p>",
            "terms": [{"term": "A global variable", "say": "is a variable that every part of the program can see and change."},
                      {"term": "A local variable", "say": "exists only inside one procedure, while it runs."},
                      {"term": "Scope", "say": "is the part of a program where a variable can be used."},
                      {"term": "LOCAL", "say": "makes a new variable that exists only inside the procedure, and hides any global with the same name."}],
            "steps": ["Ask: does the whole program need to share this value, like a score? If so, make it global with <code>MAKE</code> outside the procedures.",
                      "If only one procedure needs it, keep it local: use an input name, or write <code>LOCAL \"name</code> before the first <code>MAKE</code>.",
                      "Check that no procedure changes a global by accident. A <code>MAKE</code> on a global name needs a <code>LOCAL</code> in front, unless you want the change.",
                      "Never use a local variable after its procedure has ended. It is gone."],
            "images": [img("logo2-global-variable.svg", "A global variable is shared. POINT reads and writes the global :score, and the main program reads it. After two calls to POINT, the score is 2."),
                       img("logo2-local-variable.svg", "The global :n is 100 in the main program. The procedure SHOW.N has its own local :n, which is 3. PRINT :n inside SHOW.N shows 3, and PRINT :n outside shows 100."),
                       img("logo2-local-protects.svg", "Without LOCAL, MAKE \"x 9 inside TEST changes the global :x from 5 to 9. With LOCAL \"x first, only a new local :x is changed, and the global :x stays 5.")],
            "example": {"title": "a lap counter", "intro": "<p>This time the whole program shares one variable, so it is global on purpose.</p>",
                        "code": ["MAKE \"laps 0", "TO LAP", "  REPEAT 4 [FD 50 RT 90]", "  MAKE \"laps :laps + 1", "END", "LAP", "LAP", "LAP", "PRINT SE [Laps:] :laps"],
                        "explain": ["Each call to <code>LAP</code> draws a square and adds 1 to the global <code>:laps</code>.", "The Output panel shows <code>Laps: 3</code>.", "If you added <code>LOCAL \"laps</code> to LAP, the count would stop working. A local variable starts with no value, and the global one would never change."]},
            "mistakes": [{"wrong": "TO T :n\n  PRINT :n\nEND\nT 3\nPRINT :n", "why": "The input :n is local to T. After T has ended, there is no :n, and Logo shows a mistake.", "right": "MAKE \"n 3\nTO T :n\n  PRINT :n\nEND\nT 3\nPRINT :n"},
                         {"wrong": "MAKE \"size 50\nTO BOX\n  MAKE \"size 20\n  REPEAT 4 [FD :size RT 90]\nEND", "why": "MAKE inside BOX changes the global :size from 50 to 20. The rest of the program now uses 20.", "right": "TO BOX\n  LOCAL \"size\n  MAKE \"size 20\n  REPEAT 4 [FD :size RT 90]\nEND"},
                         {"wrong": "TO LAP\n  LOCAL \"laps\n  MAKE \"laps :laps + 1\nEND", "why": "LOCAL makes a new variable with no value, so :laps + 1 has nothing to add to. If you want to count laps for the whole program, the variable has to be global.", "right": "TO LAP\n  MAKE \"laps :laps + 1\nEND"}],
            "practice": [
                {"level": "Easy", "title": "A global total", "task": "<p>Make a global <code>:total</code> that starts at 0. Write <code>ADD.5</code>, which adds 5 to it. Run it twice and print the total.</p>",
                 "starter": ["MAKE \"total 0", "; Write TO ADD.5 here"], "solution": ["MAKE \"total 0", "TO ADD.5", "  MAKE \"total :total + 5", "END", "ADD.5", "ADD.5", "PRINT :total"],
                 "explain": pts("The Output panel shows 10.", "ADD.5 has no LOCAL, so it changes the global :total.")},
                {"level": "Medium", "title": "A local helper", "task": "<p>The global <code>:temp</code> is 1. Write <code>DEMO</code>, which uses its own local <code>:temp</code> set to 7 and prints it. Run <code>DEMO</code>, then print the global <code>:temp</code>. The Output panel should show 7, then 1.</p>",
                 "starter": ["MAKE \"temp 1", "; Write TO DEMO here, then run it and print :temp"],
                 "solution": ["MAKE \"temp 1", "TO DEMO", "  LOCAL \"temp", "  MAKE \"temp 7", "  PRINT :temp", "END", "DEMO", "PRINT :temp"],
                 "explain": pts("LOCAL makes a new :temp inside DEMO.", "The global :temp is left alone, so it is still 1.")},
                {"level": "Challenge", "title": "Find the accidental change", "task": "<p>The global <code>:speed</code> should stay 10, but the Output panel shows 99. Fix <code>BOOST</code> so it does not change the global.</p>",
                 "starter": ["MAKE \"speed 10", "TO BOOST", "  MAKE \"speed 99", "  PRINT :speed", "END", "BOOST", "PRINT :speed"],
                 "solution": ["MAKE \"speed 10", "TO BOOST", "  LOCAL \"speed", "  MAKE \"speed 99", "  PRINT :speed", "END", "BOOST", "PRINT :speed"],
                 "explain": pts("Add LOCAL \"speed before the MAKE.", "BOOST shows 99, and the global :speed stays 10, so the last line shows 10.")}]
        },
        {
            "id": "useful-functions", "lesson": "useful-functions", "title": "Useful shape functions and testing",
            "intro": "<p>Some functions are useful again and again: the perimeter and area of a shape, and the turning angle of a regular polygon. Write each one once, and test it with test cases: inputs where you already know the answer.</p>",
            "terms": [{"term": "The perimeter", "say": "is the distance all the way round a shape."},
                      {"term": "The area", "say": "is the amount of flat space inside a shape."},
                      {"term": "The turning angle", "say": "is the turn at each corner of a regular shape: 360 divided by the number of sides."},
                      {"term": "A test case", "say": "is an input to try, together with the answer you expect."}],
            "steps": ["Write down the rule: perimeter of a rectangle is <code>2 * (:w + :h)</code>, area is <code>:w * :h</code>, turning angle is <code>360 / :sides</code>.",
                      "Turn the rule into a function with <code>OUTPUT</code>.",
                      "Choose test cases and work out the expected answers by hand first.",
                      "Run the function on each test case and compare the answer with the one you expected. Fix the function if one is different."],
            "images": [img("logo2-area-perimeter.svg", "A rectangle 80 wide and 50 tall. The perimeter is the distance round the outside, 2 times (80 + 50), which is 260. The area is the space inside, 80 times 50, which is 4000."),
                       img("logo2-angle-for.svg", "The turning angle is 360 divided by the number of sides. A triangle turns 120, a square 90, a pentagon 72 and a hexagon 60."),
                       img("logo2-test-table.svg", "A test table for PERIMETER with three test cases, their expected answers, the answers the function gave, and a tick for each one that matches.")],
            "example": {"title": "testing ANGLE.FOR, then drawing with it", "intro": "<p>First test the function on shapes where you know the turn. Then use it to draw a shape you have not tried.</p>",
                        "code": ["TO ANGLE.FOR :sides", "  OUTPUT 360 / :sides", "END", "PRINT ANGLE.FOR 3", "PRINT ANGLE.FOR 12", "REPEAT 12 [FD 25 RT ANGLE.FOR 12]"],
                        "explain": ["The tests show 120 and 30. Those are the answers you expect for a triangle and a 12-sided shape.", "Because the tests pass, you can trust the function when you draw the 12-sided shape.", "Try changing both 12s to 20. The function works out the new turn for you."]},
            "mistakes": [{"wrong": "TO PERIMETER :w :h\n  OUTPUT :w + :h\nEND", "why": "This is only half of the way round. A test case such as PERIMETER 3 4 should give 14, but this gives 7.", "right": "TO PERIMETER :w :h\n  OUTPUT 2 * (:w + :h)\nEND"},
                         {"wrong": "TO ANGLE.FOR :sides\n  OUTPUT 360 * :sides\nEND", "why": "The turn should be 360 divided by the sides, not times. ANGLE.FOR 4 should give 90, but this gives 1440.", "right": "TO ANGLE.FOR :sides\n  OUTPUT 360 / :sides\nEND"},
                         {"wrong": "PRINT PERIMETER 3", "why": "PERIMETER has two parameters, so it needs two arguments. Logo shows a mistake.", "right": "PRINT PERIMETER 3 4"}],
            "practice": [
                {"level": "Easy", "title": "Area of a triangle", "task": "<p>Write <code>TRI.AREA :b :h</code> that gives back base times height divided by 2. Print <code>TRI.AREA 10 6</code>.</p>",
                 "starter": ["; Write TO TRI.AREA :b :h here"], "solution": ["TO TRI.AREA :b :h", "  OUTPUT :b * :h / 2", "END", "PRINT TRI.AREA 10 6"],
                 "explain": pts("The Output panel shows 30.", "A triangle is half of the rectangle around it.")},
                {"level": "Medium", "title": "Test ANGLE.FOR", "task": "<p>Write <code>ANGLE.FOR :sides</code>. Test it by printing <code>ANGLE.FOR 5</code> and <code>ANGLE.FOR 9</code>. The expected answers are 72 and 40.</p>",
                 "starter": ["; Write TO ANGLE.FOR :sides here, then print the two tests"], "solution": ["TO ANGLE.FOR :sides", "  OUTPUT 360 / :sides", "END", "PRINT ANGLE.FOR 5", "PRINT ANGLE.FOR 9"],
                 "explain": pts("360 / 5 = 72 and 360 / 9 = 40.", "Both tests match the expected answers.")},
                {"level": "Challenge", "title": "An octagon and its perimeter", "task": "<p>Draw a regular octagon with sides of 30. Use <code>ANGLE.FOR</code> for the turn. Then print <code>Perimeter: 240</code>, working the number out from the side.</p>",
                 "starter": ["TO ANGLE.FOR :sides", "  OUTPUT 360 / :sides", "END", "MAKE \"len 30", "; Draw the octagon, then print the perimeter"],
                 "solution": ["TO ANGLE.FOR :sides", "  OUTPUT 360 / :sides", "END", "MAKE \"len 30", "REPEAT 8 [FD :len RT ANGLE.FOR 8]", "PRINT SE [Perimeter:] (8 * :len)"],
                 "explain": pts("An octagon has 8 sides, so each turn is 360 / 8 = 45.", "The perimeter is 8 times the side length: 8 * 30 = 240.")}]
        },
    ],
}

(ROOT / "notes-2.json").write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-2.json:", len(notes["concepts"]), "concepts")
