"""Writes content/python-course-2/notes-1.json: the Section 1 notes page of Python Course 2 (Plan Before You Code).
Edit this script and run it again (python3 scripts/make_python2_notes1.py); do not hand-edit the JSON.
Code and pseudocode lines stay at 32 characters or fewer (practice boxes are narrower than lesson boxes), so they fit a 390px phone screen."""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "content" / "python-course-2" / "notes-1.json"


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

# 1. The four stages ------------------------------------------------------------------
concepts.append({
    "id": "four-stages",
    "lesson": "from-idea-to-program",
    "title": "The four stages of making a program",
    "intro": "<p>Good programmers do not start by typing code. They follow four stages: <strong>analysis</strong>, <strong>design</strong>, "
             "<strong>coding</strong> and <strong>testing</strong>. Together these are called the <strong>program development life cycle</strong>. "
             "Planning first saves time, because mistakes are cheaper to fix on paper than in code.</p>",
    "terms": [
        term("Program development life cycle", "The set of stages used to make a program: analysis, design, coding and testing."),
        term("Analysis", "Finding out exactly what the program must do."),
        term("Requirements", "The things the program must do. Analysis writes them down."),
        term("Input", "Data that goes into a program, such as a number you type."),
        term("Process", "The work a program does with the data, such as adding up."),
        term("Output", "The result a program shows."),
        term("Design", "Planning how the program will work, before you write any code."),
        term("Coding", "Writing the program in a programming language, such as Python."),
        term("Testing", "Running the program with test data to check that it gives the right answers."),
        term("Test data", "Values you type in to check that the program gives the right answers."),
    ],
    "steps": [
        "<strong>Analysis:</strong> read the problem carefully. Write down the requirements: what must the program do?",
        "Still in analysis, list the <strong>inputs</strong> (what goes in), the <strong>processes</strong> (the working out) and the <strong>outputs</strong> (what is shown).",
        "<strong>Design:</strong> plan the steps in order, as a flowchart or as pseudocode.",
        "<strong>Coding:</strong> turn each step of the plan into Python, one line at a time.",
        "<strong>Testing:</strong> run the program with test data. Work out the right answer first, then check that the program gives the same answer.",
        "If a test fails, go back round the cycle: fix the plan or the code, then test again.",
    ],
    "images": [
        img("life-cycle.svg", "The four stages of the program development life cycle drawn as a cycle: 1 Analysis (what must it do?), 2 Design (plan the steps), "
            "3 Coding (write the Python) and 4 Testing (does it work?). An arrow leads from testing back to analysis, with the words repeat until it works.",
            "The cycle repeats until the program works."),
        img("input-process-output.svg", "Three boxes joined by arrows: input, process and output. In the bike hire example, the hours the bike is hired go in, "
            "hours times 4 gives the price, and the price is shown.",
            "Every program takes data in, works on it and shows a result."),
    ],
    "example": {
        "title": "bike hire",
        "intro": "<p>Bikes cost 4 dollars an hour. The plan: <strong>input</strong> the hours, <strong>process</strong> hours times 4, "
                 "<strong>output</strong> the price. Click <strong>Try it</strong> and type 3.</p>",
        "code": ["# Bike hire: 4 dollars an hour", "hours = int(input(\"Hours: \"))", "price = hours * 4", "print(\"Price:\", price)"],
        "pseudo": ["INPUT Hours", "Price ← Hours * 4", "OUTPUT \"Price: \", Price"],
        "explain": [
            "The <code>input()</code> line is the input. <code>int()</code> turns the typed text into a whole number.",
            "<code>price = hours * 4</code> is the process.",
            "The <code>print()</code> line is the output.",
            "Test data: 3 hours should give 12. Work this out yourself before you run it.",
        ],
    },
    "mistakes": [
        {"wrong": "hours = input(\"Hours: \")",
         "why": "<code>input()</code> always gives text. Text times 4 repeats it, so 3 becomes <code>3333</code> instead of 12.",
         "right": "hours = int(input(\"Hours: \"))"},
        {"wrong": "print(\"price\")",
         "why": "The quote marks make it a string, so Python shows the word price, not the value stored in the variable.",
         "right": "print(price)"},
    ],
    "practice": [
        task("Easy", "Pencil cost",
             "<p>Pencils cost 2 dollars each. Turn this pseudocode into Python. Test it: 5 pencils should cost 10.</p>",
             [TURN, ""],
             ["count = int(input(\"Pencils: \"))", "cost = count * 2", "print(cost)"],
             pseudo=["INPUT Count", "Cost ← Count * 2", "OUTPUT Cost"]),
        task("Medium", "Minutes to seconds",
             "<p>Plan it first. <strong>Input:</strong> a number of minutes. <strong>Process:</strong> minutes times 60. "
             "<strong>Output:</strong> the number of seconds. Then write the Python. Test it: 3 minutes should give 180.</p>",
             ["# Input, process, output", ""],
             ["mins = int(input(\"Minutes: \"))", "secs = mins * 60", "print(secs, \"seconds\")"],
             solution_pseudo=["INPUT Mins", "Secs ← Mins * 60", "OUTPUT Secs, \" seconds\""]),
        task("Challenge", "Cinema snacks",
             "<p>Popcorn costs 3 dollars and a drink costs 2 dollars. Write the inputs, process and output as comments first. "
             "Then write a program that asks how many of each the customer wants and shows the total. Test it: 2 popcorns and 3 drinks should give 12.</p>",
             ["# Inputs:", "# Process:", "# Output:", ""],
             ["# Inputs: popcorns, drinks", "# Process: add up both costs", "# Output: the total",
              "pop = int(input(\"Popcorns: \"))", "drinks = int(input(\"Drinks: \"))", "total = pop * 3 + drinks * 2",
              "print(\"Total:\", total)"],
             solution_pseudo=["INPUT Pop", "INPUT Drinks", "Total ← Pop * 3 + Drinks * 2", "OUTPUT \"Total: \", Total"],
             explain="<p>Python works out the multiplying before the adding, so no brackets are needed.</p>"),
    ],
    "remember": [
        "The four stages are <strong>analysis, design, coding and testing</strong>, in that order.",
        "Write down the <strong>inputs, processes and outputs</strong> before you write any code.",
        "Testing compares what the program shows with what it <strong>should</strong> show.",
    ],
})

