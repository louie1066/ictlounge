"""Writes content/python-course-2/notes-4.json: the Section 4 notes page of Python Course 2 (Procedures, Functions and Menus).
Edit this script and run it again (python3 scripts/make_python2_notes4.py); do not hand-edit the JSON.
Code and pseudocode lines stay at 32 characters or fewer (practice boxes are narrower than lesson boxes), so they fit a 390px phone screen.
Cambridge pseudocode has no import, math.sqrt or None, so those parts are Python only (the explain points say so).
RETURNS goes on its own line, as in the Section 4 lessons, so FUNCTION lines fit a phone."""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "content" / "python-course-2" / "notes-4.json"


def img(src, alt, caption=None, height=480):
    out = {"src": f"python-course-2/{src}", "alt": alt, "width": 640, "height": height}
    if caption:
        out["caption"] = caption
    return out


def term(word, say, eg=None, mark=None):
    out = {"term": word, "say": say}
    if eg:
        out["eg"] = eg
    if mark:
        out["mark"] = mark
    return out


def task(level, title, text, starter, solution, pseudo=None, solution_pseudo=None, explain=None):
    out = {"level": level, "title": title, "task": text, "starter": starter, "solution": solution}
    if pseudo:
        out["pseudo"] = pseudo
    if solution_pseudo:
        out["solution_pseudo"] = solution_pseudo
    if explain:
        out["explain"] = explain
    return out


TURN = "# Write the Python here"

concepts = []

# 1. Procedures and parameters ---------------------------------------------------------------
concepts.append({
    "id": "procedures-and-parameters",
    "lesson": "procedures-and-parameters",
    "title": "Procedures and parameters",
    "intro": "<p>A <strong>procedure</strong> is a named block of code that does one job. You write it once with <code>def</code>, then <strong>call</strong> it by its name "
             "whenever you need it. <strong>Parameters</strong> let you send values in, so the same procedure works for different data.</p>",
    "terms": [
        term("Procedure", "A named block of code that does a job. It runs when you call it, and it does not send a value back.", eg="def show_menu():", mark="def"),
        term("Parameter", "A variable in the brackets of a procedure or function. It receives the value that is sent in.", eg="def area(width, height):",
             mark="width, height"),
        term("Argument", "The actual value you send in when you call a procedure or function.", eg="area(5, 3)", mark="5, 3"),
        term("Call", "Run a procedure or function by writing its name and brackets. Pseudocode uses <code>CALL</code> for a procedure.", eg='CALL Greet("Zoe")',
             mark="CALL"),
        term("def", "The Python word that starts a procedure or function. The line ends with a colon and the body is indented.", eg="def greet(name):", mark="def"),
    ],
    "steps": [
        "Start with <code>def</code>, the name, brackets and a colon: <code>def greet():</code>.",
        "Indent the lines that belong to the procedure. This is its body.",
        "Defining a procedure does not run it. It only teaches Python the name.",
        "Call it by writing its name and brackets: <code>greet()</code>. The program jumps to the procedure, runs it, then comes back to the next line.",
        "Put a <strong>parameter</strong> in the brackets to send a value in: <code>def greet(name):</code>.",
        "The <strong>argument</strong> in the call fills the parameter. <code>greet(\"Zoe\")</code> sets <code>name</code> to <code>\"Zoe\"</code>.",
        "With more than one parameter, send the arguments in the same order.",
        "In pseudocode, write <code>PROCEDURE … ENDPROCEDURE</code> and call it with <code>CALL</code>.",
    ],
    "images": [
        img("proc-call.svg", "Calling a procedure. The main program prints Start, then calls greet with Zoe. The program jumps to the procedure, which prints Hi Zoe. "
            "It then goes back to the line after the call and prints End", "The program jumps to the procedure and back again.", height=460),
        img("params-args.svg", "The call greet with the argument Zoe sends the value in. The definition def greet with the parameter name receives it, so name is set to Zoe. "
            "A new call such as greet with Sam makes name equal to Sam", "The argument fills the parameter.", height=450),
    ],
    "example": {
        "title": "a team badge",
        "intro": "<p>Click <strong>Try it</strong>. The same procedure runs twice, with different arguments each time.</p>",
        "code": ["def badge(name, team):", '    print("*" * 12)', "    print(name)", '    print("Team", team)', '    print("*" * 12)', "",
                 'badge("Zoe", 7)', 'badge("Sam", 3)'],
        "pseudo": ["PROCEDURE Badge(Name : STRING,", "                Team : INTEGER)", '  OUTPUT "************"', "  OUTPUT Name", '  OUTPUT "Team ", Team',
                   '  OUTPUT "************"', "ENDPROCEDURE", "", 'CALL Badge("Zoe", 7)', 'CALL Badge("Sam", 3)'],
        "explain": [
            "<code>def badge</code> only teaches Python the procedure. Nothing prints until it is called.",
            "The first call sets <code>name</code> to <code>\"Zoe\"</code> and <code>team</code> to 7. The second call uses new values.",
            "<code>\"*\" * 12</code> repeats the star 12 times.",
        ],
    },
    "mistakes": [
        {"wrong": 'badge(7, "Zoe")',
         "why": "The arguments are in the wrong order, so <code>name</code> becomes 7 and <code>team</code> becomes \"Zoe\".",
         "right": 'badge("Zoe", 7)'},
        {"wrong": 'greet("Zoe")\ndef greet(name):\n    print("Hi", name)',
         "why": "Python reads from the top. The call comes before the <code>def</code>, so Python does not know <code>greet</code> yet (NameError).",
         "right": 'def greet(name):\n    print("Hi", name)\ngreet("Zoe")'},
    ],
    "practice": [
        task("Easy", "Welcome banner",
             "<p>Turn this pseudocode into Python. The banner should print twice.</p>",
             [TURN, ""],
             ["def banner():", '    print("==========")', '    print("Welcome!")', '    print("==========")', "", "banner()", "banner()"],
             pseudo=["PROCEDURE Banner()", '  OUTPUT "=========="', '  OUTPUT "Welcome!"', '  OUTPUT "=========="', "ENDPROCEDURE", "", "CALL Banner()",
                     "CALL Banner()"]),
        task("Medium", "Birthday card",
             "<p>Write a procedure <code>card(name, age)</code> that prints <code>Dear Zoe</code> then <code>Now you are 13</code>. "
             "Call it for Zoe (13) and then for Sam (12).</p>",
             ["# def card(name, age):", ""],
             ["def card(name, age):", '    print("Dear", name)', '    print("Now you are", age)', "", 'card("Zoe", 13)', 'card("Sam", 12)'],
             solution_pseudo=["PROCEDURE Card(Name : STRING,", "               Age : INTEGER)", '  OUTPUT "Dear ", Name', '  OUTPUT "Now you are ", Age',
                              "ENDPROCEDURE", "", 'CALL Card("Zoe", 13)', 'CALL Card("Sam", 12)']),
        task("Challenge", "Box drawer",
             "<p>Write a procedure <code>box(w, h)</code> that prints a box of <code>#</code> signs, <code>w</code> wide and <code>h</code> tall. "
             "Ask for the width and height, then call it. Test it: 4 and 2 give two lines of <code>####</code>.</p>",
             ["# def box(w, h):", ""],
             ["def box(w, h):", "    for row in range(h):", '        print("#" * w)', "", 'w = int(input("Width: "))', 'h = int(input("Height: "))', "box(w, h)"],
             solution_pseudo=["PROCEDURE Box(W : INTEGER,", "              H : INTEGER)", "  FOR Row ← 1 TO H", '    Line ← ""', "    FOR C ← 1 TO W",
                              '      Line ← Line & "#"', "    NEXT C", "    OUTPUT Line", "  NEXT Row", "ENDPROCEDURE", "", "INPUT W", "INPUT H", "CALL Box(W, H)"],
             explain="<p>The parameters <code>w</code> and <code>h</code> control the loop. Pseudocode has no <code>*</code> for strings, so it adds one "
                     "<code>#</code> at a time with <code>&amp;</code>.</p>"),
    ],
    "remember": [
        "A <strong>procedure</strong> is a named block of code. It does a job and does not send a value back.",
        "A <strong>parameter</strong> is in the <code>def</code> line. An <strong>argument</strong> is the value you send when you call it.",
        "Send the arguments in the same order as the parameters.",
    ],
})

