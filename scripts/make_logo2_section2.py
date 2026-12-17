# Source of content/logo-course-2/section-2.json. Edit the JSON directly for small changes.
"""Writes content/logo-course-2/section-2.json (Logo Course 2, Section 2: Functions That Give Answers).
Reading level about 11 to 12 years. No pseudocode in this section (it is only used in Sections 1, 3, 4 and 8).
Engine facts used here (found while testing, see the PR 2 handover):
  - a function takes only the next value: DOUBLE 40 + 10 is (DOUBLE 40) + 10, so teach DOUBLE (40 + 10);
  - SE [Label:] (:a * 4) needs the brackets, or Logo joins first and then tries to multiply;
  - MAKE inside a procedure changes the global variable unless LOCAL comes first."""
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


def reports(name, cases, label, fail):
    return {"type": "reports", "name": name, "cases": cases, "label": label, "fail": fail}


def ends_at(x, y, label, fail):
    return {"type": "ends_at", "x": x, "y": y, "label": label, "fail": fail}


def task(step, outline="off"):
    """A code task with a dotted target: the outline starts hidden (Show outline brings it back), or showing on project parts."""
    step["outline"] = outline
    return step


PREDICT = "Predict what happens. Choose your answer, then run the code to check."

DOUBLE = ["TO DOUBLE :n", "  OUTPUT :n * 2", "END"]
HALF = ["TO HALF :n", "  OUTPUT :n / 2", "END"]
PERIM = ["TO PERIMETER :w :h", "  OUTPUT 2 * (:w + :h)", "END"]
AREA = ["TO AREA :w :h", "  OUTPUT :w * :h", "END"]