# 2. Decomposition, abstraction and structure diagrams -----------------------------------------
concepts.append({
    "id": "decomposition",
    "lesson": "breaking-it-down",
    "title": "Decomposition, abstraction and structure diagrams",
    "intro": "<p>A big problem is hard to solve in one go. <strong>Decomposition</strong> breaks it into smaller jobs that are easy to write, test and fix. "
             "<strong>Abstraction</strong> leaves out the details the program does not need. A <strong>structure diagram</strong> shows how the jobs fit together.</p>",
    "terms": [
        term("Decomposition", "Breaking a big problem down into smaller parts."),
        term("Sub-problem", "One of the smaller jobs a big problem is broken into."),
        term("Structure diagram", "A chart that shows a problem split into smaller parts. The big job is at the top and the small jobs are at the bottom."),
        term("Abstraction", "Leaving out the details you do not need and keeping the ones that matter."),
    ],
    "steps": [
        "Write the big job in one box at the top of the page.",
        "Ask: what smaller jobs does this need? Each one is a <strong>sub-problem</strong>. Draw it in a box below, joined by a line.",
        "Keep splitting until every job is small enough to code in a few lines.",
        "Use <strong>abstraction</strong>: cross out any detail the program does not need, such as the colour of a pizza box.",
        "Turn each small job into a procedure with <code>def</code>. The main program then calls the procedures in order, from left to right.",
    ],
    "images": [
        img("decomposition.svg", "Decomposition: one big problem is broken down into three small jobs that are each easier to write, test and fix."),
        img("structure-diagram.svg", "A structure diagram for a cinema ticket booth. The top box, Cinema ticket booth, splits into three jobs: Get the order, "
            "Work out the price and Show the receipt. Each job splits into two small tasks.",
            "Read a structure diagram from top to bottom, then left to right."),
        img("abstraction.svg", "Abstraction for a pizza order program. In real life there is the colour of the box, the driver's name, the weather and the music in the shop, "
            "which are all ignored. The program keeps the size, the toppings and the price."),
        img("structure-to-code.svg", "Each box in the structure diagram, such as Get the order, becomes a procedure written with def. The main program then calls "
            "the procedures in order: get_order(), work_out_price() and show_receipt()."),
    ],
    "example": {
        "title": "the cinema ticket booth",
        "intro": "<p>Each box in the structure diagram is one procedure. The last three lines are the main program.</p>",
        "code": ["def get_order():", "    print(\"1 adult, 1 child\")", "", "def work_out_price():", "    print(\"Price: 14 dollars\")", "",
                 "def show_receipt():", "    print(\"Enjoy the film!\")", "", "get_order()", "work_out_price()", "show_receipt()"],
        "explain": [
            "A <code>def</code> block only stores the steps. Nothing runs until the procedure is called.",
            "The calls at the bottom run the jobs in the same order as the boxes, left to right.",
            "Each procedure can be tested on its own, which makes mistakes easier to find.",
        ],
    },
    "mistakes": [
        {"wrong": "def show_receipt():\n    print(\"Thanks\")",
         "why": "The procedure is defined but never called, so the program shows nothing.",
         "right": "def show_receipt():\n    print(\"Thanks\")\nshow_receipt()"},
        {"wrong": "show_receipt()\ndef show_receipt():\n    print(\"Thanks\")",
         "why": "Python reads from the top. The call comes before the <code>def</code>, so Python does not know the name yet and shows a <strong>NameError</strong>.",
         "right": "def show_receipt():\n    print(\"Thanks\")\nshow_receipt()"},
    ],
    "practice": [
        task("Easy", "Call the jobs in order",
             "<p>A breakfast café program has three procedures, but the main program is missing. Add three calls so the order is: take the order, cook, serve. "
             "The output should be <code>Taking order</code>, <code>Cooking</code>, <code>Serving</code>.</p>",
             ["def serve():", "    print(\"Serving\")", "", "def take_order():", "    print(\"Taking order\")", "",
              "def cook():", "    print(\"Cooking\")", "", "# Main program: call the jobs", ""],
             ["def serve():", "    print(\"Serving\")", "", "def take_order():", "    print(\"Taking order\")", "",
              "def cook():", "    print(\"Cooking\")", "", "# Main program: call the jobs", "take_order()", "cook()", "serve()"],
             explain="<p>The order of the <code>def</code> blocks does not matter. The order of the calls does.</p>"),
        task("Medium", "Sports day",
             "<p>Sports day has three jobs: <strong>set up</strong>, <strong>run the races</strong> and <strong>give out medals</strong>. "
             "Write one procedure for each job, with one <code>print()</code> line inside. Then call all three in order.</p>",
             ["# Sports day: one job each", ""],
             ["def set_up():", "    print(\"Put out the cones\")", "", "def run_races():", "    print(\"Ready, steady, go!\")", "",
              "def give_medals():", "    print(\"Hand out medals\")", "", "set_up()", "run_races()", "give_medals()"]),
        task("Challenge", "School trip planner",
             "<p>Draw a structure diagram on paper for a school trip: <strong>before</strong>, <strong>during</strong> and <strong>after</strong> the trip, "
             "each with two small tasks. Use abstraction: leave out details such as the colour of the bus. "
             "Then write one procedure for each of the three jobs, with two <code>print()</code> lines each (one per small task), and call them in order.</p>",
             ["# Trip: before, during, after", ""],
             ["def before():", "    print(\"Collect the forms\")", "    print(\"Book the bus\")", "",
              "def during():", "    print(\"Count the pupils\")", "    print(\"Visit the museum\")", "",
              "def after():", "    print(\"Count them again\")", "    print(\"Write a thank you\")", "",
              "before()", "during()", "after()"]),
    ],
    "remember": [
        "<strong>Decomposition</strong> breaks a big problem into smaller jobs.",
        "A <strong>structure diagram</strong> puts the big job at the top and the small jobs below it.",
        "<strong>Abstraction</strong> keeps the details that matter and leaves out the rest.",
        "Each small job in a structure diagram can become its own part of the code.",
    ],
})