# 2. Functions and return values -------------------------------------------------------------
concepts.append({
    "id": "functions-and-return-values",
    "lesson": "functions-and-return-values",
    "title": "Functions and return values",
    "intro": "<p>A <strong>function</strong> is like a procedure, but it sends a value back with <code>return</code>. The program can store that value, print it, "
             "or use it in a sum or an <code>if</code>.</p>",
    "terms": [
        term("Function", "A named block of code that does a job and sends a value back with <code>return</code>.", eg="return total", mark="return"),
        term("Return value", "The value that a function sends back to the code that called it.", eg="return total", mark="total"),
        term("return", "Sends a value back from a function and ends the function straight away.", eg="return w * h", mark="return"),
        term("None", "What a Python function gives back when it has no <code>return</code>. It means no value."),
        term("RETURNS", "In a pseudocode <code>FUNCTION</code> line, gives the data type of the value sent back.", eg="RETURNS INTEGER", mark="RETURNS"),
    ],
    "steps": [
        "Write a function like a procedure, with <code>def</code>, a name and parameters.",
        "Work out the answer, then send it back with <code>return</code>.",
        "<code>return</code> ends the function. Lines after it in the function do not run.",
        "Catch the value when you call it. <code>a = area(3, 4)</code> stores 12 in <code>a</code>.",
        "<code>print</code> only shows a value. <code>return</code> hands it back, so the program can use it.",
        "A function can return <code>True</code> or <code>False</code>, so the call can go straight into an <code>if</code>.",
        "In pseudocode, write <code>FUNCTION</code>, then <code>RETURNS</code> and the data type. Send the answer back with <code>RETURN</code> and end with "
        "<code>ENDFUNCTION</code>.",
        "A pseudocode function is used inside a line, such as <code>A ← Area(3, 4)</code>. Only procedures use <code>CALL</code>.",
    ],
    "images": [
        img("proc-vs-func.svg", "Two panels. A procedure such as show_total prints Total 5 on the screen and sends nothing back. A function such as double returns 10, "
            "a value that comes back to the program so it can be used", "A procedure does a job. A function sends a value back.", height=460),
        img("return-flow.svg", "The call a equals area with 3 and 4 sends 3 and 4 into the function. The function works out w times h and returns 12. "
            "The value 12 comes back and is stored in a", "The return value comes back to where the call was.", height=420),
        img("print-vs-return.svg", "Two panels. With print, the function shows 10 on the screen but the variable y is None, so the answer is lost. "
            "With return, nothing is shown, but y is 10 and the program can use it", "print shows a value. return hands it back.", height=450),
        img("bool-function.svg", "The call is_even with 6 runs a function that returns n mod 2 equals 0, which is True. The if test uses that True, so the program "
            "prints Even. If the function returned False it would print Odd", "A True or False function fits straight into an if.", height=400),
    ],
    "example": {
        "title": "total cost",
        "intro": "<p>Click <strong>Try it</strong>. Type a price of <code>2.50</code> and <code>4</code> tickets.</p>",
        "code": ["def cost(price, qty):", "    return price * qty", "", 'p = float(input("Price: "))', 'q = int(input("How many: "))', "total = cost(p, q)",
                 'print(f"Total: ${total:.2f}")'],
        "pseudo": ["FUNCTION Cost(Price : REAL,", "              Qty : INTEGER)", "    RETURNS REAL", "  RETURN Price * Qty", "ENDFUNCTION", "", "INPUT P",
                   "INPUT Q", "Total ← Cost(P, Q)", 'OUTPUT "Total: ", Total'],
        "explain": [
            "<code>cost(p, q)</code> runs the function. The returned value is stored in <code>total</code>.",
            "The function does not print. The main program decides what to do with the answer.",
            "Exam pseudocode writes <code>RETURNS REAL</code> on the same line as the name. Here it is split so it fits on a phone.",
        ],
    },
    "mistakes": [
        {"wrong": "def cost(price, qty):\n    print(price * qty)",
         "why": "This shows the answer but sends back <code>None</code>, so <code>total</code> holds no number.",
         "right": "def cost(price, qty):\n    return price * qty"},
        {"wrong": "cost(p, q)\nprint(total)",
         "why": "Nothing catches the returned value, so it is lost and <code>total</code> was never made (NameError).",
         "right": "total = cost(p, q)\nprint(total)"},
    ],
    "practice": [
        task("Easy", "Rectangle area",
             "<p>Turn this pseudocode into Python. It should output <code>Area: 15</code>.</p>",
             [TURN, ""],
             ["def area(w, h):", "    return w * h", "", "a = area(5, 3)", 'print("Area:", a)'],
             pseudo=["FUNCTION Area(W : INTEGER,", "              H : INTEGER)", "    RETURNS INTEGER", "  RETURN W * H", "ENDFUNCTION", "", "A ← Area(5, 3)",
                     'OUTPUT "Area: ", A']),
        task("Medium", "Celsius to Fahrenheit",
             "<p>Write a function <code>to_f(c)</code> that returns <code>c * 9 / 5 + 32</code>. Ask for a temperature in °C and output it in °F. "
             "Test it: 100 gives <code>212.0</code> and 0 gives <code>32.0</code>.</p>",
             ["# def to_f(c):", ""],
             ["def to_f(c):", "    return c * 9 / 5 + 32", "", 'c = float(input("Celsius: "))', "f = to_f(c)", 'print("Fahrenheit:", f)'],
             solution_pseudo=["FUNCTION ToF(C : REAL)", "    RETURNS REAL", "  RETURN C * 9 / 5 + 32", "ENDFUNCTION", "", "INPUT C", "F ← ToF(C)",
                              'OUTPUT "Fahrenheit: ", F']),
        task("Challenge", "Is it a teen?",
             "<p>Write a function <code>is_teen(age)</code> that returns <code>True</code> for ages 13 to 19 and <code>False</code> for any other age. "
             "Use it in an <code>if</code> to output <code>Teen</code> or <code>Not a teen</code>. Test it with 12, 13, 19 and 20.</p>",
             ["# def is_teen(age):", ""],
             ["def is_teen(age):", "    return 13 <= age <= 19", "", 'age = int(input("Age: "))', "if is_teen(age):", '    print("Teen")', "else:",
              '    print("Not a teen")'],
             solution_pseudo=["FUNCTION IsTeen(Age : INTEGER)", "    RETURNS BOOLEAN", "  RETURN Age >= 13 AND Age <= 19", "ENDFUNCTION", "", "INPUT Age",
                              "IF IsTeen(Age) = TRUE", "  THEN", '    OUTPUT "Teen"', "  ELSE", '    OUTPUT "Not a teen"', "ENDIF"],
             explain="<p>The comparison is already <code>True</code> or <code>False</code>, so the function can return it straight away. "
                     "No <code>if</code> is needed inside the function.</p>"),
    ],
    "remember": [
        "A <strong>function</strong> sends a value back with <code>return</code>.",
        "A function with no <code>return</code> gives back <code>None</code>.",
        "A function can return <code>True</code> or <code>False</code>, so you can use it in an <code>if</code>.",
    ],
})