# ---------------------------------------------------------------- Lesson 1: PRINT and SHOW
L1 = {
    "id": "print-and-show",
    "title": "PRINT and SHOW: The Output Panel",
    "summary": "Make your program show words and numbers in the Output panel, join a label to a value, and tell PRINT, TYPE and SHOW apart.",
    "steps": [
        {"type": "learn", "title": "Words and numbers in the Output panel",
         "html": "<p>So far the turtle has only drawn. A program can also <strong>show</strong> words and numbers. Everything a program shows as text is called its <strong>output</strong>. In Logo it appears in the <strong>Output</strong> panel under the drawing.</p><!--term-->"
                 "<p>The command that sends something to the Output panel is <code>PRINT</code>.</p><!--term-->"
                 "<p>Look at the picture. Words in square brackets are text, and Logo prints them exactly as you typed them. A sum without brackets is worked out first, and then Logo prints the answer.</p>",
         "image": img("logo2-text-or-sum.svg", "Three PRINT lines and what each one shows in the Output panel. PRINT [Hello, turtle!] shows Hello, turtle! because words in square brackets are text. PRINT 2 + 3 shows 5, because Logo works out the sum. PRINT [2 + 3] shows 2 + 3, because the brackets make it text."),
         "code": ["PRINT [Hello, turtle!]", "PRINT 2 + 3", "PRINT [2 + 3]"],
         "after": "<ul><li>Try it. Three lines appear in the Output panel.</li><li><code>PRINT 2 + 3</code> shows 5, because Logo does the sum.</li><li><code>PRINT [2 + 3]</code> shows <code>2 + 3</code>, because the square brackets make it text.</li></ul>",
         "terms": [{"word": "Output", "say": "Everything a program shows as text: words and numbers.", "eg": "Hello, turtle!"},
                   {"word": "PRINT", "say": "Shows a value in the Output panel, then starts a new line.", "eg": "PRINT 2 + 3", "mark": "PRINT"}],
         "cheat": [{"code": "PRINT [Hello]", "say": "Show text in the Output panel."}, {"code": "PRINT 2 + 3", "say": "Work out the sum, then show the answer (5)."}]},
        {"type": "learn", "title": "Print what your program knows",
         "html": "<p>A program can print what it knows. A variable, a sum or the turtle's heading can all go after <code>PRINT</code>.</p>"
                 "<p>To put a label in front of a number, join them with <code>SE</code>, short for <strong>sentence</strong>. If the value is a sum, put it in <strong>brackets</strong>, so Logo works it out before it joins.</p><!--term-->",
         "image": img("logo2-join-text.svg", "SE joins a label and a value into one line. PRINT SE [Side:] :side joins the label Side: and the value 40, and shows Side: 40. PRINT SE [Perimeter:] (:side * 4) works out the sum in the brackets first, 160, then joins it, and shows Perimeter: 160."),
         "code": ["MAKE \"side 40", "REPEAT 4 [FD :side RT 90]", "PRINT SE [Side:] :side", "PRINT SE [Perimeter:] (:side * 4)", "PRINT SE [Heading:] HEADING"],
         "after": "<ul><li>Try it. The turtle draws a square and the Output panel shows three lines.</li><li>The brackets in <code>(:side * 4)</code> matter. Without them Logo joins first and then tries to multiply, and shows a mistake.</li><li>The turtle ends facing up again, so the last line shows <code>Heading: 0</code>.</li></ul>",
         "terms": [{"word": "SE", "say": "Short for sentence. It joins words and numbers into one line.", "eg": "PRINT SE [Side:] :side", "mark": "SE"}],
         "cheat": [{"code": "PRINT SE [Side:] :side", "say": "Print a label and a value on one line."}, {"code": "PRINT SE [Total:] (:a + :b)", "say": "Put a sum in brackets when you join it."}]},
        {"type": "learn", "title": "TYPE and SHOW",
         "html": "<p><code>PRINT</code> always starts a new line after it shows something. <code>TYPE</code> does not, so the next thing goes on the same line.</p><!--term-->"
                 "<p><code>SHOW</code> is like <code>PRINT</code>, but it also shows the square brackets of a list. Programmers use it to see exactly what Logo is holding.</p><!--term-->",
         "image": img("logo2-print-type-show.svg", "TYPE, PRINT and SHOW side by side. TYPE [Side: ] followed by PRINT 40 shows Side: 40 on one line. PRINT [red green] shows red green. SHOW [red green] shows [red green], with the square brackets."),
         "code": ["TYPE [Side: ]", "PRINT 40", "PRINT [red green]", "SHOW [red green]"],
         "after": "<ul><li>Try it. The first two lines join up into <code>Side: 40</code>, because TYPE did not start a new line.</li><li><code>PRINT</code> hides the brackets of the list. <code>SHOW</code> keeps them.</li></ul>",
         "terms": [{"word": "TYPE", "say": "Shows a value, but stays on the same line.", "eg": "TYPE [Side: ]", "mark": "TYPE"},
                   {"word": "SHOW", "say": "Like PRINT, but it keeps the square brackets of a list.", "eg": "SHOW [red green]", "mark": "SHOW"}],
         "cheat": [{"code": "TYPE [Side: ]", "say": "Show text and stay on the same line."}, {"code": "SHOW [a b]", "say": "Like PRINT, but keeps the brackets of a list."}],
         "remember": ["<strong>Output</strong> is the text a program shows. <code>PRINT</code> sends it to the Output panel.", "Words in <code>[ ]</code> are printed as text. A sum without brackets is worked out first.",
                      "Join a label and a value with <code>SE</code>, and put any sum in brackets.", "<code>TYPE</code> stays on the same line. <code>SHOW</code> keeps the brackets of a list."]},
        {"type": "quiz", "ask": "Where does the text from PRINT appear?", "options": ["In the Output panel under the drawing", "On the drawing, next to the turtle", "In the code box", "In the yellow Fix this box"], "answer": 0,
         "explain": "PRINT sends text to the Output panel. The drawing is for the turtle's lines, and the Fix this box is for mistakes."},
        {"type": "quiz", "ask": "What does PRINT 6 * 7 show?", "options": ["42", "6 * 7", "67", "13"], "answer": 0,
         "explain": "There are no square brackets, so Logo works out the sum first and prints the answer, 42."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["PRINT [3 + 4]", "PRINT 3 + 4"],
         "options": ["3 + 4, then 7", "7, then 3 + 4", "7, then 7", "3 + 4, then 3 + 4"], "answer": 0,
         "explain": "The first line is in square brackets, so it is text and Logo prints it as it is. The second line is a sum, so Logo prints the answer."},
        {"type": "quiz", "ask": "PRINT [2 + 3] shows 5.", "options": ["True", "False"], "answer": 1,
         "explain": "False. The square brackets make it text, so Logo shows 2 + 3 and does not work it out."},
        {"type": "fill", "ask": "Finish the code so the Output panel shows one line: Perimeter: 160",
         "code": ["MAKE \"side 40", "PRINT [[SE]] [Perimeter:] (:[[side]] * 4)"], "extra": ["TYPE", "40"],
         "explain": "SE joins the label to the answer. The sum is in brackets, so Logo works it out first: 40 times 4 is 160."},
        {"type": "code", "title": "Spot the bug: text, not a sum",
         "html": "<p>This program should print the name of a shape and its area. The Output panel should show two lines: <strong>My square</strong>, and then <strong>16</strong>.</p>"
                 "<p>Press ▶ Run and look at the Output panel. Then fix the bug.</p>",
         "starter": ["PRINT [My square]", "PRINT [4 * 4]"],
         "hint": "Words in square brackets are printed as text. To print the answer to a sum, take the sum out of the brackets.",
         "checks": [VALID, out(["My square", "16"], "Prints My square, then 16", "The Output panel should show two lines: My square, and then 16. Is the sum inside square brackets?")],
         "solution": ["PRINT [My square]", "PRINT 4 * 4"]},
        task({"type": "code", "title": "Your turn: a square and its facts",
              "html": "<p>The side of a square is stored in <code>:side</code>. Draw the square, then print two lines in the Output panel:</p>"
                      "<ul><li><code>Side: 60</code></li><li><code>Perimeter: 240</code></li></ul>"
                      "<p>Use <code>SE</code> to join each label and its value, and put the sum in brackets.</p>",
              "starter": ["MAKE \"side 60", "; Draw the square, then print the two lines"],
              "trace": ["MAKE \"side 60", "REPEAT 4 [FD :side RT 90]"],
              "hint": "REPEAT 4 [FD :side RT 90] draws the square. Then PRINT SE [Side:] :side, and PRINT SE [Perimeter:] (:side * 4).",
              "checks": [VALID, shape("Draws a square with sides of 60", "Your drawing is not a square of 60 yet."),
                         out(["Side: 60", "Perimeter: 240"], "Prints Side: 60 and Perimeter: 240", "The Output panel should show two lines: Side: 60, and then Perimeter: 240."),
                         has(r"\bSE\b", "Uses SE to join each label and its value", "Use SE to join the label and the value, like PRINT SE [Side:] :side.", 2)],
              "solution": ["MAKE \"side 60", "REPEAT 4 [FD :side RT 90]", "PRINT SE [Side:] :side", "PRINT SE [Perimeter:] (:side * 4)"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 2: OUTPUT
L2 = {
    "id": "output",
    "title": "OUTPUT: A Procedure That Gives Back an Answer",
    "summary": "Learn the difference between a command and a function, write a function with OUTPUT, and give a function more than one input.",
    "steps": [
        {"type": "learn", "title": "Commands and functions",
         "html": "<p>All your procedures so far have been <strong>commands</strong>: they <em>do</em> a job, such as drawing a square. A <strong>function</strong> is a procedure that <em>works out an answer and gives it back</em>.</p><!--term-->"
                 "<p>Think of a function as a machine. You put a value in, the machine does its sum, and an answer comes out. The command that sends the answer back is <code>OUTPUT</code>.</p><!--term-->",
         "image": img("logo2-function-machine.svg", "A function is like a machine. The input 4 goes into the machine TO DOUBLE :n with the line OUTPUT :n * 2. The answer 8 comes out. A second input, 25, would give 50 in the same way."),
         "code": DOUBLE + ["PRINT DOUBLE 4", "PRINT DOUBLE 25"],
         "after": "<ul><li>Try it. The Output panel shows 8, then 50.</li><li><code>DOUBLE</code> does not print anything itself. It gives the answer back, and <code>PRINT</code> shows it.</li></ul>",
         "terms": [{"word": "Function", "say": "A procedure that works out an answer and gives it back.", "eg": "TO DOUBLE :n\n  OUTPUT :n * 2\nEND", "mark": "OUTPUT :n * 2"},
                   {"word": "OUTPUT", "say": "Gives a value back to the line that used the function, and ends the function.", "eg": "OUTPUT :n * 2", "mark": "OUTPUT"}],
         "cheat": [{"code": "TO DOUBLE :n\n  OUTPUT :n * 2\nEND", "say": "A function: it gives back :n * 2."}, {"code": "PRINT DOUBLE 4", "say": "Use the function and print its answer (8)."}]},
        {"type": "learn", "title": "OUTPUT ends the function",
         "html": "<p><code>OUTPUT</code> does two jobs. It gives the answer back, and it <strong>ends</strong> the function. Any line after <code>OUTPUT</code> never runs.</p>"
                 "<p>A function's answer has to go somewhere. You can print it, store it in a variable with <code>MAKE</code>, or use it inside another command. If nothing uses the answer, Logo shows a mistake.</p>",
         "image": img("logo2-command-vs-function.svg", "A command and a function compared. A command, such as SQUARE, does a job and gives nothing back. A function, such as DOUBLE 4, gives back the value 8, and the value needs somewhere to go: PRINT shows it, MAKE stores it, or FD uses it."),
         "code": ["TO TRIPLE :n", "  OUTPUT :n * 3", "  PRINT [This line never runs]", "END", "PRINT TRIPLE 5", "MAKE \"answer TRIPLE 7", "PRINT :answer"],
         "after": "<ul><li>Try it. The Output panel shows 15, then 21.</li><li>The message never shows, because <code>OUTPUT</code> ended the function first.</li><li>Now put <code>TRIPLE 5</code> on a line of its own and run it. Logo tells you that nothing uses the answer.</li></ul>",
         "cheat": [{"code": "OUTPUT :n * 3", "say": "Give the answer back and end the function."}, {"code": "MAKE \"answer TRIPLE 7", "say": "Store a function's answer in a variable."}]},
        {"type": "learn", "title": "More than one input",
         "html": "<p>A function can have more than one input. Each input has its own name in the <code>TO</code> line. These names are called <strong>parameters</strong>.</p><!--term-->"
                 "<p>When you use the function, the values you give it are called <strong>arguments</strong>. They are matched to the parameters <strong>in order</strong>.</p><!--term-->",
         "image": img("logo2-two-inputs.svg", "The function AREA has two parameters, :w and :h. When you write AREA 3 4, the first argument 3 goes into :w and the second argument 4 goes into :h, so the function gives back 3 times 4, which is 12."),
         "code": AREA + ["PRINT AREA 3 4", "PRINT AREA 10 6"],
         "after": "<ul><li>Try it. The Output panel shows 12, then 60.</li><li>In <code>AREA 3 4</code>, the 3 goes into <code>:w</code> and the 4 goes into <code>:h</code>.</li><li>Swap the two numbers and run it again. For AREA the answer is the same, but for some functions the order changes the answer.</li></ul>",
         "terms": [{"word": "Parameter", "say": "The name of an input, written in the TO line. It holds the value while the function runs.", "eg": "TO AREA :w :h", "mark": ":w :h"},
                   {"word": "Argument", "say": "The actual value you give a function when you use it.", "eg": "AREA 3 4", "mark": "3 4"}],
         "cheat": [{"code": "TO AREA :w :h\n  OUTPUT :w * :h\nEND", "say": "A function with two parameters."}, {"code": "PRINT AREA 3 4", "say": "3 goes into :w, 4 goes into :h. Prints 12."}],
         "remember": ["A <strong>function</strong> works out an answer and gives it back with <code>OUTPUT</code>.", "<code>OUTPUT</code> ends the function, so lines after it never run.",
                      "The answer must go somewhere: <code>PRINT</code>, <code>MAKE</code> or another command.", "<strong>Parameters</strong> are the names in the TO line. <strong>Arguments</strong> are the values you give, matched in order."]},
        {"type": "quiz", "ask": "What does OUTPUT do?", "options": ["Gives a value back to the line that used the function, and ends the function", "Shows text in the Output panel", "Draws a line on the screen", "Starts a new line of text"], "answer": 0,
         "explain": "OUTPUT is not the same as PRINT. PRINT shows text. OUTPUT gives a value back, so other code can use it."},
        {"type": "quiz", "ask": "Which of these is a function?", "options": ["A procedure that uses OUTPUT to give back an answer", "A procedure that only draws a shape", "Any line that starts with PRINT", "The END line of a procedure"], "answer": 0,
         "explain": "A function gives back an answer with OUTPUT. A procedure that only draws is a command."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": AREA + ["PRINT AREA 3 4", "PRINT AREA 5 2"],
         "options": ["12, then 10", "7, then 7", "34, then 52", "12, then 7"], "answer": 0,
         "explain": "The first call gives :w = 3 and :h = 4, so the answer is 12. The second call gives :w = 5 and :h = 2, so the answer is 10."},
        {"type": "quiz", "ask": "Lines written after OUTPUT in a function still run.", "options": ["True", "False"], "answer": 1,
         "explain": "False. OUTPUT ends the function, so the lines after it never run."},
        {"type": "fill", "ask": "Finish the function that gives back half of its input.",
         "code": ["TO HALF :n", "  [[OUTPUT]] :n / 2", "END", "PRINT [[HALF]] 50"], "extra": ["PRINT", "DOUBLE"],
         "explain": "OUTPUT gives the answer back. HALF 50 gives 25, and PRINT shows it."},
        {"type": "code", "title": "Spot the bug: the answer is not given back",
         "html": "<p><code>AREA</code> should give back the area of a rectangle, so the Output panel shows <strong>12</strong>. Press ▶ Run and read the yellow box. Then fix the function.</p>",
         "starter": ["TO AREA :w :h", "  MAKE \"a :w * :h", "END", "PRINT AREA 3 4"],
         "hint": "MAKE stores the answer in a variable, but it does not give it back. Use OUTPUT instead.",
         "checks": [VALID, reports("AREA", [[[3, 4], 12], [[5, 2], 10]], "AREA gives back the right answer", "AREA 3 4 should give back 12. Does the function use OUTPUT?"),
                    out(["12"], "Prints 12", "The Output panel should show 12.")],
         "solution": ["TO AREA :w :h", "  OUTPUT :w * :h", "END", "PRINT AREA 3 4"]},
        {"type": "code", "title": "Your turn: write the function TRIPLE",
         "html": "<p>Write a function <code>TRIPLE :n</code> that gives back <strong>3 times</strong> its input. Then print <code>TRIPLE 8</code> and <code>TRIPLE 12</code>.</p>"
                 "<p>The Output panel should show <strong>24</strong>, then <strong>36</strong>.</p>",
         "starter": ["; Write TO TRIPLE :n here", "", "; Then print TRIPLE 8 and TRIPLE 12", ""],
         "hint": "TO TRIPLE :n, then OUTPUT :n * 3, then END. After that, PRINT TRIPLE 8 and PRINT TRIPLE 12 on two lines.",
         "checks": [VALID, proc("TRIPLE", "Has a function TRIPLE with one input that is used", "Write TO TRIPLE :n ... END, and use it with PRINT.", inputs=1, used=2),
                    reports("TRIPLE", [[[8], 24], [[0], 0], [[5], 15]], "TRIPLE gives back 3 times its input", "TRIPLE should give back 3 times :n. Check the sum after OUTPUT."),
                    out(["24", "36"], "Prints 24, then 36", "The Output panel should show two lines: 24, and then 36.")],
         "solution": ["TO TRIPLE :n", "  OUTPUT :n * 3", "END", "PRINT TRIPLE 8", "PRINT TRIPLE 12"]},
    ],
}

# ---------------------------------------------------------------- Lesson 3: functions inside commands
L3 = {
    "id": "functions-in-commands",
    "title": "Using a Function Inside a Command",
    "summary": "Use a function anywhere you can type a number, learn why brackets matter, and build one function out of another.",
    "steps": [
        {"type": "learn", "title": "A function is a value",
         "html": "<p>A function gives back a value. So you can use it anywhere you could type a number. The turtle command <code>FD</code> needs a number, so <code>FD DOUBLE 40</code> works.</p>"
                 "<p>Logo works from the inside out. First it <strong>calls</strong> <code>DOUBLE 40</code>, which gives back 80. Then it runs <code>FD 80</code>.</p><!--term-->",
         "image": img("logo2-function-in-command.svg", "Logo works out FD DOUBLE 40 in two steps. Step 1: call DOUBLE 40, which gives back 80. Step 2: the line becomes FD 80, and the turtle moves forward 80."),
         "code": DOUBLE + ["FD DOUBLE 40", "RT 90", "FD DOUBLE 20", "PRINT YCOR", "PRINT XCOR"],
         "after": "<ul><li>Try it. The turtle goes up 80, turns, and goes right 40.</li><li>The Output panel shows 80 (YCOR) and 40 (XCOR).</li><li>You can use a function with any command that needs a number: <code>RT</code>, <code>REPEAT</code>, <code>SETXY</code> and more.</li></ul>",
         "terms": [{"word": "Call", "say": "To use a function or procedure by writing its name and its inputs.", "eg": "DOUBLE 40", "mark": "DOUBLE 40"}],
         "cheat": [{"code": "FD DOUBLE 40", "say": "Call the function first (80), then move forward 80."}, {"code": "FD DOUBLE :n", "say": "A function's input can be a variable."}]},
        {"type": "learn", "title": "A function takes only the next value",
         "html": "<p>A function takes only the <strong>next value</strong> as its input. So in <code>DOUBLE 40 + 10</code>, DOUBLE takes just the 40. Logo gets 80, and then adds 10, which gives 90.</p>"
                 "<p>If you want the sum <code>40 + 10</code> to be the input, put it in <strong>brackets</strong>. <code>DOUBLE (40 + 10)</code> gives 100.</p><!--term-->",
         "image": img("logo2-tight-function.svg", "Brackets change the answer. DOUBLE 40 + 10 is worked out as DOUBLE 40, which is 80, plus 10, so the answer is 90. DOUBLE (40 + 10) works out the brackets first, 50, then doubles it, so the answer is 100."),
         "code": DOUBLE + ["PRINT DOUBLE 40 + 10", "PRINT DOUBLE (40 + 10)"],
         "after": "<ul><li>Try it. The Output panel shows 90, then 100.</li><li>The same rule applies to the built-in reporters, such as <code>SQRT</code> and <code>RANDOM</code>.</li><li>When you are not sure, add brackets. Extra brackets never hurt.</li></ul>",
         "terms": [{"word": "Brackets", "say": "Round brackets ( ) make Logo work out what is inside them first.", "eg": "DOUBLE (40 + 10)", "mark": "(40 + 10)"}],
         "cheat": [{"code": "DOUBLE 40 + 10", "say": "(DOUBLE 40) + 10, so 90."}, {"code": "DOUBLE (40 + 10)", "say": "DOUBLE 50, so 100."}]},
        {"type": "learn", "title": "Functions inside functions",
         "html": "<p>A function can use another function. You can even put one call inside another. In <code>DOUBLE DOUBLE 5</code>, Logo works out the inside one first (10), then the outside one (20). Putting one call inside another is called <strong>nesting</strong>.</p><!--term-->"
                 "<p>Small functions are like building blocks. You build a bigger function out of them, and you only have to get each small one right once.</p>",
         "image": img("logo2-nested-functions.svg", "Nested calls are worked out from the inside out. In DOUBLE DOUBLE 5, the inner DOUBLE 5 gives 10, and then the outer DOUBLE 10 gives 20. The function QUADRUPLE uses DOUBLE twice, so QUADRUPLE 5 also gives 20."),
         "code": DOUBLE + ["TO QUADRUPLE :n", "  OUTPUT DOUBLE DOUBLE :n", "END", "PRINT QUADRUPLE 5", "FD QUADRUPLE 20"],
         "after": "<ul><li>Try it. The Output panel shows 20, and the turtle goes up 80.</li><li>The inner <code>DOUBLE :n</code> runs first (5 becomes 10). Then the outer one runs (10 becomes 20).</li></ul>",
         "terms": [{"word": "Nesting", "say": "Putting one call inside another. Logo works out the inside one first.", "eg": "DOUBLE DOUBLE 5", "mark": "DOUBLE 5"}],
         "cheat": [{"code": "DOUBLE DOUBLE 5", "say": "Inside first: 10, then 20."}, {"code": "OUTPUT DOUBLE DOUBLE :n", "say": "A function built from another function."}],
         "remember": ["A function gives back a value, so you can use it wherever a number goes: <code>FD DOUBLE 40</code>.", "A function takes only the <strong>next value</strong>. Use <strong>brackets</strong> to give it a sum: <code>DOUBLE (40 + 10)</code>.",
                      "With <strong>nesting</strong>, Logo works from the inside out.", "Build big functions from small ones that you have already tested."]},
        {"type": "quiz", "ask": "How far does FD DOUBLE 30 move the turtle?", "options": ["60", "30", "90", "0"], "answer": 0,
         "explain": "DOUBLE 30 gives back 60, so the line becomes FD 60."},
        {"type": "quiz", "ask": "What does PRINT DOUBLE 20 + 5 show, when DOUBLE gives back twice its input?", "options": ["45", "50", "25", "60"], "answer": 0,
         "explain": "DOUBLE takes only the next value, 20, and gives 40. Then Logo adds 5, which gives 45. To double 25, you would write DOUBLE (20 + 5)."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": HALF + ["FD HALF 100", "RT 90", "FD HALF 60"],
         "options": ["A line up, then a shorter line to the right", "A line up, then a longer line to the right", "A line to the right, then a line up", "Nothing: HALF is not a drawing command"], "answer": 0,
         "explain": "HALF 100 gives 50, so the turtle goes up 50. After the turn, HALF 60 gives 30, so the turtle goes right 30. The second line is shorter."},
        {"type": "quiz", "ask": "DOUBLE 5 + 1 and DOUBLE (5 + 1) give the same answer.", "options": ["True", "False"], "answer": 1,
         "explain": "False. DOUBLE 5 + 1 is 10 + 1, which is 11. DOUBLE (5 + 1) is DOUBLE 6, which is 12."},
        {"type": "fill", "ask": "The turtle should go forward by double the sum 30 + 20, which is 100. Add the brackets.",
         "code": DOUBLE + ["FD DOUBLE [[(]]30 + 20[[)]]", "PRINT YCOR"], "extra": ["[", "]"],
         "explain": "The brackets make Logo work out 30 + 20 first. DOUBLE 50 gives 100, so the turtle goes up 100 and YCOR shows 100."},
        {"type": "code", "title": "Spot the bug: the brackets are missing",
         "html": "<p>The turtle should go forward by <strong>double the sum 30 + 20</strong>, which is 100, and then print its height. The Output panel should show <strong>100</strong>. At the moment it shows a different number.</p>"
                 "<p>Press ▶ Run, then fix the bug.</p>",
         "starter": DOUBLE + ["FD DOUBLE 30 + 20", "PRINT YCOR"],
         "hint": "DOUBLE takes only the 30. Put 30 + 20 in brackets so DOUBLE gets the whole sum.",
         "checks": [VALID, ends_at(0, 100, "The turtle ends 100 above where it started", "The turtle should end at a height of 100. Check the brackets."), out(["100"], "Prints 100", "The Output panel should show 100.")],
         "solution": DOUBLE + ["FD DOUBLE (30 + 20)", "PRINT YCOR"]},
        task({"type": "code", "title": "Your turn: a rectangle in units of 20",
              "html": "<p>Write a function <code>SIDE :units</code> that gives back <strong>the number of units times 20</strong>. So <code>SIDE 4</code> gives 80.</p>"
                      "<p>Then use it to draw a rectangle that is <strong>2 units</strong> tall and <strong>4 units</strong> wide. Use <code>REPEAT 2 [FD SIDE 2 RT 90 FD SIDE 4 RT 90]</code>.</p>",
              "starter": ["; Write TO SIDE :units here", "", "; Then draw the rectangle", ""],
              "trace": ["REPEAT 2 [FD 40 RT 90 FD 80 RT 90]"],
              "hint": "TO SIDE :units, then OUTPUT :units * 20, then END. Then the REPEAT line from the instructions.",
              "checks": [VALID, proc("SIDE", "Has a function SIDE with one input that is used", "Write TO SIDE :units ... END, and use it after FD.", inputs=1, used=2),
                         reports("SIDE", [[[4], 80], [[2], 40], [[0], 0]], "SIDE gives back the units times 20", "SIDE 4 should give back 80. Check the sum after OUTPUT."),
                         shape("Draws a rectangle 40 tall and 80 wide", "Your drawing is not the rectangle yet. It should be 2 units tall and 4 units wide.")],
              "solution": ["TO SIDE :units", "  OUTPUT :units * 20", "END", "REPEAT 2 [FD SIDE 2 RT 90 FD SIDE 4 RT 90]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 4: local and global variables
L4 = {
    "id": "local-and-global",
    "title": "Local and Global Variables",
    "summary": "Learn which parts of a program can see a variable, why a procedure's inputs are local, and how LOCAL stops a procedure changing something by accident.",
    "steps": [
        {"type": "learn", "title": "Global variables",
         "html": "<p>A variable made with <code>MAKE</code> outside every procedure is a <strong>global variable</strong>. Every part of your program can see it and change it.</p><!--term-->"
                 "<p>That is useful for things the whole program shares, such as a score. In the example, two calls to <code>POINT</code> both add to the same <code>:score</code>.</p>",
         "image": img("logo2-global-variable.svg", "A global variable is like a noticeboard that the whole program can see. MAKE \"score 0 puts the value 0 on the board. The procedure POINT reads :score and writes :score + 1 back. Every procedure and the main program use the same board, so after two POINTs, the score is 2."),
         "code": ["MAKE \"score 0", "TO POINT", "  MAKE \"score :score + 1", "END", "POINT", "POINT", "PRINT :score"],
         "after": "<ul><li>Try it. The Output panel shows 2.</li><li><code>POINT</code> uses the global <code>:score</code>. It reads it and writes a new value back.</li></ul>",
         "terms": [{"word": "Global variable", "say": "A variable that every part of the program can see and change.", "eg": "MAKE \"score 0", "mark": "\"score"}],
         "cheat": [{"code": "MAKE \"score 0", "say": "A global variable: any procedure can use it."}]},
        {"type": "learn", "title": "Local variables",
         "html": "<p>The input names in a <code>TO</code> line, such as <code>:n</code>, are <strong>local variables</strong>. They exist only while the procedure runs. When the procedure ends, they disappear, and the rest of the program cannot use them.</p><!--term-->"
                 "<p>The part of a program where a variable can be used is called its <strong>scope</strong>. A local variable has a small scope: just its own procedure.</p><!--term-->"
                 "<p>A local variable can have the same name as a global one. Inside the procedure, Logo uses the local one, and the global one is left alone.</p>",
         "image": img("logo2-local-variable.svg", "A local variable lives inside a procedure. The global :n is 100 and lives in the main program. The procedure SHOW.N has its own local :n, which is 3 while the procedure runs. Inside the procedure, PRINT :n shows 3. After the procedure ends, the local :n is gone, and PRINT :n in the main program shows 100."),
         "code": ["MAKE \"n 100", "TO SHOW.N :n", "  PRINT :n", "END", "SHOW.N 3", "PRINT :n"],
         "after": "<ul><li>Try it. The Output panel shows 3, then 100.</li><li>Inside <code>SHOW.N</code>, <code>:n</code> is the local one, which is 3. Outside, <code>:n</code> is the global one, which is still 100.</li></ul>",
         "terms": [{"word": "Local variable", "say": "A variable that exists only inside one procedure, while it runs.", "eg": "TO SHOW.N :n", "mark": ":n"},
                   {"word": "Scope", "say": "The part of a program where a variable can be used.", "eg": "A local variable: only inside its procedure."}],
         "cheat": [{"code": "TO SHOW.N :n", "say": "Inputs are local: :n exists only inside SHOW.N."}]},
        {"type": "learn", "title": "LOCAL stops accidents",
         "html": "<p>Be careful. If a procedure uses <code>MAKE</code> on a name that is not one of its inputs, Logo changes (or creates) a <strong>global</strong> variable. That can break other parts of your program, and nothing warns you.</p>"
                 "<p>To stop this, write <code>LOCAL</code> before the first <code>MAKE</code> for that name. It makes a new local variable that hides the global one.</p><!--term-->",
         "image": img("logo2-local-protects.svg", "Two versions of the same procedure TEST, starting with a global :x that is 5. Without LOCAL, MAKE \"x 9 changes the global, so afterwards the global :x is 9. With LOCAL \"x first, MAKE \"x 9 changes only a new local variable, so afterwards the global :x is still 5."),
         "code": ["MAKE \"x 5", "TO TEST", "  LOCAL \"x", "  MAKE \"x 9", "  PRINT :x", "END", "TEST", "PRINT :x"],
         "after": "<ul><li>Try it. The Output panel shows 9, then 5.</li><li>Now delete the line <code>LOCAL \"x</code> and run it again. The last line shows 9, because TEST changed the global <code>:x</code>.</li></ul>",
         "terms": [{"word": "LOCAL", "say": "Makes a new variable that exists only inside the procedure, and hides any global with the same name.", "eg": "LOCAL \"x", "mark": "LOCAL"}],
         "cheat": [{"code": "LOCAL \"x", "say": "Make :x local, before the first MAKE \"x."}],
         "remember": ["A <strong>global variable</strong> is made outside every procedure. The whole program can see and change it.", "A <strong>local variable</strong> exists only inside its procedure. A procedure's inputs are local.",
                      "The <strong>scope</strong> of a variable is the part of the program where it can be used.", "Write <code>LOCAL</code> before <code>MAKE</code> to stop a procedure changing a global by accident."]},
        {"type": "quiz", "ask": "What is a local variable?", "options": ["A variable that exists only inside the procedure that uses it", "A variable that every procedure can change", "A variable that holds only words", "A variable that cannot be changed"], "answer": 0,
         "explain": "A local variable lives only while its procedure runs. When the procedure ends, it is gone."},
        {"type": "quiz", "ask": "Which of these is always a local variable?", "options": ["An input name in a TO line, such as :n", "A variable made by MAKE outside every procedure", "The turtle's heading", "The name of a procedure"], "answer": 0,
         "explain": "The inputs in a TO line are local to that procedure. A variable made outside every procedure is global."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"x 5", "TO TEST", "  MAKE \"x 9", "END", "TEST", "PRINT :x"],
         "options": ["9", "5", "0", "A mistake: there is no variable called :x"], "answer": 0,
         "explain": "TEST has no LOCAL, so MAKE changes the global :x. The global :x is 9 afterwards."},
        {"type": "quiz", "ask": "A local variable can still be used after its procedure has ended.", "options": ["True", "False"], "answer": 1,
         "explain": "False. A local variable disappears when its procedure ends. Using it afterwards gives a mistake."},
        {"type": "fill", "ask": "Finish the code so TEST does not change the global :x. The Output panel should show 9, then 5.",
         "code": ["MAKE \"x 5", "TO TEST", "  [[LOCAL]] \"x", "  MAKE \"x 9", "  PRINT :x", "END", "[[TEST]]", "PRINT :x"], "extra": ["MAKE", "GLOBAL"],
         "explain": "LOCAL \"x makes a new local :x, so MAKE \"x 9 does not touch the global one. TEST then prints 9, and the last line prints the global :x, which is still 5."},
        {"type": "code", "title": "Spot the bug: a procedure changes a global",
         "html": "<p>The global <code>:size</code> is 50. The procedure <code>BOX</code> draws a small box of 20, using its own size. After <code>BOX</code>, the Output panel should show <strong>size is 50</strong>.</p>"
                 "<p>Press ▶ Run. It shows <code>size is 20</code>. Fix the bug.</p>",
         "starter": ["MAKE \"size 50", "TO BOX", "  MAKE \"size 20", "  REPEAT 4 [FD :size RT 90]", "END", "BOX", "PRINT SE [size is] :size"],
         "hint": "BOX uses MAKE on :size, so it changes the global one. Add LOCAL \"size before the MAKE.",
         "checks": [VALID, out(["size is 50"], "Prints size is 50", "The Output panel should show size is 50. BOX must not change the global :size."),
                    has(r"\bLOCAL\b", "Uses LOCAL to protect :size", "Add LOCAL \"size at the start of BOX, before the MAKE.")],
         "solution": ["MAKE \"size 50", "TO BOX", "  LOCAL \"size", "  MAKE \"size 20", "  REPEAT 4 [FD :size RT 90]", "END", "BOX", "PRINT SE [size is] :size"]},
        {"type": "code", "title": "Your turn: a score counter",
         "html": "<p>This time you <em>want</em> a global variable. The score must be shared, so it must <strong>not</strong> be local.</p>"
                 "<ol><li>Write a procedure <code>SCORE.UP</code> that adds <strong>10</strong> to <code>:score</code>.</li><li>Run <code>SCORE.UP</code> three times.</li><li>Print the score.</li></ol>"
                 "<p>The Output panel should show <strong>30</strong>.</p>",
         "starter": ["MAKE \"score 0", "; Write TO SCORE.UP here", "", "; Run it three times, then print the score", ""],
         "hint": "TO SCORE.UP, then MAKE \"score :score + 10, then END. Then REPEAT 3 [SCORE.UP] and PRINT :score.",
         "checks": [VALID, proc("SCORE.UP", "Has a procedure SCORE.UP that is run 3 times", "Write TO SCORE.UP ... END, and run it three times.", used=3),
                    lacks(r"\bLOCAL\b", "Does not use LOCAL, because :score must be global", "Take LOCAL out. SCORE.UP has to change the global :score."),
                    out(["30"], "Prints 30", "The Output panel should show 30.")],
         "solution": ["MAKE \"score 0", "TO SCORE.UP", "  MAKE \"score :score + 10", "END", "REPEAT 3 [SCORE.UP]", "PRINT :score"]},
    ],
}

# ---------------------------------------------------------------- Lesson 5: useful functions
L5 = {
    "id": "useful-functions",
    "title": "Useful Functions: Area, Perimeter and Angles",
    "summary": "Write the functions that every shape program needs: perimeter, area and the turning angle, and test them with test cases.",
    "steps": [
        {"type": "learn", "title": "Perimeter and area",
         "html": "<p>Good programmers write a function once and use it again and again. Two of the most useful ones are about shapes.</p>"
                 "<p>The <strong>perimeter</strong> is the distance all the way round a shape. For a rectangle it is 2 × (width + height).</p><!--term-->"
                 "<p>The <strong>area</strong> is how much flat space is inside a shape. For a rectangle it is width × height. For a triangle it is base × height ÷ 2.</p><!--term-->",
         "image": img("logo2-area-perimeter.svg", "A rectangle 80 wide and 50 tall. Its perimeter is the distance round the outside: 2 times (80 + 50), which is 260. Its area is the space inside, shown as a grid of squares: 80 times 50, which is 4000."),
         "code": PERIM + AREA + ["REPEAT 2 [FD 50 RT 90 FD 80 RT 90]", "PRINT SE [Perimeter:] PERIMETER 80 50", "PRINT SE [Area:] AREA 80 50"],
         "after": "<ul><li>Try it. The turtle draws a rectangle, 80 wide and 50 tall.</li><li>The Output panel shows <code>Perimeter: 260</code> and <code>Area: 4000</code>.</li><li>The two functions do not draw anything. They only work out answers, so you can use them for any size.</li></ul>",
         "terms": [{"word": "Perimeter", "say": "The distance all the way round the outside of a shape.", "eg": "2 * (:w + :h)", "mark": "2 * (:w + :h)"},
                   {"word": "Area", "say": "The amount of flat space inside a shape.", "eg": ":w * :h", "mark": ":w * :h"}],
         "cheat": [{"code": "OUTPUT 2 * (:w + :h)", "say": "Perimeter of a rectangle."}, {"code": "OUTPUT :w * :h", "say": "Area of a rectangle."}, {"code": "OUTPUT :b * :h / 2", "say": "Area of a triangle."}]},
        {"type": "learn", "title": "The turning angle",
         "html": "<p>To draw a regular shape, the turtle turns by the same amount at every corner. The full turn all the way round is 360 degrees, so the <strong>turning angle</strong> is 360 divided by the number of sides.</p><!--term-->"
                 "<p>We can write this as a function. Then <code>POLYGON</code> can draw any regular shape, because the function works out the turn for us.</p>",
         "image": img("logo2-angle-for.svg", "The turning angle is 360 divided by the number of sides. A triangle turns 120 at each corner, a square turns 90, a pentagon turns 72, and a hexagon turns 60."),
         "code": ["TO ANGLE.FOR :sides", "  OUTPUT 360 / :sides", "END", "TO POLYGON :sides :len", "  REPEAT :sides [FD :len RT ANGLE.FOR :sides]", "END", "POLYGON 3 80", "POLYGON 5 60", "POLYGON 8 40"],
         "after": "<ul><li>Try it. The turtle draws a triangle, a pentagon and an octagon, one on top of the other.</li><li>Each shape starts and ends at the same place, facing up, so they fit together.</li><li>Brackets are not needed here: <code>RT ANGLE.FOR :sides</code> gives the function just one value.</li></ul>",
         "terms": [{"word": "Turning angle", "say": "The turn at each corner of a regular shape: 360 divided by the number of sides.", "eg": "ANGLE.FOR 5 gives 72"}],
         "cheat": [{"code": "TO ANGLE.FOR :sides\n  OUTPUT 360 / :sides\nEND", "say": "The turn at each corner of a regular shape."}, {"code": "RT ANGLE.FOR :sides", "say": "Turn the right amount for any number of sides."}]},
        {"type": "learn", "title": "Test your functions",
         "html": "<p>A function is only useful if its answers are right. So <strong>test</strong> it. A <strong>test case</strong> is an input where you already know the answer.</p><!--term-->"
                 "<p>Work out the answers by hand <em>before</em> you run the function. Then compare them with what the function gives. If one is different, you have found a bug, and you know which input found it.</p>",
         "image": img("logo2-test-table.svg", "A test table for PERIMETER. Three test cases: PERIMETER 3 4 should give 14, PERIMETER 10 5 should give 30, and PERIMETER 1 1 should give 4. A column called Got is filled in after the function runs, with a tick when it matches the expected answer."),
         "code": PERIM + ["PRINT PERIMETER 3 4", "PRINT PERIMETER 10 5", "PRINT PERIMETER 1 1"],
         "after": "<ul><li>Try it. The Output panel shows 14, 30 and 4.</li><li>Those match the expected answers in the picture, so all three tests pass.</li><li>Choose test cases that are easy to work out in your head, and include a small one such as 1 and 1.</li></ul>",
         "terms": [{"word": "Test case", "say": "An input to try, together with the answer you expect.", "eg": "PERIMETER 3 4 should give 14", "mark": "14"}],
         "cheat": [{"code": "PRINT PERIMETER 3 4", "say": "Test a function: compare the answer with the one you worked out (14)."}],
         "remember": ["The <strong>perimeter</strong> of a rectangle is <code>2 * (:w + :h)</code>. The <strong>area</strong> is <code>:w * :h</code>.", "The <strong>turning angle</strong> of a regular shape is <code>360 / :sides</code>.",
                      "A <strong>test case</strong> is an input with the answer you expect. Work out the answer first, then test.", "One passing test does not prove a function is right. Try several."]},
        {"type": "quiz", "ask": "What turn does a regular shape with 6 sides need at each corner?", "options": ["60", "90", "120", "36"], "answer": 0,
         "explain": "The turning angle is 360 divided by the number of sides: 360 / 6 = 60."},
        {"type": "quiz", "ask": "What is the area of a rectangle that is 8 wide and 5 tall?", "options": ["40", "26", "13", "45"], "answer": 0,
         "explain": "The area is width times height: 8 * 5 = 40. The perimeter would be 2 * (8 + 5) = 26."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["TO ANGLE.FOR :sides", "  OUTPUT 360 / :sides", "END", "PRINT ANGLE.FOR 4", "PRINT ANGLE.FOR 6", "PRINT ANGLE.FOR 10"],
         "options": ["90, then 60, then 36", "4, then 6, then 10", "360, then 360, then 360", "90, then 90, then 90"], "answer": 0,
         "explain": "360 / 4 = 90, 360 / 6 = 60 and 360 / 10 = 36."},
        {"type": "quiz", "ask": "A function that gives the right answer for one test case must be right for every input.", "options": ["True", "False"], "answer": 1,
         "explain": "False. A wrong function can still give the right answer for one input by luck. That is why we use several test cases."},
        {"type": "fill", "ask": "Finish the function for the area of a triangle: base times height, divided by 2.",
         "code": ["TO TRI.AREA :b :h", "  OUTPUT :b * :h [[/]] [[2]]", "END", "PRINT TRI.AREA 6 5"], "extra": ["*", "3"],
         "explain": "The area of a triangle is half of base times height. TRI.AREA 6 5 gives 6 * 5 / 2, which is 15."},
        {"type": "code", "title": "Spot the bug: a function that fails its tests",
         "html": "<p>This function should give back the perimeter of a rectangle. The test cases say that <code>PERIMETER 3 4</code> should be <strong>14</strong> and <code>PERIMETER 10 5</code> should be <strong>30</strong>.</p>"
                 "<p>Press ▶ Run and compare the Output panel with the expected answers. Then fix the function.</p>",
         "starter": ["TO PERIMETER :w :h", "  OUTPUT :w + :h", "END", "PRINT PERIMETER 3 4", "PRINT PERIMETER 10 5"],
         "hint": "The perimeter goes all the way round: two widths and two heights. Multiply the sum by 2, and keep the sum in brackets.",
         "checks": [VALID, reports("PERIMETER", [[[3, 4], 14], [[10, 5], 30], [[1, 1], 4]], "PERIMETER gives the right answers", "PERIMETER 3 4 should give 14. Check the sum after OUTPUT."),
                    out(["14", "30"], "Prints 14, then 30", "The Output panel should show 14, and then 30.")],
         "solution": ["TO PERIMETER :w :h", "  OUTPUT 2 * (:w + :h)", "END", "PRINT PERIMETER 3 4", "PRINT PERIMETER 10 5"]},
        task({"type": "code", "title": "Your turn: ANGLE.FOR and a hexagon",
              "html": "<p>Write the function <code>ANGLE.FOR :sides</code>. It gives back the turning angle for a regular shape with that many sides.</p>"
                      "<p>Then use it to draw a <strong>hexagon</strong> with sides of 50: <code>REPEAT 6 [FD 50 RT ANGLE.FOR 6]</code>.</p>",
              "starter": ["; Write TO ANGLE.FOR :sides here", "", "; Then draw the hexagon", ""],
              "trace": ["REPEAT 6 [FD 50 RT 60]"],
              "hint": "TO ANGLE.FOR :sides, then OUTPUT 360 / :sides, then END.",
              "checks": [VALID, proc("ANGLE.FOR", "Has a function ANGLE.FOR that is used", "Write TO ANGLE.FOR :sides ... END, and use it after RT.", inputs=1, used=1),
                         reports("ANGLE.FOR", [[[3], 120], [[4], 90], [[6], 60], [[8], 45]], "ANGLE.FOR gives the right angles", "ANGLE.FOR 6 should give 60. The turn is 360 divided by :sides."),
                         shape("Draws a hexagon with sides of 50", "Your drawing is not the hexagon yet. Check the number of sides and the length.")],
              "solution": ["TO ANGLE.FOR :sides", "  OUTPUT 360 / :sides", "END", "REPEAT 6 [FD 50 RT ANGLE.FOR 6]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 6: quiz and Shape facts project
PERIM_AREA = PERIM + AREA
FACTS = ["TO SHAPE.FACTS :w :h", "  REPEAT 2 [FD :h RT 90 FD :w RT 90]", "  PRINT SE [Width:] :w", "  PRINT SE [Height:] :h",
         "  PRINT SE [Perimeter:] PERIMETER :w :h", "  PRINT SE [Area:] AREA :w :h", "END"]
L6 = {
    "id": "section-2-quiz-and-project",
    "title": "Section 2 Quiz and Project: Shape Facts",
    "summary": "Check what you know about PRINT, OUTPUT, functions and variables. Then build a program that draws a rectangle and prints its perimeter and area.",
    "steps": [
        {"type": "quiz", "ask": "Which command shows text in the Output panel?", "options": ["PRINT", "OUTPUT", "MAKE", "LOCAL"], "answer": 0,
         "explain": "PRINT shows text in the Output panel. OUTPUT gives a value back from a function, MAKE stores a value, and LOCAL makes a local variable."},
        {"type": "quiz", "ask": "What does a function use to give its answer back?", "options": ["OUTPUT", "PRINT", "SHOW", "TYPE"], "answer": 0,
         "explain": "A function gives its answer back with OUTPUT. PRINT, SHOW and TYPE only display things."},
        {"type": "quiz", "ask": "HALF gives back half of its input. What does PRINT HALF 20 + 4 show?", "options": ["14", "12", "24", "10"], "answer": 0,
         "explain": "HALF takes only the next value, 20, and gives 10. Then Logo adds 4, which gives 14. To halve 24 you would write HALF (20 + 4)."},
        {"type": "quiz", "ask": "The global :x is 5. A procedure runs LOCAL \"x and then MAKE \"x 9. What is the global :x afterwards?", "options": ["5", "9", "0", "There is no :x"], "answer": 0,
         "explain": "LOCAL made a new local :x, so MAKE changed only that one. The global :x is still 5."},
        {"type": "quiz", "ask": "ANGLE.FOR gives 360 divided by its input. What does ANGLE.FOR 8 give back?", "options": ["45", "60", "72", "90"], "answer": 0,
         "explain": "360 / 8 = 45. A regular octagon turns 45 at each corner."},
        {"type": "quiz", "ask": "TYPE starts a new line after it shows something.", "options": ["True", "False"], "answer": 1,
         "explain": "False. TYPE stays on the same line. PRINT is the one that starts a new line."},
        {"type": "learn", "title": "Project: plan Shape facts",
         "html": "<p>Time to put it all together! You will build a program that <strong>draws a rectangle and prints its facts</strong>.</p>"
                 "<p><strong>Step 1: decompose.</strong> There are three jobs: work out the perimeter, work out the area, and draw the shape and print the facts. The first two jobs give back an answer, so they are <strong>functions</strong>. The third does a job, so it is a <strong>command</strong> that uses the two functions.</p>"
                 "<p><strong>Step 2: plan.</strong> The picture is the plan for a rectangle 120 wide and 70 tall, with the output we expect.</p>"
                 "<p><strong>Step 3: build and test.</strong> Write the functions first and test them with PRINT. Then write the main procedure.</p>",
         "image": img("logo2-shape-facts-plan.svg", "The Shape facts plan. Two functions: PERIMETER :w :h gives 2 times (:w + :h), and AREA :w :h gives :w times :h. One command, SHAPE.FACTS :w :h, draws the rectangle and prints four lines. For SHAPE.FACTS 120 70 the Output panel should show Width: 120, Height: 70, Perimeter: 380 and Area: 8400."),
         "code": PERIM + AREA + ["PRINT PERIMETER 120 70", "PRINT AREA 120 70"],
         "after": "<ul><li>Try it. The two functions give 380 and 8400 for a 120 by 70 rectangle. These match the plan.</li></ul>",
         "cheat": [{"code": "REPEAT 2 [FD :h RT 90 FD :w RT 90]", "say": "Draw a rectangle :w wide and :h tall, from its bottom-left corner."}, {"code": "PRINT SE [Area:] AREA :w :h", "say": "Print a label and a function's answer."}]},
        {"type": "fill", "ask": "Finish the code so the Output panel shows: Area: 8400",
         "code": ["TO AREA :w :h", "  [[OUTPUT]] :w * :h", "END", "PRINT SE [Area:] [[AREA]] 120 70"], "extra": ["PRINT", "TYPE"],
         "explain": "AREA gives the answer back with OUTPUT. SE joins the label to the answer, and PRINT shows the line. 120 times 70 is 8400."},
        task({"type": "code", "project": True, "title": "Project part 1: the two functions",
              "html": "<p>Write the two functions from the plan:</p>"
                      "<ul><li><code>PERIMETER :w :h</code> gives back the perimeter of a rectangle.</li><li><code>AREA :w :h</code> gives back the area.</li></ul>"
                      "<p>Test them: print the perimeter, then the area, of a <strong>120 by 70</strong> rectangle. The Output panel should show <strong>380</strong>, then <strong>8400</strong>.</p>",
              "starter": ["; Write TO PERIMETER :w :h here", "", "; Write TO AREA :w :h here", "", "; Test them with 120 and 70", ""],
              "hint": "PERIMETER gives 2 * (:w + :h). AREA gives :w * :h. Both use OUTPUT. Then PRINT PERIMETER 120 70 and PRINT AREA 120 70.",
              "checks": [VALID, reports("PERIMETER", [[[120, 70], 380], [[10, 5], 30], [[1, 1], 4]], "PERIMETER gives back the right answers", "PERIMETER 120 70 should give 380. Check the sum after OUTPUT."),
                         reports("AREA", [[[120, 70], 8400], [[10, 5], 50], [[1, 1], 1]], "AREA gives back the right answers", "AREA 120 70 should give 8400. Check the sum after OUTPUT."),
                         out(["380", "8400"], "Prints 380, then 8400", "The Output panel should show two lines: 380, and then 8400.")],
              "solution": PERIM_AREA + ["PRINT PERIMETER 120 70", "PRINT AREA 120 70"]}, outline="off"),
        task({"type": "code", "project": True, "title": "Project part 2: draw it and print the facts",
              "html": "<p>Your two functions are here. Now write the command <code>SHAPE.FACTS :w :h</code>. It should:</p>"
                      "<ol><li>Draw the rectangle: <code>REPEAT 2 [FD :h RT 90 FD :w RT 90]</code>.</li>"
                      "<li>Print four lines, using <code>SE</code>: <code>Width:</code>, <code>Height:</code>, <code>Perimeter:</code> and <code>Area:</code>, each with its value.</li></ol>"
                      "<p>Use your <code>PERIMETER</code> and <code>AREA</code> functions for the last two lines. On the last line, run <code>SHAPE.FACTS 120 70</code>.</p>"
                      "<p>The Output panel should show: <strong>Width: 120</strong>, <strong>Height: 70</strong>, <strong>Perimeter: 380</strong> and <strong>Area: 8400</strong>.</p>",
              "starter": PERIM_AREA + ["; Write TO SHAPE.FACTS :w :h here", "", "; Run SHAPE.FACTS 120 70", ""],
              "trace": PERIM_AREA + FACTS + ["SHAPE.FACTS 120 70"],
              "hint": "Inside SHAPE.FACTS: the REPEAT line, then four PRINT SE lines. The last two are PRINT SE [Perimeter:] PERIMETER :w :h and PRINT SE [Area:] AREA :w :h.",
              "checks": [VALID, proc("SHAPE.FACTS", "Has a command SHAPE.FACTS with two inputs that is run", "Write TO SHAPE.FACTS :w :h ... END, and run SHAPE.FACTS 120 70 on the last line.", inputs=2, used=1),
                         has(r"\bPERIMETER\s+:\w+\s+:\w+", "SHAPE.FACTS uses PERIMETER with its own :w and :h", "Inside SHAPE.FACTS, use PERIMETER :w :h, so it works for any size.", 2),
                         has(r"\bAREA\s+:\w+\s+:\w+", "SHAPE.FACTS uses AREA with its own :w and :h", "Inside SHAPE.FACTS, use AREA :w :h, so it works for any size.", 2),
                         shape("Draws the rectangle, 120 wide and 70 tall", "Your drawing is not the rectangle from the plan yet. Press Show outline and check it."),
                         out(["Width: 120", "Height: 70", "Perimeter: 380", "Area: 8400"], "Prints the four facts in order", "The Output panel should show four lines: Width, Height, Perimeter and Area, in that order.")],
              "solution": PERIM_AREA + FACTS + ["SHAPE.FACTS 120 70"]}, outline="on"),
        {"type": "learn", "title": "Well done, programmer!",
         "html": "<p>You built a program from small, tested parts, like a real programmer:</p>"
                 "<ul><li>You used <strong>PRINT</strong>, <strong>SE</strong> and the Output panel to show results.</li><li>You wrote <strong>functions</strong> that give back answers with <code>OUTPUT</code>, and used them inside other commands.</li>"
                 "<li>You kept variables <strong>local</strong> or <strong>global</strong> on purpose, and tested your functions with <strong>test cases</strong>.</li></ul>"
                 "<p>Want more? Make <code>SHAPE.FACTS</code> work for a triangle too. You will need <code>TRI.AREA</code>. In Section 3 you will teach your functions to make decisions.</p>"},
    ],
}

data = {"lessons": [L1, L2, L3, L4, L5, L6]}
(ROOT / "section-2.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote section-2.json:", sum(len(l["steps"]) for l in data["lessons"]), "steps")