# 3. Flowcharts ---------------------------------------------------------------------------
AGE_CODE = ["age = int(input(\"Age: \"))", "if age >= 13:", "    print(\"Welcome\")", "else:", "    print(\"Too young\")"]
AGE_PSEUDO = ["INPUT Age", "IF Age >= 13", "  THEN", "    OUTPUT \"Welcome\"", "  ELSE", "    OUTPUT \"Too young\"", "ENDIF"]
concepts.append({
    "id": "flowcharts",
    "lesson": "flowcharts",
    "title": "Flowcharts",
    "intro": "<p>An <strong>algorithm</strong> is a set of steps that solves a problem. A <strong>flowchart</strong> draws those steps as symbols joined by arrows, "
             "so you can follow the program with your finger before you write any code.</p>",
    "terms": [
        term("Algorithm", "A set of steps that solves a problem."),
        term("Flowchart", "A diagram that shows the steps of an algorithm. Each step is a symbol, and arrows show the order."),
        term("Terminator", "The rounded box that starts or ends a flowchart."),
        term("Decision", "A diamond that asks a Yes/No question. The flowchart splits into two paths."),
    ],
    "steps": [
        "Start at the <strong>START</strong> terminator (the rounded box).",
        "Follow the arrows. Never jump to a symbol that no arrow leads to.",
        "A <strong>parallelogram</strong> is input or output: <code>input()</code> or <code>print()</code> in Python.",
        "A <strong>rectangle</strong> is a process, such as a sum or storing a value.",
        "A <strong>diamond</strong> is a decision. Answer its question, then follow the <strong>Yes</strong> or the <strong>No</strong> arrow. In Python it becomes <code>if</code> and <code>else</code>.",
        "Stop when you reach the <strong>END</strong> terminator.",
    ],
    "images": [
        img("flowchart-symbols.svg", "The six flowchart symbols. A rounded box is the terminator for start or end. A rectangle is a process, a calculation or assignment. "
            "A parallelogram is input or output. A diamond is a decision, a question with Yes and No. A rectangle with double sides is a subroutine, "
            "a procedure or function. An arrow is a flow line that shows the order."),
        img("flowchart-example.svg", "A flowchart that asks for an age. START, then input Age, then a decision: is Age at least 13? The Yes arrow goes to output Welcome. "
            "The No arrow goes to output Too young. Both arrows then go to END.",
            "Follow it twice: once with 15 and once with 10."),
        img("flowchart-to-python.svg", "Four flowchart symbols and the Python that each one becomes. INPUT Age becomes age = int(input()). Total ← Total + 5 becomes "
            "total = total + 5. The decision Age >= 13 becomes if age >= 13:. OUTPUT Total becomes print(total)."),
    ],
    "example": {
        "title": "the age check",
        "intro": "<p>This is the flowchart above, written in Python and in pseudocode. Try it with 15, then with 10, then with 13.</p>",
        "code": AGE_CODE,
        "pseudo": AGE_PSEUDO,
        "explain": [
            "The parallelogram <strong>INPUT Age</strong> becomes the <code>input()</code> line.",
            "The diamond becomes <code>if age >= 13:</code>. The Yes arrow is the indented line under it.",
            "The No arrow becomes <code>else:</code>.",
            "13 is the edge of the rule, so always test it. The diamond says <em>at least</em> 13, so 13 gets in.",
        ],
    },
    "mistakes": [
        {"wrong": "if age > 13:",
         "why": "The diamond says Age >= 13. With <code>&gt;</code> a 13-year-old is turned away.",
         "right": "if age >= 13:"},
        {"wrong": "if age >= 13\n    print(\"Welcome\")",
         "why": "An <code>if</code> line needs a colon at the end, or Python shows a <strong>SyntaxError</strong>.",
         "right": "if age >= 13:\n    print(\"Welcome\")"},
    ],
    "practice": [
        task("Easy", "The sweet shop",
             "<p>A flowchart goes: START, input the number of sweets, work out cost = sweets × 3, output the cost, END. Here it is as pseudocode. "
             "Turn it into Python. Test it: 4 sweets should cost 12.</p>",
             [TURN, ""],
             ["sweets = int(input(\"Sweets: \"))", "cost = sweets * 3", "print(cost)"],
             pseudo=["INPUT Sweets", "Cost ← Sweets * 3", "OUTPUT Cost"]),
        task("Medium", "The roller coaster",
             "<p>Riders must be at least 120 cm tall. Turn the pseudocode into Python. Test it with 130, 100 and 120 (120 is allowed).</p>",
             [TURN, ""],
             ["height = int(input(\"Height: \"))", "if height >= 120:", "    print(\"Enjoy the ride\")", "else:", "    print(\"Too short\")"],
             pseudo=["INPUT Height", "IF Height >= 120", "  THEN", "    OUTPUT \"Enjoy the ride\"", "  ELSE", "    OUTPUT \"Too short\"", "ENDIF"]),
        task("Challenge", "Bus fare",
             "<p>Draw the flowchart on paper first. Under 12s pay 1 dollar and everyone else pays 2 dollars. Input the age, decide the fare, then output it. "
             "Then write the Python. Test it with 8, 12 and 30.</p>",
             ["# Bus fare: flowchart first", ""],
             ["age = int(input(\"Age: \"))", "if age < 12:", "    fare = 1", "else:", "    fare = 2", "print(\"Fare:\", fare)"],
             solution_pseudo=["INPUT Age", "IF Age < 12", "  THEN", "    Fare ← 1", "  ELSE", "    Fare ← 2", "ENDIF", "OUTPUT \"Fare: \", Fare"],
             explain="<p>12 is not under 12, so a 12-year-old pays 2 dollars.</p>"),
    ],
    "remember": [
        "A <strong>flowchart</strong> shows the steps of an algorithm with symbols and arrows.",
        "Rounded box = start or end. Rectangle = process. Parallelogram = input or output. Diamond = decision.",
        "A decision has two ways out: <strong>Yes</strong> and <strong>No</strong>.",
    ],
})