# 3. Local and global variables --------------------------------------------------------------
concepts.append({
    "id": "local-and-global-variables",
    "lesson": "local-and-global-variables",
    "title": "Local and global variables",
    "intro": "<p>Where you make a variable decides where it can be used. This is called its <strong>scope</strong>. A variable made inside a function is "
             "<strong>local</strong>. A variable made outside every function is <strong>global</strong>.</p>",
    "terms": [
        term("Local variable", "A variable made inside a procedure or function. It can only be used there."),
        term("Global variable", "A variable made outside every procedure and function. All of the program can use it."),
        term("Scope", "The part of a program where a variable can be used."),
        term("NameError", "The error you get when you use a name Python does not know, such as a local variable outside its function.",
             eg="name 'left' is not defined", mark="not defined"),
    ],
    "steps": [
        "A variable made inside a function is <strong>local</strong>. It is made when the function runs and is gone when it ends.",
        "Code outside the function cannot see a local variable. Trying gives a <strong>NameError</strong>.",
        "A variable made outside all functions is <strong>global</strong>. Functions can read it.",
        "If a function sets a variable with the same name, Python makes a new local one. The global one does not change.",
        "Lots of global variables make a program hard to test, because any part could change them.",
        "The better way: send values in as parameters and <code>return</code> the answer.",
        "In pseudocode, a variable declared inside a procedure or function is local. One declared in the main program is global.",
    ],
    "images": [
        img("local-global.svg", "A large box for the whole program holds the global variable score equal to 10. Inside it a smaller box for the function show holds "
            "the local variable bonus equal to 5. The function can read score. Code outside the function that prints bonus gives a NameError, because bonus is only "
            "inside show", "A local variable stays inside its function.", height=480),
        img("same-name.svg", "Two separate boxes both called x. The global x holds 1. The local x inside the function f holds 5. The function prints 5. After the "
            "function ends, printing x shows 1, because the global x never changed", "Same name, two different variables.", height=460),
    ],
    "example": {
        "title": "values in, values out",
        "intro": "<p>Click <strong>Try it</strong>. Then add <code>print(left)</code> as the last line and run it again to see the NameError.</p>",
        "code": ["lives = 3    # global", "", "def lose_life(n):", "    left = n - 1    # local", "    return left", "", "lives = lose_life(lives)",
                 'print("Lives:", lives)', "lives = lose_life(lives)", 'print("Lives:", lives)'],
        "pseudo": ["DECLARE Lives : INTEGER", "", "FUNCTION LoseLife(N : INTEGER)", "    RETURNS INTEGER", "  DECLARE Left : INTEGER", "  Left ← N - 1",
                   "  RETURN Left", "ENDFUNCTION", "", "Lives ← 3", "Lives ← LoseLife(Lives)", 'OUTPUT "Lives: ", Lives'],
        "explain": [
            "<code>lives</code> is global. <code>n</code> and <code>left</code> are local to <code>lose_life</code>.",
            "The value of <code>lives</code> goes in as an argument, and the answer comes back with <code>return</code>.",
            "<code>left</code> is gone when the function ends, so <code>print(left)</code> outside it gives a NameError.",
        ],
    },
    "mistakes": [
        {"wrong": "def setup():\n    total = 0\nsetup()\nprint(total)",
         "why": "<code>total</code> is local to <code>setup</code>, so the main program cannot see it (NameError).",
         "right": "def setup():\n    return 0\ntotal = setup()\nprint(total)"},
        {"wrong": "def add(n):\n    score = score + n",
         "why": "Setting <code>score</code> inside the function makes it local, so Python cannot read it first (UnboundLocalError).",
         "right": "def add(score, n):\n    return score + n"},
    ],
    "practice": [
        task("Easy", "Fix the NameError",
             "<p>This program crashes with a NameError. Fix it so the function returns the answer and the main program prints <code>Double: 14</code>.</p>",
             ["def double(n):", "    ans = n * 2", "", "double(7)", 'print("Double:", ans)'],
             ["def double(n):", "    ans = n * 2", "    return ans", "", "ans = double(7)", 'print("Double:", ans)'],
             explain="<p>The <code>ans</code> inside the function is local. The main program needs its own <code>ans</code>, which catches the returned value.</p>"),
        task("Medium", "Same name, two boxes",
             "<p>Run this program. It prints <code>In f: 5</code> then <code>Out: 1</code>. Change it so the main program stores what <code>f()</code> returns "
             "in <code>x</code>, so the last line prints <code>Out: 5</code>.</p>",
             ["x = 1", "", "def f():", "    x = 5", '    print("In f:", x)', "", "f()", 'print("Out:", x)'],
             ["x = 1", "", "def f():", "    x = 5", '    print("In f:", x)', "    return x", "", "x = f()", 'print("Out:", x)'],
             explain="<p>The <code>x</code> inside <code>f</code> is local. Changing it does not touch the global <code>x</code> until you store the returned value.</p>"),
        task("Challenge", "Values in, values out",
             "<p>Write a function <code>add(total, price)</code> that returns the new total. Ask for 3 prices, add each one with <code>add</code>, "
             "then output the total with 2 decimal places. Test it: 1.50, 2 and 0.25 give <code>Total: $3.75</code>.</p>",
             ["# def add(total, price):", ""],
             ["def add(total, price):", "    return total + price", "", "total = 0", "for i in range(3):", '    p = float(input("Price: "))', "    total = add(total, p)",
              'print(f"Total: ${total:.2f}")'],
             solution_pseudo=["FUNCTION Add(T : REAL, P : REAL)", "    RETURNS REAL", "  RETURN T + P", "ENDFUNCTION", "", "Total ← 0", "FOR I ← 1 TO 3", "  INPUT P",
                              "  Total ← Add(Total, P)", "NEXT I", 'OUTPUT "Total: ", Total'],
             explain="<p>The function never changes a global variable. The total goes in, and the new total comes back.</p>"),
    ],
    "remember": [
        "A <strong>local</strong> variable is made inside a procedure or function and only works there.",
        "A <strong>global</strong> variable is made outside them and the whole program can use it.",
        "Send values in as parameters and keep the answer that comes back.",
    ],
})