# 4. Reading pseudocode ------------------------------------------------------------------
concepts.append({
    "id": "pseudocode",
    "lesson": "reading-pseudocode",
    "title": "Reading pseudocode: ←, IF and FOR",
    "intro": "<p><strong>Pseudocode</strong> is a plan written in plain text that looks like code. Exam questions use Cambridge pseudocode, so you need to read it "
             "and turn it into Python. Most lines change in a small, regular way.</p>",
    "terms": [
        term("Pseudocode", "A way of writing the steps of an algorithm in plain text that looks like code. It does not belong to any one programming language.",
             eg="OUTPUT \"Hello\""),
        term("Assignment", "Storing a value in a variable. Pseudocode uses ←, Python uses =.", eg="Score ← 5", mark="←"),
        term("Selection", "Choosing which lines run, with IF.", eg="IF Score > 10", mark="IF"),
        term("Iteration", "Repeating lines with a loop, such as FOR.", eg="FOR Count ← 1 TO 4", mark="FOR"),
    ],
    "steps": [
        "Read one line at a time, from the top.",
        "<code>←</code> becomes <code>=</code>. Names usually become small letters: <code>Score</code> becomes <code>score</code>.",
        "Inside a condition, <code>=</code> becomes <code>==</code> and <code>&lt;&gt;</code> becomes <code>!=</code>.",
        "<code>IF ... THEN ... ELSE ... ENDIF</code> becomes <code>if</code> and <code>else</code>, each with a colon. Indent the lines inside. <code>ENDIF</code> has no Python line.",
        "<code>FOR Count ← 1 TO 5</code> becomes <code>for count in range(1, 6):</code>. Add 1 to the end number, because <code>range()</code> stops just before it.",
        "<code>NEXT Count</code> has no Python line. Stop indenting instead.",
    ],
    "images": [
        img("same-idea-three-ways.svg", "The same plan written three ways. As a flowchart: START, input Name, output Name, END. As pseudocode: INPUT Name and OUTPUT Name. "
            "As Python: name = input() and print(name)."),
        img("symbol-translation.svg", "A table of six things written in pseudocode and in Python. Store a value: Score ← 5 and score = 5. Is equal to: Score = 5 and score == 5. "
            "Is not equal to: Score <> 5 and score != 5. Whole-number divide: DIV(17, 5) and 17 // 5. Remainder: MOD(17, 5) and 17 % 5. Comment: // note and # note.",
            "Keep this table handy when you translate pseudocode."),
        img("if-pseudo-python.svg", "IF, THEN, ELSE and ENDIF in pseudocode next to if and else in Python. The THEN lines match the indented lines under if, and the ELSE lines "
            "match the indented lines under else. Python uses colons and indents and has no ENDIF."),
        img("for-to-range.svg", "FOR Count from 1 TO 4 counts 1, 2, 3 and 4. In Python, range(1, 5) also counts 1, 2, 3 and 4, because it stops just before 5. "
            "To count to 4, write range(1, 5)."),
    ],
    "example": {
        "title": "a times table",
        "intro": "<p>The pseudocode on the right is turned into Python line by line. Try it with 7.</p>",
        "code": ["num = int(input(\"Number: \"))", "for count in range(1, 6):", "    answer = num * count", "    print(answer)"],
        "pseudo": ["INPUT Num", "FOR Count ← 1 TO 5", "  Answer ← Num * Count", "  OUTPUT Answer", "NEXT Count"],
        "explain": [
            "<code>TO 5</code> becomes <code>range(1, 6)</code>, so the loop runs 5 times.",
            "The two lines between <code>FOR</code> and <code>NEXT</code> are indented in Python.",
            "<code>NEXT Count</code> has no Python line.",
        ],
    },
    "mistakes": [
        {"wrong": "for count in range(1, 5):",
         "why": "This is for <code>FOR Count ← 1 TO 5</code>, but <code>range(1, 5)</code> stops at 4. The loop runs one time too few.",
         "right": "for count in range(1, 6):"},
        {"wrong": "if score = 5:",
         "why": "In a condition, Python needs <code>==</code> to compare. A single <code>=</code> stores a value and gives a <strong>SyntaxError</strong> here.",
         "right": "if score == 5:"},
        {"wrong": "score ← 5",
         "why": "The arrow is only for pseudocode. Python does not know it.",
         "right": "score = 5"},
    ],
    "practice": [
        task("Easy", "Not equal",
             "<p>Turn the pseudocode into Python. Remember that <code>&lt;&gt;</code> means not equal. Test it with 4, then with 0.</p>",
             [TURN, ""],
             ["score = int(input(\"Score: \"))", "if score != 0:", "    print(\"You scored\")", "else:", "    print(\"No score yet\")"],
             pseudo=["INPUT Score", "IF Score <> 0", "  THEN", "    OUTPUT \"You scored\"", "  ELSE", "    OUTPUT \"No score yet\"", "ENDIF"]),
        task("Medium", "Add up 1 to 10",
             "<p>Turn the pseudocode into Python. It should show 55.</p>",
             [TURN, ""],
             ["total = 0", "for count in range(1, 11):", "    total = total + count", "print(total)"],
             pseudo=["Total ← 0", "FOR Count ← 1 TO 10", "  Total ← Total + Count", "NEXT Count", "OUTPUT Total"],
             explain="<p><code>print(total)</code> is not indented, because <code>OUTPUT Total</code> comes after <code>NEXT Count</code>. It runs once, after the loop.</p>"),
        task("Challenge", "The ticket machine",
             "<p>Turn the pseudocode into Python. The end of the loop is a variable, so store <code>tickets + 1</code> in a helper variable and use <code>range(1, n)</code>. "
             "Test it with 2 (cost 6) and with 4 (cost 12 and a group deal).</p>",
             [TURN, ""],
             ["tickets = int(input(\"Number: \"))", "cost = 0", "n = tickets + 1", "for count in range(1, n):", "    cost = cost + 3",
              "if cost > 10:", "    print(\"Group deal!\")", "print(cost)"],
             pseudo=["INPUT Tickets", "Cost ← 0", "FOR Count ← 1 TO Tickets", "  Cost ← Cost + 3", "NEXT Count", "IF Cost > 10",
                     "  THEN", "    OUTPUT \"Group deal!\"", "ENDIF", "OUTPUT Cost"],
             explain="<p>This IF has no ELSE, so Python has an <code>if</code> on its own.</p>"),
    ],
    "remember": [
        "<strong>Pseudocode</strong> is plain text that looks like code. It does not belong to one language.",
        "Cambridge pseudocode uses <code>←</code> to store a value, <code>=</code> to compare and <code>&lt;&gt;</code> for not equal.",
        "<code>FOR Count ← 1 TO 4</code> runs 4 times. The end number is included.",
        "Keywords are in CAPITALS, and blocks end with <code>ENDIF</code> or <code>NEXT</code>.",
    ],
})