# 4. Library routines ------------------------------------------------------------------------
concepts.append({
    "id": "library-routines",
    "lesson": "library-routines",
    "title": "Library routines",
    "intro": "<p>Python comes with ready-made routines that other programmers have written and tested. These are <strong>library routines</strong>. "
             "Some, like <code>round()</code>, work straight away. Others live in a <strong>module</strong> that you <code>import</code> first.</p>",
    "terms": [
        term("Library routine", "A ready-made procedure or function that is saved in a library, so you can use it without writing it.", eg="random.randint(1, 6)",
             mark="randint"),
        term("import", "Brings a library into your program so you can use its routines. Put it at the top.", eg="import random", mark="import"),
        term("Module", "A Python file of ready-made routines, such as <code>random</code> or <code>math</code>.", eg="math.sqrt(16)", mark="math"),
        term("random.randint()", "Gives a random whole number between two values. Both end values can come up.", eg="random.randint(1, 6)", mark="1, 6"),
        term("RANDOM", "Gives a random number between 0 and 1.", eg="RANDOM()", mark="RANDOM"),
        term("ROUND", "Rounds a number to a set number of decimal places.", eg="ROUND(3.456, 2)", mark="ROUND"),
    ],
    "steps": [
        "Routines such as <code>print()</code>, <code>len()</code>, <code>round()</code> and <code>max()</code> need no import.",
        "For a module, write <code>import random</code> or <code>import math</code> at the top of the program.",
        "Call a module routine with the module name, a dot and the routine: <code>random.randint(1, 6)</code>.",
        "<code>random.randint(1, 6)</code> can give 1, 6 or any whole number between them.",
        "<code>round(x, 2)</code> rounds to 2 decimal places. <code>math.sqrt(x)</code> gives the square root.",
        "Cambridge pseudocode has <code>RANDOM()</code>, which gives a number from 0 to 1, and <code>ROUND(x, places)</code>. It has no import and no square root.",
        "For a dice roll, pseudocode uses <code>ROUND(RANDOM() * 5, 0) + 1</code>.",
    ],
    "images": [
        img("library-routines.svg", "A library box holds ready-made routines: random.randint for a dice number, math.sqrt for a square root and round to tidy a number. "
            "A program imports random, calls random.randint with 1 and 6 and prints a number such as 4. You use library routines but do not write them",
            "You use library routines. You don't write them.", height=480),
    ],
    "example": {
        "title": "a dice game",
        "intro": "<p>Click <strong>Try it</strong> a few times. You get new dice each time.</p>",
        "code": ["import random", "", "r1 = random.randint(1, 6)", "r2 = random.randint(1, 6)", 'print("Dice:", r1, r2)', "total = r1 + r2", 'print("Total:", total)',
                 "if r1 == r2:", '    print("Double! Roll again")'],
        "pseudo": ["R1 ← ROUND(RANDOM() * 5, 0) + 1", "R2 ← ROUND(RANDOM() * 5, 0) + 1", 'OUTPUT "Dice: ", R1, " ", R2', "Total ← R1 + R2",
                   'OUTPUT "Total: ", Total', "IF R1 = R2", "  THEN", '    OUTPUT "Double! Roll again"', "ENDIF"],
        "explain": [
            "<code>import random</code> must run before any line that uses <code>random.</code>.",
            "Each call to <code>randint</code> gives a new number.",
            "Pseudocode makes a 1 to 6 roll from <code>RANDOM()</code>, which gives a decimal from 0 to 1.",
        ],
    },
    "mistakes": [
        {"wrong": "x = random.randint(1, 6)",
         "why": "There is no <code>import random</code> at the top, so Python gives a NameError.",
         "right": "import random\nx = random.randint(1, 6)"},
        {"wrong": "x = randint(1, 6)",
         "why": "Without <code>random.</code> in front, Python does not know where <code>randint</code> lives.",
         "right": "x = random.randint(1, 6)"},
    ],
    "practice": [
        task("Easy", "Coin flip",
             "<p>Use <code>random.randint(1, 2)</code>. Output <code>Heads</code> for 1 and <code>Tails</code> for 2. Run it a few times.</p>",
             ["import random", ""],
             ["import random", "", "flip = random.randint(1, 2)", "if flip == 1:", '    print("Heads")', "else:", '    print("Tails")'],
             solution_pseudo=["Flip ← ROUND(RANDOM(), 0) + 1", "IF Flip = 1", "  THEN", '    OUTPUT "Heads"', "  ELSE", '    OUTPUT "Tails"', "ENDIF"]),
        task("Medium", "Square roots",
             "<p>Ask for a number. Output its square root rounded to 2 decimal places, using <code>math.sqrt()</code> and <code>round()</code>. "
             "Test it: 2 gives <code>1.41</code> and 49 gives <code>7.0</code>.</p>",
             ["import math", ""],
             ["import math", "", 'n = float(input("Number: "))', "root = math.sqrt(n)", 'print("Root:", round(root, 2))'],
             explain="<p>Cambridge pseudocode has no square root routine, so this task is Python only.</p>"),
        task("Challenge", "Guess the number",
             "<p>The computer picks a number from 1 to 10. Keep asking until the user guesses it, saying <code>Too high</code> or <code>Too low</code> each time. "
             "Then output <code>Got it in</code> and the number of guesses.</p>",
             ["import random", ""],
             ["import random", "", "secret = random.randint(1, 10)", "tries = 0", "while True:", '    g = int(input("Guess: "))', "    tries = tries + 1",
              "    if g == secret:", "        break", "    if g > secret:", '        print("Too high")', "    else:", '        print("Too low")',
              'print("Got it in", tries)'],
             solution_pseudo=["S ← ROUND(RANDOM() * 9, 0) + 1", "Tries ← 0", "REPEAT", "  INPUT G", "  Tries ← Tries + 1", "  IF G > S", "    THEN",
                              '      OUTPUT "Too high"', "  ENDIF", "  IF G < S", "    THEN", '      OUTPUT "Too low"', "  ENDIF", "UNTIL G = S",
                              'OUTPUT "Got it in ", Tries'],
             explain="<p>The secret is picked once, before the loop. If it were inside the loop, it would change after every guess.</p>"),
    ],
    "remember": [
        "A <strong>library routine</strong> is ready-made code. You use it without writing it.",
        "<code>import random</code> opens the library. Then call <code>random.randint(1, 6)</code>.",
        "<code>round()</code>, <code>max()</code> and <code>math.sqrt()</code> are routines you can use too.",
    ],
})