# 5. DECLARE, CONSTANT and data types ---------------------------------------------------------
concepts.append({
    "id": "declare-and-data-types",
    "lesson": "course-1-in-exam-language",
    "title": "DECLARE, CONSTANT and data types",
    "intro": "<p>Exam pseudocode says which <strong>data type</strong> each variable holds, and marks values that never change as constants. "
             "Python does not need these lines, but you must know what they mean.</p>",
    "terms": [
        term("DECLARE", "Names a variable and says which data type it holds.", eg="DECLARE Score : INTEGER", mark="DECLARE"),
        term("CONSTANT", "Gives a name to a value that never changes.", eg="CONSTANT Rate ← 3", mark="CONSTANT"),
        term("Data type", "The kind of data a variable holds: INTEGER, REAL, CHAR, STRING or BOOLEAN.", eg="DECLARE Cost : REAL", mark="REAL"),
        term("CHAR", "One single character, such as 'A'.", eg="DECLARE Grade : CHAR", mark="CHAR"),
    ],
    "steps": [
        "<code>DECLARE Score : INTEGER</code> has no Python line. In Python, the first <code>score = ...</code> creates the variable.",
        "<code>CONSTANT Rate ← 2.5</code> becomes <code>RATE = 2.5</code>. Capital letters tell everyone not to change it.",
        "Read the data type to choose the input: INTEGER uses <code>int(input())</code>, REAL uses <code>float(input())</code>, STRING uses plain <code>input()</code>.",
        "BOOLEAN values are <code>TRUE</code> and <code>FALSE</code> in pseudocode, but <code>True</code> and <code>False</code> in Python.",
        "CHAR is one letter. Python has no CHAR type, so it uses a string with one letter in it.",
    ],
    "images": [
        img("declare-constant.svg", "DECLARE and CONSTANT in pseudocode beside Python. DECLARE Score : INTEGER has no Python line, because the first score = 0 creates the variable. "
            "CONSTANT Rate ← 2.5 becomes RATE = 2.5, written in capital letters."),
        img("data-types-exam.svg", "The five exam data types and their Python types. INTEGER, example 42, is int. REAL, example 3.5, is float. STRING, example Hello in double quotes, "
            "is str. CHAR, example A in single quotes, is str. BOOLEAN, example TRUE, is bool."),
    ],
    "example": {
        "title": "phone top-up",
        "intro": "<p>Calls cost 2.5 cents a minute. Try it with 4.</p>",
        "code": ["RATE = 2.5", "mins = int(input(\"Minutes: \"))", "cost = mins * RATE", "print(cost)"],
        "pseudo": ["CONSTANT Rate ← 2.5", "DECLARE Mins : INTEGER", "DECLARE Cost : REAL", "INPUT Mins", "Cost ← Mins * Rate", "OUTPUT Cost"],
        "explain": [
            "The two <code>DECLARE</code> lines have no Python lines.",
            "Mins is an INTEGER, so it is read with <code>int(input())</code>.",
            "Cost is REAL (a decimal number), so 4 minutes shows <code>10.0</code>.",
        ],
    },
    "mistakes": [
        {"wrong": "passed = TRUE",
         "why": "Python spells it with a capital T and small letters. <code>TRUE</code> gives a <strong>NameError</strong>.",
         "right": "passed = True"},
        {"wrong": "price = int(input(\"Price: \"))",
         "why": "If the price is REAL, such as 2.5, <code>int()</code> cannot read the decimal point and gives a <strong>ValueError</strong>.",
         "right": "price = float(input(\"Price: \"))"},
        {"wrong": "RATE = 2.5\nRATE = 3",
         "why": "A constant must never change. If the value needs to change, it is a variable, not a constant.",
         "right": "RATE = 2.5"},
    ],
    "practice": [
        task("Easy", "Theatre tickets",
             "<p>Turn the pseudocode into Python. Test it: 3 tickets should cost 12.</p>",
             [TURN, ""],
             ["PRICE = 4", "tickets = int(input(\"Number: \"))", "total = tickets * PRICE", "print(total)"],
             pseudo=["CONSTANT Price ← 4", "DECLARE Tickets : INTEGER", "INPUT Tickets", "Total ← Tickets * Price", "OUTPUT Total"]),
        task("Medium", "Adult or not",
             "<p>Turn the pseudocode into Python. Adult is a BOOLEAN, so the program shows <code>True</code> or <code>False</code>. Test it with 20, then 15.</p>",
             [TURN, ""],
             ["LIMIT = 18", "age = int(input(\"Age: \"))", "adult = age >= LIMIT", "print(adult)"],
             pseudo=["CONSTANT Limit ← 18", "DECLARE Adult : BOOLEAN", "INPUT Age", "Adult ← Age >= Limit", "OUTPUT Adult"],
             explain="<p>A comparison such as <code>age >= LIMIT</code> gives True or False, so it can be stored in a variable.</p>"),
        task("Challenge", "The stationery shop",
             "<p>Turn the pseudocode into Python. Pens cost 1.5 dollars and books cost 4 dollars. Test it: 2 pens and 1 book should give 7.0.</p>",
             [TURN, ""],
             ["PEN = 1.5", "BOOK = 4", "pens = int(input(\"Pens: \"))", "books = int(input(\"Books: \"))",
              "pen_cost = pens * PEN", "book_cost = books * BOOK", "total = pen_cost + book_cost", "print(total)"],
             pseudo=["CONSTANT Pen ← 1.5", "CONSTANT Book ← 4", "DECLARE Total : REAL", "INPUT Pens", "INPUT Books",
                     "PenCost ← Pens * Pen", "BookCost ← Books * Book", "Total ← PenCost + BookCost", "OUTPUT Total"],
             explain="<p>In pseudocode, <code>Pen</code> (the constant) and <code>Pens</code> (the variable) are different names. "
                     "In Python, capital letters for the constants keep them apart.</p>"),
    ],
    "remember": [
        "<code>DECLARE</code> names a variable and its data type. <code>CONSTANT</code> names a value that never changes.",
        "INTEGER is <code>int</code>, REAL is <code>float</code>, STRING is <code>str</code> and BOOLEAN is <code>bool</code>.",
        "Python has no CHAR. It uses a string with one letter.",
        "Python constants are written in CAPITALS, such as <code>PRICE = 2</code>.",
    ],
})

# 6. CASE OF and REPEAT UNTIL -------------------------------------------------------------------
concepts.append({
    "id": "case-and-repeat",
    "lesson": "course-1-in-exam-language",
    "title": "CASE OF and REPEAT UNTIL",
    "intro": "<p>Pseudocode has two structures that Python does not have. <strong>CASE OF</strong> picks one of many choices. "
             "<strong>REPEAT UNTIL</strong> is a loop that checks its condition at the end. Python does the same jobs in a different way.</p>",
    "terms": [
        term("CASE OF", "Picks one of many choices, like an if/elif ladder.", eg="CASE OF Choice", mark="CASE OF"),
        term("OTHERWISE", "The CASE choice used when nothing else matches, like else.", eg="OTHERWISE OUTPUT \"No\"", mark="OTHERWISE"),
        term("Post-condition loop", "A loop that checks its condition at the end, such as REPEAT UNTIL.", eg="UNTIL Code = 1234", mark="UNTIL"),
    ],
    "steps": [
        "<strong>CASE OF Day:</strong> the first value becomes <code>if day == 1:</code>.",
        "Each other value becomes an <code>elif</code>, such as <code>elif day == 2:</code>.",
        "<code>OTHERWISE</code> becomes <code>else:</code>. <code>ENDCASE</code> has no Python line.",
        "<strong>REPEAT</strong> becomes <code>while True:</code>. Indent the lines inside the loop.",
        "<code>UNTIL</code> becomes the last lines inside the loop: <code>if</code> the condition is true, <code>break</code>. The loop stops there.",
    ],
    "images": [
        img("case-ladder.svg", "CASE OF in pseudocode next to if, elif and else in Python, with matching lines in the same colour. Case 1 matches if, case 2 matches elif, "
            "and OTHERWISE matches else."),
        img("repeat-until.svg", "Two loop flowcharts. WHILE tests its condition before the body, so it may run 0 times. REPEAT UNTIL runs the body first and then tests, "
            "so it runs at least once.",
            "REPEAT UNTIL always runs at least once."),
    ],
    "example": {
        "title": "school lunch menu",
        "intro": "<p>Each day number has its own lunch. Try it with 2, then with 9.</p>",
        "code": ["day = int(input(\"Day 1-3: \"))", "if day == 1:", "    print(\"Pizza\")", "elif day == 2:", "    print(\"Curry\")",
                 "elif day == 3:", "    print(\"Fish\")", "else:", "    print(\"Pasta\")"],
        "pseudo": ["INPUT Day", "CASE OF Day", "  1 : OUTPUT \"Pizza\"", "  2 : OUTPUT \"Curry\"", "  3 : OUTPUT \"Fish\"",
                   "  OTHERWISE OUTPUT \"Pasta\"", "ENDCASE"],
        "explain": [
            "Python checks each line in order and runs only the first match.",
            "Any number that is not 1, 2 or 3 reaches <code>else</code>, just like OTHERWISE.",
        ],
    },
    "mistakes": [
        {"wrong": "elif day == 1:",
         "why": "An <code>elif</code> must come after an <code>if</code>. The first CASE value is always an <code>if</code>.",
         "right": "if day == 1:"},
        {"wrong": "while code != 1234:\n    code = int(input(\"Code: \"))",
         "why": "The <code>while</code> line tests <code>code</code> before it has a value, so Python shows a <strong>NameError</strong>. REPEAT runs the body first.",
         "right": "while True:\n    code = int(input(\"Code: \"))\n    if code == 1234:\n        break"},
    ],
    "practice": [
        task("Easy", "School houses",
             "<p>Turn the pseudocode into Python. Test it with 1, 2 and 5.</p>",
             [TURN, ""],
             ["house = int(input(\"House: \"))", "if house == 1:", "    print(\"Red\")", "elif house == 2:", "    print(\"Blue\")",
              "else:", "    print(\"Unknown\")"],
             pseudo=["INPUT House", "CASE OF House", "  1 : OUTPUT \"Red\"", "  2 : OUTPUT \"Blue\"", "  OTHERWISE OUTPUT \"Unknown\"", "ENDCASE"]),
        task("Medium", "Guess the number",
             "<p>Turn the pseudocode into Python. The loop keeps asking until the guess is 7. Test it with 3, then 9, then 7.</p>",
             [TURN, ""],
             ["while True:", "    guess = int(input(\"Try: \"))", "    if guess == 7:", "        break", "print(\"Got it!\")"],
             pseudo=["REPEAT", "  INPUT Guess", "UNTIL Guess = 7", "OUTPUT \"Got it!\""]),
        task("Challenge", "Count the tries",
             "<p>Turn the pseudocode into Python. It counts how many tries it takes to type the PIN 4321. "
             "Test it with 1111, 2222, then 4321: it should show <code>Tries: 3</code>.</p>",
             [TURN, ""],
             ["tries = 0", "while True:", "    pin = int(input(\"PIN: \"))", "    tries = tries + 1", "    if pin == 4321:", "        break",
              "print(\"Tries:\", tries)"],
             pseudo=["Tries ← 0", "REPEAT", "  INPUT Pin", "  Tries ← Tries + 1", "UNTIL Pin = 4321", "OUTPUT \"Tries: \", Tries"],
             explain="<p><code>tries = tries + 1</code> comes before the <code>if</code>, so the last try is counted too.</p>"),
    ],
    "remember": [
        "<code>CASE OF ... OTHERWISE ... ENDCASE</code> is <code>if</code>, <code>elif</code> and <code>else</code> in Python.",
        "<code>REPEAT UNTIL</code> always runs at least once.",
        "Python writes REPEAT UNTIL as <code>while True:</code> with a <code>break</code>.",
    ],
})