# 5. Menus and maintainable programs ---------------------------------------------------------
concepts.append({
    "id": "menus-and-maintainable-programs",
    "lesson": "menus-and-maintainable-programs",
    "title": "Menus and maintainable programs",
    "intro": "<p>A <strong>menu</strong> lets the user pick what the program does next. A loop shows it again after each choice, and each choice calls its own "
             "procedure or function. Splitting a program up like this also makes it <strong>maintainable</strong>: easy to read, test and change.</p>",
    "terms": [
        term("Menu", "A list of choices shown to the user. The program runs the part of the code that matches the choice."),
        term("Menu loop", "A loop that shows the menu again after each choice, until the user chooses to quit."),
        term("CASE OF", "Picks one of many choices, like an if/elif ladder.", eg="CASE OF Choice", mark="CASE OF"),
        term("OTHERWISE", "The CASE choice used when nothing else matches, like else.", eg='OTHERWISE OUTPUT "No"', mark="OTHERWISE"),
        term("Maintainable program", "A program that is easy to read, test and change later, for example by using procedures, meaningful names and comments."),
        term("Meaningful name", "A name that says what a variable or procedure holds or does, such as <code>total</code> instead of <code>x</code>.",
             eg="tax_rate", mark="tax_rate"),
        term("Comment", "A note in the code after <code>#</code> in Python or <code>//</code> in pseudocode. The computer ignores it, so it only helps people "
             "read the code.", eg="# 15% tax", mark="#"),
        term("CONSTANT", "Gives a name to a value that never changes.", eg="CONSTANT Rate ← 3", mark="CONSTANT"),
    ],
    "steps": [
        "Print the choices, each with a number.",
        "Ask for the choice as text. Then a wrong key such as <code>x</code> cannot crash the program.",
        "Use <code>if</code> and <code>elif</code> to run the code for each choice. Pseudocode uses <code>CASE OF</code>.",
        "Add an <code>else</code> (pseudocode <code>OTHERWISE</code>) for choices that are not on the menu.",
        "Put the menu in a <code>while True</code> loop, and leave with <code>break</code> when the user quits.",
        "Give each choice its own procedure or function, so the loop stays short and easy to read.",
        "Make it maintainable: meaningful names, a comment for anything unclear, and constants for fixed values such as a tax rate.",
    ],
    "images": [
        img("menu-flow.svg", "A menu loop. The program shows the menu, asks for a choice, then a decision picks the path. Choice 1 calls add_item, choice 2 calls "
            "show_bill, and both go back to show the menu again. Choice 3 quits and the program ends", "Each choice runs its own procedure, then the menu shows again.",
            height=490),
        img("maintainable-code.svg", "Two panels. Hard to maintain code uses names like x, y and z, an unexplained 0.15 and copies the same lines again and again. "
            "Easy to maintain code uses meaningful names, a comment, a constant for the tax rate and a function that can be reused",
            "Meaningful names, comments and constants make code easy to change.", height=430),
    ],
    "example": {
        "title": "a piggy bank",
        "intro": "<p>Click <strong>Try it</strong>. Choose <code>1</code> and add <code>5</code>, then try <code>2</code>, <code>x</code> and <code>3</code>.</p>",
        "code": ["def show_menu():", '    print("1 Add money")', '    print("2 Show balance")', '    print("3 Quit")', "", "def add(bank):",
                 '    amt = float(input("Add: "))', "    return bank + amt", "", "def show(bank):", '    print(f"Bank: ${bank:.2f}")', "", "bank = 0", "while True:",
                 "    show_menu()", '    choice = input("Choice: ")', '    if choice == "1":', "        bank = add(bank)", '    elif choice == "2":', "        show(bank)",
                 '    elif choice == "3":', "        break", "    else:", '        print("Pick 1-3")', 'print("Goodbye")'],
        "pseudo": ["PROCEDURE ShowMenu()", '  OUTPUT "1 Add money"', '  OUTPUT "2 Show balance"', '  OUTPUT "3 Quit"', "ENDPROCEDURE", "", "Bank ← 0", "REPEAT",
                   "  CALL ShowMenu()", "  INPUT Choice", "  CASE OF Choice", "    1 : INPUT Amt", "        Bank ← Bank + Amt", '    2 : OUTPUT "Bank: ", Bank',
                   '    3 : OUTPUT "Goodbye"', '    OTHERWISE OUTPUT "Pick 1-3"', "  ENDCASE", "UNTIL Choice = 3"],
        "explain": [
            "Each pass of the loop shows the menu, reads a choice and runs one branch.",
            "Choice 1 calls a function that returns the new balance. Choice 2 calls a procedure that only shows it.",
            "Pseudocode uses <code>CASE OF</code> with <code>OTHERWISE</code> for anything else, and <code>REPEAT … UNTIL</code> for the loop.",
        ],
    },
    "mistakes": [
        {"wrong": "if choice == 1:",
         "why": "<code>input()</code> gives text, so <code>\"1\"</code> is never equal to the number 1.",
         "right": 'if choice == "1":'},
        {"wrong": "t = p + p * 0.15",
         "why": "Nobody can tell what <code>t</code>, <code>p</code> or 0.15 mean, and the tax rate is hard to change later.",
         "right": "TAX = 0.15  # 15% tax\ntotal = price + price * TAX"},
    ],
    "practice": [
        task("Easy", "Two-choice menu",
             "<p>Turn this pseudocode into Python. Test it with 1, 2 and 7.</p>",
             [TURN, ""],
             ['print("1 Say hello")', 'print("2 Say goodbye")', 'choice = input("Choice: ")', 'if choice == "1":', '    print("Hello!")', 'elif choice == "2":',
              '    print("Goodbye!")', "else:", '    print("Pick 1-2")'],
             pseudo=['OUTPUT "1 Say hello"', 'OUTPUT "2 Say goodbye"', "INPUT Choice", "CASE OF Choice", '  1 : OUTPUT "Hello!"', '  2 : OUTPUT "Goodbye!"',
                     '  OTHERWISE OUTPUT "Pick 1-2"', "ENDCASE"]),
        task("Medium", "Tidy this code",
             "<p>This program works, but it is hard to maintain. Rewrite it with meaningful names, a constant for the tax rate and a comment. "
             "It must still print <code>Total: $23.00</code> for a price of 20.</p>",
             ['p = float(input("Price: "))', "t = p + p * 0.15", 'print(f"Total: ${t:.2f}")'],
             ["TAX_RATE = 0.15  # 15% tax", "", 'price = float(input("Price: "))', "tax = price * TAX_RATE", "total = price + tax", 'print(f"Total: ${total:.2f}")'],
             solution_pseudo=["CONSTANT TaxRate ← 0.15", "// 15% tax added to the price", "INPUT Price", "Tax ← Price * TaxRate", "Total ← Price + Tax",
                              'OUTPUT "Total: ", Total'],
             explain="<p>Constants are written in capitals in Python. If the tax rate changes, only one line needs changing.</p>"),
        task("Challenge", "Converter menu",
             "<p>Make a menu: <code>1 C to F</code>, <code>2 F to C</code>, <code>3 Quit</code>. Write a function for each conversion: <code>to_f(c)</code> returns "
             "<code>c * 9 / 5 + 32</code> and <code>to_c(f)</code> returns <code>(f - 32) * 5 / 9</code>. Repeat the menu until 3, then output <code>Bye</code>. "
             "Test it: 1 then 100 gives <code>F: 212.0</code>, and 2 then 212 gives <code>C: 100.0</code>.</p>",
             ["# 1 C to F, 2 F to C, 3 Quit", ""],
             ["def to_f(c):", "    return c * 9 / 5 + 32", "", "def to_c(f):", "    return (f - 32) * 5 / 9", "", "while True:", '    print("1 C to F")',
              '    print("2 F to C")', '    print("3 Quit")', '    choice = input("Choice: ")', '    if choice == "1":', '        c = float(input("C: "))',
              '        print("F:", to_f(c))', '    elif choice == "2":', '        f = float(input("F: "))', '        print("C:", to_c(f))', '    elif choice == "3":',
              "        break", "    else:", '        print("Pick 1-3")', 'print("Bye")'],
             explain="<p>Each conversion is its own function, so you can test <code>to_f</code> and <code>to_c</code> on their own before you add the menu.</p>"),
    ],
    "remember": [
        "A <strong>menu</strong> shows choices. A loop repeats it until the user chooses to quit.",
        "A <strong>maintainable</strong> program is easy to read, test and change.",
        "Use procedures, meaningful names, comments and constants to make a program maintainable.",
    ],
})