# 7. DIV, MOD, ROUND and RANDOM -------------------------------------------------------------------
concepts.append({
    "id": "div-mod-round-random",
    "lesson": "course-1-in-exam-language",
    "title": "DIV, MOD, ROUND and RANDOM",
    "intro": "<p>Exam pseudocode has four maths routines that you will see a lot. Each one has a short Python version.</p>",
    "terms": [
        term("DIV", "How many whole times one number fits into another. DIV(17, 5) is 3.", eg="DIV(17, 5)", mark="DIV"),
        term("MOD", "The remainder after dividing. MOD(17, 5) is 2.", eg="MOD(17, 5)", mark="MOD"),
        term("ROUND", "Rounds a number to a set number of decimal places.", eg="ROUND(3.456, 2)", mark="ROUND"),
        term("RANDOM", "Gives a random number between 0 and 1.", eg="RANDOM()", mark="RANDOM"),
    ],
    "steps": [
        "<code>DIV(a, b)</code> becomes <code>a // b</code>.",
        "<code>MOD(a, b)</code> becomes <code>a % b</code>. A number is even when <code>MOD(Number, 2) = 0</code>.",
        "<code>ROUND(x, 2)</code> becomes <code>round(x, 2)</code>.",
        "<code>RANDOM()</code> becomes <code>random.random()</code>. Put <code>import random</code> at the top first.",
        "For a dice roll, pseudocode uses <code>ROUND(RANDOM() * 5, 0) + 1</code>. Python can use <code>random.randint(1, 6)</code> instead.",
    ],
    "images": [
        {"src": "python-course/div-mod.svg", "width": 640, "height": 480,
         "alt": "17 sweets shared by 5 friends. Normal division, 17 / 5, gives 3.4, which does not make sense for sweets. Each friend gets 3 sweets, which is 17 // 5. "
                "Two sweets are left over, which is 17 % 5.",
         "caption": "DIV is how many each friend gets. MOD is how many are left over."},
        img("round-random.svg", "Number lines showing RANDOM() giving a number from 0 to 1, RANDOM() * 5 stretching it to between 0 and 5, and ROUND(RANDOM() * 5, 0) "
            "making it a whole number. Adding 1 gives a dice roll from 1 to 6."),
    ],
    "example": {
        "title": "minutes to hours",
        "intro": "<p>A film lasts 135 minutes. How many hours and minutes is that? Try it with 135, then with 200.</p>",
        "code": ["total = int(input(\"Minutes: \"))", "hours = total // 60", "mins = total % 60", "print(hours, \"h\", mins, \"m\")"],
        "pseudo": ["INPUT Total", "Hours ← DIV(Total, 60)", "Mins ← MOD(Total, 60)", "OUTPUT Hours, \"h \", Mins, \"m\""],
        "explain": [
            "60 fits into 135 twice, so <code>hours</code> is 2.",
            "15 minutes are left over, so <code>mins</code> is 15.",
            "The output is <code>2 h 15 m</code>.",
        ],
    },
    "mistakes": [
        {"wrong": "hours = total / 60",
         "why": "A single <code>/</code> is normal division, so 135 minutes gives 2.25 hours. DIV needs <code>//</code>.",
         "right": "hours = total // 60"},
        {"wrong": "roll = random.randint(1, 6)",
         "why": "Without <code>import random</code> at the top, Python does not know <code>random</code> and shows a <strong>NameError</strong>.",
         "right": "import random\nroll = random.randint(1, 6)"},
    ],
    "practice": [
        task("Easy", "Teams of five",
             "<p>Turn the pseudocode into Python. Test it: 23 pupils make 4 teams with 3 left over.</p>",
             [TURN, ""],
             ["pupils = int(input(\"Pupils: \"))", "teams = pupils // 5", "left = pupils % 5", "print(\"Teams:\", teams)", "print(\"Left over:\", left)"],
             pseudo=["INPUT Pupils", "Teams ← DIV(Pupils, 5)", "Left ← MOD(Pupils, 5)", "OUTPUT \"Teams: \", Teams", "OUTPUT \"Left over: \", Left"]),
        task("Medium", "Odd or even",
             "<p>Turn the pseudocode into Python. Test it with 8, then 7.</p>",
             [TURN, ""],
             ["num = int(input(\"Number: \"))", "if num % 2 == 0:", "    print(\"Even\")", "else:", "    print(\"Odd\")"],
             pseudo=["INPUT Num", "IF MOD(Num, 2) = 0", "  THEN", "    OUTPUT \"Even\"", "  ELSE", "    OUTPUT \"Odd\"", "ENDIF"],
             explain="<p>An even number divided by 2 leaves no remainder, so <code>num % 2</code> is 0.</p>"),
        task("Challenge", "Two dice",
             "<p>Write a program that rolls two dice, shows both rolls and the total. If the total is 12, also show <code>Double six!</code> "
             "Use <code>random.randint(1, 6)</code> for each roll. Run it a few times: the numbers change every time.</p>",
             ["import random", "# Roll two dice", ""],
             ["import random", "die1 = random.randint(1, 6)", "die2 = random.randint(1, 6)", "total = die1 + die2", "print(die1, die2)",
              "print(\"Total:\", total)", "if total == 12:", "    print(\"Double six!\")"],
             solution_pseudo=["Die1 ← ROUND(RANDOM() * 5, 0)", "Die1 ← Die1 + 1", "Die2 ← ROUND(RANDOM() * 5, 0)", "Die2 ← Die2 + 1", "Total ← Die1 + Die2", "OUTPUT Die1, \" \", Die2",
                              "OUTPUT \"Total: \", Total", "IF Total = 12", "  THEN", "    OUTPUT \"Double six!\"", "ENDIF"]),
    ],
    "remember": [
        "<code>DIV</code> is <code>//</code> and <code>MOD</code> is <code>%</code> in Python.",
        "<code>ROUND(x, 2)</code> is <code>round(x, 2)</code> in Python.",
        "<code>random.randint(1, 6)</code> gives a dice roll in one step.",
    ],
})

# 8. Plan, then code ------------------------------------------------------------------------
FINE_TABLE = ('<div class="pc-trace-wrap"><table class="pc-trace"><caption>Test data</caption><thead><tr><th>Days late</th><th>Fine</th></tr></thead>'
              '<tbody><tr><td>1</td><td>0</td></tr><tr><td>2</td><td>0</td></tr><tr><td>5</td><td>3</td></tr><tr><td>12</td><td>5</td></tr></tbody></table></div>')