# 6. Logic gates as functions ----------------------------------------------------------------
concepts.append({
    "id": "logic-gates-as-functions",
    "lesson": "logic-gates-as-functions",
    "title": "Logic gates as functions",
    "intro": "<p>A <strong>logic gate</strong> takes inputs of 1 or 0 and gives one output. A gate turns its inputs into one answer, so it is a good job for a "
             "function. A <strong>truth table</strong> shows the output for every possible input.</p>",
    "terms": [
        term("Logic gate", "A tiny part that takes one or two inputs, each 1 or 0, and gives one output."),
        term("Truth table", "A table that lists every possible set of inputs and the output each one gives."),
        term("AND gate", "Gives 1 only when both inputs are 1."),
        term("OR gate", "Gives 1 when at least one input is 1."),
        term("NOT gate", "Gives the opposite of its input."),
    ],
    "steps": [
        "List every possible input. 1 input gives 2 rows, 2 inputs give 4 rows and 3 inputs give 8 rows.",
        "<strong>AND</strong> gives 1 only when both inputs are 1.",
        "<strong>OR</strong> gives 1 when at least one input is 1.",
        "<strong>NOT</strong> flips its input: 1 becomes 0 and 0 becomes 1.",
        "Write each gate as a function that takes 0s and 1s and returns 1 or 0.",
        "Two nested loops over 0 and 1 call the function for every pair, which prints the whole truth table.",
        "Pseudocode has <code>AND</code>, <code>OR</code> and <code>NOT</code> for conditions, so a gate function can use them in an <code>IF</code>.",
    ],
    "images": [
        img("truth-table-rows.svg", "Three panels showing every combination of inputs. One input has 2 rows. Two inputs have 4 rows. Three inputs have 8 rows. "
            "Each extra input doubles the number of rows", "Each extra input doubles the rows.", height=440),
        img("logic-gates.svg", "Three logic gates with their truth tables. The AND gate gives 1 only when both inputs are 1. The OR gate gives 1 when at least one "
            "input is 1. The NOT gate gives the opposite of its input", "AND, OR and NOT with their truth tables.", height=450),
        img("gate-function.svg", "The function and_gate takes inputs a and b, each 0 or 1, and returns 1 or 0. Two nested loops call it for every pair of inputs. "
            "The screen shows four rows: 0 0 0, 0 1 0, 1 0 0 and 1 1 1", "Two loops call the gate for every pair of inputs.", height=460),
    ],
    "example": {
        "title": "an AND gate",
        "intro": "<p>Click <strong>Try it</strong>. The program prints the AND truth table.</p>",
        "code": ["def and_gate(a, b):", "    if a == 1 and b == 1:", "        return 1", "    return 0", "", 'print("A B Out")', "for a in range(2):",
                 "    for b in range(2):", "        out = and_gate(a, b)", "        print(a, b, out)"],
        "pseudo": ["FUNCTION AndGate(A : INTEGER,", "                 B : INTEGER)", "    RETURNS INTEGER", "  IF A = 1 AND B = 1", "    THEN", "      RETURN 1",
                   "    ELSE", "      RETURN 0", "  ENDIF", "ENDFUNCTION", "", 'OUTPUT "A B Out"', "FOR A ← 0 TO 1", "  FOR B ← 0 TO 1", "    Out ← AndGate(A, B)",
                   '    OUTPUT A, " ", B, " ", Out', "  NEXT B", "NEXT A"],
        "explain": [
            "The last <code>return 0</code> only runs if the <code>if</code> is False, because <code>return</code> ends the function.",
            "<code>range(2)</code> gives 0 then 1, so the two loops make all 4 rows.",
            "Change <code>and_gate</code> and the same loops print the table for another gate.",
        ],
    },
    "mistakes": [
        {"wrong": "if a == 1 or b == 1:\n    return 1",
         "why": "This is OR, not AND. It gives 1 when only one input is 1.",
         "right": "if a == 1 and b == 1:\n    return 1"},
        {"wrong": "for a in range(1):",
         "why": "<code>range(1)</code> only gives 0, so half of the rows are missing.",
         "right": "for a in range(2):"},
    ],
    "practice": [
        task("Easy", "OR gate",
             "<p>Turn this function into Python. Then use two loops, like the example, to print its truth table.</p>",
             [TURN, ""],
             ["def or_gate(a, b):", "    if a == 1 or b == 1:", "        return 1", "    return 0", "", "for a in range(2):", "    for b in range(2):",
              "        out = or_gate(a, b)", "        print(a, b, out)"],
             pseudo=["FUNCTION OrGate(A : INTEGER,", "                B : INTEGER)", "    RETURNS INTEGER", "  IF A = 1 OR B = 1", "    THEN", "      RETURN 1",
                     "    ELSE", "      RETURN 0", "  ENDIF", "ENDFUNCTION"]),
        task("Medium", "NOT gate",
             "<p>Write a function <code>not_gate(a)</code> that returns the opposite of <code>a</code>. Print a truth table with a heading "
             "<code>A Out</code> and 2 rows.</p>",
             ["# def not_gate(a):", ""],
             ["def not_gate(a):", "    if a == 1:", "        return 0", "    return 1", "", 'print("A Out")', "for a in range(2):", "    print(a, not_gate(a))"],
             solution_pseudo=["FUNCTION NotGate(A : INTEGER)", "    RETURNS INTEGER", "  IF A = 1", "    THEN", "      RETURN 0", "    ELSE", "      RETURN 1",
                              "  ENDIF", "ENDFUNCTION", "", 'OUTPUT "A Out"', "FOR A ← 0 TO 1", '  OUTPUT A, " ", NotGate(A)', "NEXT A"]),
        task("Challenge", "NOT AND",
             "<p>Write <code>and_gate(a, b)</code> and <code>not_gate(a)</code>. Then write <code>nand(a, b)</code>, which sends the AND answer into "
             "<code>not_gate</code> and returns the result. Print its 4-row truth table. The last row should be <code>1 1 0</code>.</p>",
             ["# and_gate, not_gate, then nand", ""],
             ["def and_gate(a, b):", "    if a == 1 and b == 1:", "        return 1", "    return 0", "", "def not_gate(a):", "    if a == 1:", "        return 0",
              "    return 1", "", "def nand(a, b):", "    x = and_gate(a, b)", "    return not_gate(x)", "", "for a in range(2):", "    for b in range(2):",
              "        out = nand(a, b)", "        print(a, b, out)"],
             explain="<p>One function's return value goes into another function. Small functions can be joined to build bigger ones.</p>"),
    ],
    "remember": [
        "A <strong>logic gate</strong> takes inputs of 1 or 0 and gives one output.",
        "AND gives 1 only if both inputs are 1. OR gives 1 if at least one is 1. NOT gives the opposite.",
        "A <strong>truth table</strong> lists every possible input and its output.",
    ],
})