concepts.append({
    "id": "plan-then-code",
    "lesson": "plan-quiz-and-project",
    "title": "Plan, then code: a full example",
    "intro": "<p>This part puts the whole section together. A library fines late books, and we go through every stage: requirements, inputs and outputs, "
             "a flowchart, pseudocode, Python and test data. The <strong>car park project</strong> at the end of Section 1 has the same shape, "
             "so use this as your guide.</p>",
    "steps": [
        "<strong>Analysis:</strong> write the requirements. The first 2 days late are free. Each extra day costs 1 dollar. Nobody pays more than 5 dollars.",
        "<strong>Inputs, processes and outputs:</strong> input the days late; work out the fine; output the fine.",
        "<strong>Design:</strong> draw a flowchart. It needs two diamonds: <em>is it 2 days or less?</em> and <em>is the fine more than 5?</em> "
        "The car park flowchart below has the same shape.",
        "Write the plan as pseudocode, then turn it into Python line by line.",
        "<strong>Testing:</strong> fill in a test table before you run it. Pick values on the edges of the rules (2 days, and a fine of exactly 5) as well as normal ones.",
    ],
    "images": [
        img("car-park-flowchart.svg", "A flowchart for a car park charge calculator. START, then input Hours. First decision: is Hours at most 1? Yes: Charge becomes 0. "
            "No: Charge becomes (Hours - 1) * 2. Second decision: is Charge more than 10? Yes: Charge becomes 10. No: carry on. Then output Charge and END.",
            "The car park flowchart from the project. The library fine uses the same two decisions.", height=870),
    ],
    "example": {
        "title": "the library fine",
        "intro": "<p>Work out each fine in the test table yourself, then click <strong>Try it</strong> and check every row.</p>" + FINE_TABLE,
        "code": ["days = int(input(\"Days late: \"))", "if days <= 2:", "    fine = 0", "else:", "    fine = days - 2", "if fine > 5:", "    fine = 5",
                 "print(\"Fine:\", fine)"],
        "pseudo": ["INPUT Days", "IF Days <= 2", "  THEN", "    Fine ← 0", "  ELSE", "    Fine ← Days - 2", "ENDIF", "IF Fine > 5", "  THEN",
                   "    Fine ← 5", "ENDIF", "OUTPUT \"Fine: \", Fine"],
        "explain": [
            "The first diamond has a Yes and a No, so it becomes <code>if</code> and <code>else</code>.",
            "The second diamond only does something on Yes, so it is an <code>if</code> on its own.",
            "12 days late would cost 10, but the second <code>if</code> brings it down to 5.",
        ],
    },
    "mistakes": [
        {"wrong": "fine = days",
         "why": "This charges for the 2 free days too, so 5 days late gives 5 instead of 3.",
         "right": "fine = days - 2"},
        {"wrong": "if days <= 2:\n    fine = 0\nelif fine > 5:",
         "why": "The two diamonds are separate questions. Joining them with <code>elif</code> skips the second check when the first is true, and here uses <code>fine</code> before it has a value.",
         "right": "if days <= 2:\n    fine = 0\nelse:\n    fine = days - 2\nif fine > 5:"},
    ],
    "practice": [
        task("Easy", "Swimming pool",
             "<p>Children under 5 swim free. Everyone else pays 3 dollars. Turn the pseudocode into Python, then test it with 3, 5 and 10.</p>",
             [TURN, ""],
             ["age = int(input(\"Age: \"))", "if age < 5:", "    price = 0", "else:", "    price = 3", "print(\"Price:\", price)"],
             pseudo=["INPUT Age", "IF Age < 5", "  THEN", "    Price ← 0", "  ELSE", "    Price ← 3", "ENDIF", "OUTPUT \"Price: \", Price"]),
        task("Medium", "Phone data",
             "<p>A phone plan includes 2 GB of data. Each extra GB costs 5 dollars. Write the inputs, processes and outputs as comments, "
             "then the Python. Test it: 1 GB costs 0, 2 GB costs 0 and 4 GB costs 10.</p>",
             ["# Inputs:", "# Process:", "# Output:", ""],
             ["# Inputs: GB used", "# Process: extra GB times 5", "# Output: the extra cost", "gb = int(input(\"GB used: \"))", "if gb <= 2:",
              "    extra = 0", "else:", "    extra = (gb - 2) * 5", "print(\"Extra:\", extra)"],
             solution_pseudo=["INPUT Gb", "IF Gb <= 2", "  THEN", "    Extra ← 0", "  ELSE", "    Extra ← (Gb - 2) * 5", "ENDIF", "OUTPUT \"Extra: \", Extra"]),
        task("Challenge", "Taxi fare",
             "<p>A taxi charges 3 dollars to start, plus 2 dollars for each km. No trip costs more than 20 dollars. "
             "Plan it with a flowchart and a test table first (try 1, 8 and 15 km). Store the start charge, the rate and the most anyone pays as constants. "
             "Then write the Python.</p>",
             ["# Taxi fare: plan first", ""],
             ["START = 3", "RATE = 2", "MOST = 20", "km = int(input(\"Km: \"))", "fare = START + km * RATE", "if fare > MOST:", "    fare = MOST",
              "print(\"Fare:\", fare)"],
             solution_pseudo=["CONSTANT Start ← 3", "CONSTANT Rate ← 2", "CONSTANT Most ← 20", "INPUT Km", "Fare ← Start + Km * Rate", "IF Fare > Most",
                              "  THEN", "    Fare ← Most", "ENDIF", "OUTPUT \"Fare: \", Fare"],
             explain="<p>1 km costs 5, 8 km costs 19, and 15 km would cost 33, so it is brought down to 20.</p>"),
    ],
    "remember": [
        "Plan with <strong>inputs, processes and outputs</strong>, then a flowchart or pseudocode, then code.",
        "Test with normal values and with values right on the edge, such as exactly 2 days.",
    ],
})

notes = {
    "title": "Section 1 Notes: Plan Before You Code",
    "summary": "Detailed notes for Section 1 of Python for Real Projects: the four stages of making a program, decomposition, flowcharts, "
               "Cambridge pseudocode beside Python, and the exam words DECLARE, CONSTANT, CASE, REPEAT UNTIL, DIV, MOD, ROUND and RANDOM, with practice tasks.",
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