# 7. Putting it together ---------------------------------------------------------------------
concepts.append({
    "id": "menu-program",
    "lesson": "procedures-quiz-and-project",
    "title": "Putting it together: a menu program",
    "intro": "<p>Big programs are built from small parts. Plan the procedures and functions first, test each one, then join them with a menu loop. "
             "The <strong>canteen order app</strong> at the end of Section 4 is built this way. Here is a smaller one: a cinema snack bar.</p>",
    "steps": [
        "List the jobs the program must do. Each job becomes a procedure or a function.",
        "Draw a structure diagram, so you can see how the parts fit together.",
        "Put fixed data, such as prices, in constants at the top.",
        "Write and test one procedure or function at a time.",
        "Join them with a menu loop that calls the right one for each choice.",
        "Send values in as parameters and keep what the functions return.",
    ],
    "images": [
        img("canteen-plan.svg", "A structure diagram for the canteen app. A main loop calls three procedures: show_menu prints the list, add_item asks, checks and adds, "
            "and show_bill totals the order. They share the data ITEMS, PRICES and the order so far", "One loop calls a procedure for each job.", height=460),
    ],
    "example": {
        "title": "a cinema snack bar",
        "intro": "<p>Click <strong>Try it</strong>. Choose <code>1</code>, <code>1</code>, <code>2</code>, then <code>3</code> to pay.</p>",
        "code": ["CORN = 3.50   # popcorn", "DRINK = 2.00", "", "def show_menu():", '    print("1 Popcorn $3.50")', '    print("2 Drink $2.00")', '    print("3 Pay")', "",
                 "def add(bill, price):", "    return bill + price", "", "bill = 0", "while True:", "    show_menu()", '    choice = input("Choice: ")',
                 '    if choice == "1":', "        bill = add(bill, CORN)", '    elif choice == "2":', "        bill = add(bill, DRINK)", '    elif choice == "3":',
                 "        break", "    else:", '        print("Pick 1-3")', 'print(f"Pay: ${bill:.2f}")'],
        "pseudo": ["CONSTANT Corn ← 3.50", "CONSTANT Drink ← 2.00", "", "FUNCTION Add(B : REAL, P : REAL)", "    RETURNS REAL", "  RETURN B + P", "ENDFUNCTION", "",
                   "Bill ← 0", "REPEAT", "  CALL ShowMenu()", "  INPUT Choice", "  CASE OF Choice", "    1 : Bill ← Add(Bill, Corn)", "    2 : Bill ← Add(Bill, Drink)",
                   '    3 : OUTPUT "Pay: ", Bill', '    OTHERWISE OUTPUT "Pick 1-3"', "  ENDCASE", "UNTIL Choice = 3"],
        "explain": [
            "The prices are constants, so changing a price means changing one line.",
            "<code>add</code> takes the bill in and returns the new bill. No function changes a global variable.",
            "The pseudocode leaves out the <code>ShowMenu</code> procedure to keep it short.",
        ],
    },
    "mistakes": [
        {"wrong": "show_menu",
         "why": "Without brackets the procedure is not called, so the menu never shows.",
         "right": "show_menu()"},
        {"wrong": 'elif choice == "3":\n    print("Bye")',
         "why": "Nothing leaves the loop, so the menu shows again forever. Add <code>break</code>.",
         "right": 'elif choice == "3":\n    break'},
    ],
    "practice": [
        task("Easy", "Price function",
             "<p>Turn this pseudocode into Python. It should output <code>Cost: 6.0</code>.</p>",
             [TURN, ""],
             ["def price(qty):", "    return qty * 1.5", "", 'print("Cost:", price(4))'],
             pseudo=["FUNCTION Price(Qty : INTEGER)", "    RETURNS REAL", "  RETURN Qty * 1.5", "ENDFUNCTION", "", 'OUTPUT "Cost: ", Price(4)']),
        task("Medium", "Ticket price",
             "<p>Write a function <code>ticket(age)</code> that returns 5.00 for ages under 12 and 8.00 for everyone else. Ask for an age and output "
             "the price with 2 decimal places. Test it: 8 gives <code>Ticket: $5.00</code> and 12 gives <code>Ticket: $8.00</code>.</p>",
             ["# def ticket(age):", ""],
             ["def ticket(age):", "    if age < 12:", "        return 5.00", "    return 8.00", "", 'age = int(input("Age: "))', "cost = ticket(age)",
              'print(f"Ticket: ${cost:.2f}")'],
             solution_pseudo=["FUNCTION Ticket(Age : INTEGER)", "    RETURNS REAL", "  IF Age < 12", "    THEN", "      RETURN 5.00", "    ELSE", "      RETURN 8.00",
                              "  ENDIF", "ENDFUNCTION", "", "INPUT Age", "Cost ← Ticket(Age)", 'OUTPUT "Ticket: ", Cost']),
        task("Challenge", "Ticket booth",
             "<p>Make a menu loop: <code>1 Child $5.00</code>, <code>2 Adult $8.00</code>, <code>3 Pay</code>. Use constants for the prices, a "
             "<code>show_menu()</code> procedure and an <code>add(cost, price)</code> function. Count the tickets. When the user pays, output "
             "<code>Tickets:</code> and the count, then the cost. Test it: 1, 2, 2, x, 3 gives <code>Tickets: 3</code> and <code>Pay: $21.00</code>.</p>",
             ["CHILD = 5.00", "ADULT = 8.00", "", "# show_menu(), add() and a loop", ""],
             ["CHILD = 5.00", "ADULT = 8.00", "", "def show_menu():", '    print("1 Child $5.00")', '    print("2 Adult $8.00")', '    print("3 Pay")', "",
              "def add(cost, price):", "    return cost + price", "", "cost = 0", "count = 0", "while True:", "    show_menu()", '    choice = input("Choice: ")',
              '    if choice == "1":', "        cost = add(cost, CHILD)", "        count = count + 1", '    elif choice == "2":', "        cost = add(cost, ADULT)",
              "        count = count + 1", '    elif choice == "3":', "        break", "    else:", '        print("Pick 1-3")', 'print("Tickets:", count)',
              'print(f"Pay: ${cost:.2f}")'],
             explain="<p>The count goes up for both ticket choices, but not for Pay or a wrong key.</p>"),
    ],
    "remember": [
        "Plan the procedures first, then write them one at a time.",
        "Test each procedure on its own before you join them together.",
        "Send values in as parameters and return the answer. Avoid changing global variables.",
    ],
})

notes = {
    "title": "Section 4 Notes: Procedures, Functions and Menus",
    "summary": "Detailed notes for Section 4 of Python for Real Projects: procedures, parameters and arguments, functions and return values, local and global "
               "variables, library routines, menus, maintainable programs and logic gates as functions, with Python beside Cambridge pseudocode and practice tasks.",
    "concepts": concepts,
}


# Line length check: every code and pseudocode line fits a 390px phone (32 characters in a practice box)
def lines_of(c):
    ex = c.get("example", {})
    yield from ex.get("code", []) + ex.get("pseudo", [])
    for t in c.get("practice", []):
        yield from t["starter"] + t["solution"] + t.get("pseudo", []) + t.get("solution_pseudo", [])
    for m in c.get("mistakes", []):
        yield from m["wrong"].split("\n") + m["right"].split("\n")


long = [(c["id"], l) for c in concepts for l in lines_of(c) if len(l) > 32]
for cid, l in long:
    print(f"Too long ({len(l)}) in {cid}: {l}")

OUT.write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote {OUT} ({len(concepts)} concepts)")
