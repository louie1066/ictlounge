"""Builds content/flowchart-course/section-2.json (Flowcharts Basic, Section 2 Your First Programs). Run: python3 scripts/make_flowchart_section2.py
Key words, Remember boxes and the project were approved by Mark (claude/flowchart-course-section2-proposal.md). The helpers are in make_flowchart_section1.py.

New here, for flowcharts with inputs and variables:
  run(spec, {"7": [7]}, scene)     the animation with values typed in. oops=["7"]: tries that end badly on purpose. stuck=True: the run stops at a mistake
  program(title, html, answer, hint, cases)   a draw task that Submit tests: cases = [([7], [14]), ...], at least 3 of them. No input: one case, ([], [15])
Sections 3 and 4: from make_flowchart_section2 import run, program, io_chart."""
from make_flowchart_section1 import ALT, FC, by_hand, chart, draw, fill, grow, img, laid_out, learn, quiz, rows, save, true_false, watch   # noqa: F401

T2 = {
    "Program": {"word": "Program", "say": "An algorithm that a computer can follow.", "eg": "A game"},
    "Input": {"word": "Input", "say": "A value that goes into a program.", "eg": "INPUT Name"},
    "Output": {"word": "Output", "say": "What a program shows.", "eg": 'OUTPUT "Hello"'},
    "Variable": {"word": "Variable", "say": "A named box that keeps a value. The value can change.", "eg": "Score"},
    "Assignment": {"word": "Assignment", "say": "Putting a value into a variable.", "eg": "Score ← 10"},
    "Operator": {"word": "Operator", "say": "A sign that tells the computer what sum to do.", "eg": "+ - * /"},
    "Purpose": {"word": "Purpose", "say": "What a flowchart is for.", "eg": "It works out the area of a rectangle."},
    "Bug": {"word": "Bug", "say": "A mistake in a program.", "eg": "OUTPUT in a rectangle"},
    "Test": {"word": "Test", "say": "Running a program to check that the answer is right.", "eg": "Input 7, expect 14"},
}
REM2 = {
    1: ["Input and output go in a parallelogram.", "Put text in speech marks. Do not put a variable name in speech marks."],
    2: ["A variable keeps one value at a time.", "A new value replaces the old one."],
    3: ["Input first, then process, then output.", "Use * to multiply and / to divide."],
    4: ["The purpose is the whole job, not a list of the steps.", "Try real numbers to see what a flowchart does."],
    5: ["Give a variable a value before you use it.", "Check the order, the symbols and the arrows."],
    6: ["Test your flowchart with a sum that you can already do."],
}
ALT.update({
    "io-symbol": "Two parallelograms with labels. INPUT Name: a value goes in. OUTPUT Hi: the screen shows it. Arrows join them.",
    "output-parts": "The parts of OUTPUT \"Hello \", Name. Hello is text in speech marks, so it shows as it is. Name is a variable with no speech marks, so its value shows: Ana. The screen shows Hello Ana.",
    "variable-box": "A variable drawn as a box. The name on the box is Score. The value in the box is 10. A variable keeps one value.",
    "assignment-parts": "The parts of Score ← 10. Score tells you which box. 10 tells you which value. The arrow means: put into. Say: put 10 into Score.",
    "new-value": "Two boxes with the name Score. Before, the value is 10. After Score ← 15, the value is 15. The new value goes in and the old value is gone.",
    "input-process-output": "A flowchart in three parts. Input: INPUT Number, 7 goes in. Process: Answer ← Number * 2, 7 * 2 = 14. Output: OUTPUT Answer, 14 comes out.",
    "wrong-symbol": "Two drawings side by side. Wrong: OUTPUT Answer is in a rectangle. Right: OUTPUT Answer is in a parallelogram.",
})
IO = ("terminator", "input", "output", "process")


def run(spec, tries=None, scene=None, pick="Input", oops=(), stuck=False, **more):
    out = {**spec, "pick": pick, "tries": [{"label": k, "in": v} for k, v in (tries or {"Run": []}).items()], **({"scene": scene} if scene else {}), **more}
    return {**out, **({"oops": list(oops)} if oops else {}), **({"stuck": True} if stuck else {})}


def program(title, html, answer, hint, cases, symbols=IO, checks=(), done=None, **more):
    d = draw(title, html, answer, hint, symbols=symbols, checks=checks, done=done or "Your program gives the right answer every time.", **more)
    d["flow"]["cases"] = [{"in": list(a), "out": list(b)} for a, b in cases]
    d["checks"] = [c for c in d["checks"] if c["type"] != "path"] + [{"type": "output", "label": "Shows the right answer in every test", "fail": "Look at this part again."}]
    return d


def io_chart(*shapes, name, drop=None):
    """A chart with one symbol under the other, for a drawing with a mistake in it. shapes: (type, text). drop: the number of the symbol whose arrow is missing, from 1."""
    y, out = 26, []
    for kind, text in shapes:
        out.append((kind, text, 150, y))
        y += 92
    return {"name": name, "chart": by_hand(out, [(k, "bottom", k + 1, "top") for k in range(1, len(out)) if k != drop]), **({"broken": True} if drop or any(k == "process" and t.startswith(("INPUT", "OUTPUT")) for k, t in shapes) else {})}


def remember2(n, line):
    return learn("Remember", f"<p>{line}</p>", remember=REM2[n])


HELLO = chart("Say hello", "INPUT Name", 'OUTPUT "Hello ", Name')
HELLO_WRONG = chart("Name in speech marks", "INPUT Name", 'OUTPUT "Name"')
PET = chart("Praise a pet", "INPUT Pet", 'OUTPUT "Good dog ", Pet')
FOOD = ["INPUT Food", 'OUTPUT "I love ", Food']
SCORES = chart("A game score", "Score ← 10", "OUTPUT Score", "Score ← 15", "OUTPUT Score")
SCORE_LAST = chart("Two values, one output", "Score ← 10", "Score ← 15", "OUTPUT Score")
LIVES = chart("Lose a life", "Lives ← 3", "Lives ← 2", "OUTPUT Lives")
DOUBLE_CODE = ["INPUT Number", "Answer ← Number * 2", "OUTPUT Answer"]
DOUBLE = chart("The doubling machine", *DOUBLE_CODE)
DOUBLE_PLUS = chart("A plus sign in place of a times sign", "INPUT Number", "Answer ← Number + 2", "OUTPUT Answer")
DOUBLE_ORDER = chart("The sum comes too early", DOUBLE_CODE[1], DOUBLE_CODE[0], DOUBLE_CODE[2])
BUS_CODE = ["INPUT Children", "Cost ← Children * 3", "OUTPUT Cost"]
BUS = chart("Bus tickets", *BUS_CODE)
BUS_ORDER = chart("Bus tickets with a mistake", BUS_CODE[1], BUS_CODE[0], BUS_CODE[2])
SWEETS = ["INPUT Sweets", "INPUT Friends", "Each ← Sweets / Friends", "OUTPUT Each"]
AREA_CODE = ["INPUT Length", "INPUT Width", "Area ← Length * Width", "OUTPUT Area"]
AREA = chart("Two inputs and one sum", *AREA_CODE)
SQUARE = chart("Around a square", "INPUT Side", "Around ← Side * 4", "OUTPUT Around")
SHOP = chart("A mystery flowchart", "INPUT Price", "INPUT Paid", "Change ← Paid - Price", "OUTPUT Change")
SECONDS = chart("Another mystery flowchart", "INPUT Minutes", "Seconds ← Minutes * 60", "OUTPUT Seconds")
HOURS = ["INPUT Hours", "Minutes ← Hours * 60", "OUTPUT Minutes"]
STICKERS = chart("Football stickers", "INPUT Packs", "INPUT Given", "Stickers ← Packs * 6", "Left ← Stickers - Given", "OUTPUT Left")
PIZZA1 = ["INPUT Pizzas", "Slices ← Pizzas * 8", "OUTPUT Slices"]
PIZZA = ["INPUT Pizzas", "INPUT People", "Slices ← Pizzas * 8", "Share ← Slices / People", "OUTPUT Share"]
DOUBLES = [([7], [14]), ([0], [0]), ([25], [50])]
AREAS = [([5, 3], [15]), ([4, 4], [16]), ([10, 2], [20])]
WRONG_BOX = io_chart(("terminator", "START"), ("io", "INPUT Children"), ("process", "Cost ← Children * 3"), ("process", "OUTPUT Cost"), ("terminator", "STOP"), name="One wrong symbol")
NO_ARROW = io_chart(("terminator", "START"), ("io", "INPUT Children"), ("process", "Cost ← Children * 3"), ("io", "OUTPUT Cost"), ("terminator", "STOP"), name="One missing arrow", drop=3)
D_BOX = io_chart(("terminator", "START"), ("io", DOUBLE_CODE[0]), ("process", DOUBLE_CODE[1]), ("process", DOUBLE_CODE[2]), ("terminator", "STOP"), name="Wrong symbol")["chart"]
D_ARROW = io_chart(("terminator", "START"), ("io", DOUBLE_CODE[0]), ("process", DOUBLE_CODE[1]), ("io", DOUBLE_CODE[2]), ("terminator", "STOP"), name="Missing arrow", drop=2)["chart"]

LESSONS = [
 {"id": "input-and-output", "title": "Input and Output", "summary": "Make a flowchart for a computer. Use the parallelogram to ask for a value and to show an answer.", "steps": [
    learn("A robot that says hello",
          "<p>You meet a robot. It asks for your name. You type <strong>Ana</strong>. The robot says: Hello Ana.</p>"
          "<p>The robot is a computer. It follows steps in order, like you do. An algorithm for a computer is called a <strong>program</strong>.</p><!--term-->"
          "<p>In this section, your flowcharts are plans for small programs. <strong>Run</strong> does what the computer does.</p>",
          terms=[T2["Program"]], cheat=[{"code": "Program", "say": "An algorithm that a computer can follow"}]),
    learn("Something goes in, something comes out",
          "<p>The robot needs your name first. The name goes <strong>in</strong>. Then the robot shows its words. They come <strong>out</strong>.</p><!--term-->"
          "<p>Both go in the same symbol: a <strong>parallelogram</strong>. It looks like a rectangle that leans over.</p>",
          terms=[T2["Input"], T2["Output"]], image=img("io-symbol"), cheat=[{"code": "Parallelogram", "say": "Input or output"}, {"code": "INPUT Name", "say": "Asks for a value and keeps it under this name"}]),
    learn("What to write after OUTPUT",
          "<p>You can show two things: your own <strong>text</strong>, and a value that the program keeps.</p>"
          "<ul><li><strong>Text</strong> goes in speech marks. The screen shows it as it is.</li><li><strong>Name</strong> has no speech marks. The screen shows its value.</li><li>A <strong>comma</strong> goes between the two.</li></ul>"
          "<p>Look at the space after Hello. It keeps the two words apart.</p>",
          image=img("output-parts"), cheat=[{"code": 'OUTPUT "Hello"', "say": "Shows the word Hello"}, {"code": "OUTPUT Name", "say": "Shows the value of Name"}]),
    learn("How to read input and output",
          "<p>Read each symbol and say what the computer does.</p><!--flow-->"
          "<ol><li><strong>START.</strong></li><li><strong>INPUT Name:</strong> wait for a value. Keep it under the name Name.</li><li><strong>OUTPUT:</strong> show the text Hello. Then show the value of Name.</li><li><strong>STOP.</strong></li></ol>"
          + rows(("Ana", "Hello Ana"), ("Leo", "Hello Leo"), heads=("You type", "The screen shows")), chart=HELLO),
    learn("Worked example: from a story to a program",
          "<p><strong>Story:</strong> A program asks for the name of your dog. Then it says \u201cGood dog\u201d and the name.</p>"
          "<p>Press <strong>Next symbol</strong> to draw it.</p>",
          grow=grow(PET, "Every flowchart begins with START.", "The program must know the name first. A value goes in, so draw a parallelogram. Write INPUT and a name for the value.",
                    "Now show the words. Good dog is text, so it needs speech marks. Pet has no speech marks, because you want its value.", "There is nothing more to show, so the program stops.")),
    learn("Watch it run",
          "<p>Choose a name. Watch the value go into the box called Name. Then watch the screen.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the flowchart is the same. The input is different, so the output is different.</p>",
          watch=run(HELLO, {"Ana": ["Ana"], "Leo": ["Leo"]}, "hello", pick="Name")),
    quiz("Look at the speech marks in this flowchart. You type Ana. What does the screen show?", ["Name", "Ana", "Hello Ana", "Nothing"], 2,
         "Name is in speech marks, so it is only text. The screen shows the word Name, not its value. Now press Play and watch.", title="Predict, then run", watch=run(HELLO_WRONG, {"Ana": ["Ana"]}, "hello", oops=["Ana"], wait=True)),
    quiz("Which symbol do you use for INPUT?", ["A parallelogram", "A rectangle", "A diamond", "A symbol with round ends"], 0, "Input and output both go in a parallelogram."),
    quiz("Leo writes OUTPUT \"Hello\", Name. There is no space after Hello. The name is Mia. What does the screen show?", ["HelloMia", "Hello Mia", "Hello, Mia", "Hello Name"], 3,
         "The computer adds nothing. For a space, type it inside the speech marks: \"Hello \"."),
    fill("Tap the words to finish each sentence.", ["A value that goes in is an [[input]].", "What a program shows is an [[output]].", "Text goes in [[speech marks]].", "Both use a [[parallelogram]]."], ["diamond", "commas"],
         "Input goes in and output comes out. The leaning symbol is for both."),
    program("Your turn: give the robot a voice",
            "<p>The robot listens, but it says nothing.</p>"
            "<ol><li>Tap <strong>INPUT Name</strong>.</li><li>Tap <strong>Output</strong>. A new parallelogram goes under it.</li><li>Tap the right words.</li><li>Tap <strong>Start / Stop</strong> for STOP.</li><li>Tap <strong>Run</strong>. Type a name, then tap <strong>Enter</strong>.</li></ol>",
            HELLO["code"].split("\n"), "You want the value of Name, so Name must not be in speech marks.", [(["Ana"], ["Hello Ana"]), (["Leo"], ["Hello Leo"]), (["Mia"], ["Hello Mia"])],
            start=HELLO["code"], without=['OUTPUT "Hello ", Name', "STOP"], symbols=("terminator", "output"), extra=['OUTPUT "Hello Name"', 'OUTPUT "Name"'], scene="hello", done="The robot can say hello to anyone."),
    program("Your turn: your favourite food",
            "<p>Draw a whole program. The board is empty.</p><p><strong>Story:</strong> The program asks for a food. You type pizza. It shows: I love pizza.</p>"
            "<ol><li>Add START.</li><li>Tap <strong>Input</strong> and choose its words.</li><li>Tap <strong>Output</strong> and choose its words.</li><li>Add STOP.</li></ol>",
            FOOD, "The program must know the food before it can show it.", [(["pizza"], ["I love pizza"]), (["soup"], ["I love soup"]), (["rice"], ["I love rice"])],
            symbols=("terminator", "input", "output"), extra=['OUTPUT "I love Food"'], scene="hello", done="Your first whole program works for every food."),
    remember2(1, "You can now make a program that asks and answers.")]},

 {"id": "variables", "title": "Variables: Boxes for Values", "summary": "Keep a value in a named box, use the arrow to put a value in it, and see what happens to the old value.", "steps": [
    learn("Where does a game keep the score?",
          "<p>You play a game. You have 10 points. The game must remember this number. So it puts the 10 in a box, and the box has a name: <strong>Score</strong>.</p>"
          "<p>This box is a <strong>variable</strong>. The number in it is its <strong>value</strong>. A value can be a number or text.</p><!--term-->"
          "<p>You have used one already! In the last lesson, <strong>Name</strong> was a variable.</p>",
          terms=[T2["Variable"]], image=img("variable-box"), cheat=[{"code": "Variable", "say": "A named box that keeps a value"}]),
    learn("Put a value in the box",
          "<p>To put 10 in the box, write <strong>Score ← 10</strong>. The arrow points to the box. This is called an <strong>assignment</strong>.</p><!--term-->"
          "<p>It is something to do, so it goes in a rectangle: a process.</p>"
          + rows(("Score ← 10", "Put 10 into Score"), ("Lives ← 3", "Put 3 into Lives"), heads=("You see", "You say")),
          terms=[T2["Assignment"]], image=img("assignment-parts"), cheat=[{"code": "Score ← 10", "say": "Put 10 into Score"}]),
    learn("A new value replaces the old one",
          "<p>You win 5 more points, so now you have 15. The program does <strong>Score ← 15</strong>.</p>"
          "<p>There is room for only one value in the box. The 15 goes in. The 10 is gone, and the program cannot get it back.</p>",
          image=img("new-value"), cheat=[{"code": "Score ← 15", "say": "The new value goes in. The old one is gone"}]),
    learn("Good names for variables",
          "<p>The name tells you what is in the box. It must be one word, with no spaces.</p>"
          + rows(("Score", "Yes. You know what is in it."), ("PlayerName", "Yes. Two words are joined, with no space."), ("Player Name", "No. It has a space."), ("X", "It works, but it tells you nothing."), heads=("Name", "Is it a good name?")),
          cheat=[{"code": "PlayerName", "say": "One word, no spaces"}]),
    learn("How to read a flowchart with a variable",
          "<p>After each symbol, ask: what is in the box <strong>now</strong>?</p><!--flow-->"
          + rows(("Score ← 10", "10", ""), ("OUTPUT Score", "10", "10"), ("Score ← 15", "15", ""), ("OUTPUT Score", "15", "15"), heads=("Symbol", "In the box", "New on the screen")) +
          "<p>OUTPUT only looks in the box. It takes nothing out.</p>", chart=SCORES),
    learn("Worked example: lose a life",
          "<p><strong>Story:</strong> A game begins with 3 lives. You touch a ghost, so now you have 2. The game shows your lives.</p>"
          "<p>Press <strong>Next symbol</strong> to draw it.</p>",
          grow=grow(LIVES, "Every flowchart begins with START.", "The game begins with 3 lives. Make a box called Lives and put 3 in it. This is a process, so draw a rectangle.",
                    "Now you have 2. Use the same name, because it is the same box. The 2 replaces the 3.", "Show the value. This is an output, so draw a parallelogram. Do not use speech marks.", "The job is done, so the program stops.")),
    learn("Watch it run",
          "<p>Press <strong>Play</strong>. Look at the variable after each symbol.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the box says \u201cwas 10\u201d when 15 goes in. But the first 10 is still on the screen. A new value does not change old output.</p>",
          watch=run(SCORES, scene="score")),
    quiz("This flowchart has two assignments and one output. What does the screen show?", ["15", "10", "10 and 15", "25"], 1,
         "15 replaces 10 before the output. The program does not add the two numbers. Now press Play and watch.", title="Predict, then run", watch=run(SCORE_LAST, scene="score", wait=True)),
    quiz("Which one puts 5 into the variable Lives?", ["Lives ← 5", "5 ← Lives", "OUTPUT 5", "INPUT 5"], 0, "The name of the box comes first. The arrow points to it."),
    quiz("Which name can you use for a variable?", ["HighScore", "High Score", "My best score", "The score"], 2, "A variable name is one word, with no spaces."),
    fill("Tap the words to finish each sentence.", ["A variable is a named [[box]].", "The arrow means put [[into]].", "A variable keeps [[one]] value at a time.", "A new value [[replaces]] the old one."], ["ten", "joins"],
         "One box, one name and one value. The newest value stays."),
    program("Your turn: 5 more points",
            "<p>The player wins 5 points, but the screen still shows 10. Make it show 15.</p>"
            "<ol><li>Tap <strong>Score ← 10</strong>.</li><li>Tap <strong>Process</strong>. A new box goes under it.</li><li>Tap the right words.</li><li>Tap <strong>Run</strong>, then <strong>Submit</strong>.</li></ol>",
            SCORE_LAST["code"].split("\n"), "The new value must go in before the output.", [([], [15])], start=[SCORE_LAST["code"].split("\n")[0], "OUTPUT Score"], symbols=("process",), extra=["Score ← 5"], scene="score", done="15 went in, and 10 is gone."),
    program("Your turn: level up",
            "<p>Draw the whole program.</p><p><strong>Story:</strong> A game begins at level 1. The player wins, so the level is now 2. Then the game shows the level.</p>"
            "<ol><li>Add START.</li><li>Add two processes, in the right order.</li><li>Add an output, then STOP.</li></ol>",
            ["Level ← 1", "Level ← 2", "OUTPUT Level"], "You want the value of Level, not the word Level.", [([], [2])], symbols=("terminator", "output", "process"), extra=['OUTPUT "Level"'], scene="score",
            checks=(), done="Level 2! You used one variable two times."),
    remember2(2, "You can now keep a value and change it.")]},

 {"id": "work-it-out", "title": "Work It Out", "summary": "Use input, process and output together. Make programs that do sums for any number.", "steps": [
    learn("The doubling machine",
          "<p>Imagine a machine. You put in 7, and 14 comes out. You put in 25, and 50 comes out. It doubles every number.</p>"
          "<p>Most programs work like this machine. They have three parts:</p><ol><li><strong>Input:</strong> a value goes in.</li><li><strong>Process:</strong> the program works with it.</li><li><strong>Output:</strong> the answer comes out.</li></ol>",
          image=img("input-process-output"), cheat=[{"code": "Input, process, output", "say": "The three parts of most programs"}]),
    learn("Signs for sums",
          "<p>A keyboard has no \u00d7 or \u00f7 key. So a program uses other signs. They are called <strong>operators</strong>.</p><!--term-->"
          + rows(("+", "add", "8 + 2", "10"), ("-", "take away", "8 - 2", "6"), ("*", "multiply", "8 * 2", "16"), ("/", "divide", "8 / 2", "4"), heads=("Operator", "It means", "Example", "Answer")),
          terms=[T2["Operator"]], cheat=[{"code": "*", "say": "Multiply"}, {"code": "/", "say": "Divide"}]),
    learn("How to read a sum",
          "<p>Look at <strong>Answer ← Number * 2</strong>. Begin on the <strong>right</strong> of the arrow. Work out the sum. Then put the result in the box on the left.</p>"
          "<p>Say: \u201cTake the value of Number, multiply it by 2, and put the result into Answer.\u201d</p>"
          + rows(("Look at the sum", "Number * 2"), ("Number is 7, so change it", "7 * 2"), ("Work it out", "14"), ("Put it in the box", "Answer is now 14"), heads=("Step", "You get")),
          chart=DOUBLE, cheat=[{"code": "Answer ← Number * 2", "say": "Work out the sum, then put the result into Answer"}]),
    learn("Worked example: bus tickets",
          "<p><strong>Story:</strong> One bus ticket costs 3 dollars. A teacher types how many children there are. The program shows the cost.</p>"
          "<p>Ask three questions. What goes in? What is the sum? What comes out?</p>",
          grow=grow(BUS, "Every flowchart begins with START.", "What goes in? The number of children. It is an input, so draw a parallelogram.", "What is the sum? Each child needs 3 dollars, so multiply by 3. Keep the result in a new variable, Cost.",
                    "What comes out? The cost. Show the value of Cost.", "Test it: 10 children cost 30 dollars. The program is finished.")),
    learn("Watch it run",
          "<p>Choose a number, or type your own number and press <strong>Go</strong>.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the program puts your number into the sum. It works for every number. Try 0 too!</p>",
          watch=run(DOUBLE, {"7": [7], "25": [25]}, "double", pick="Number", own="Number")),
    quiz("This machine has + in place of *. The input is 7. What does the screen show?", ["9", "14", "72", "7"], 3,
         "7 + 2 is 9. The machine now adds 2, so it does not double. One wrong sign gives a wrong answer. Press Play and watch.", title="Predict, then run", watch=run(DOUBLE_PLUS, {"7": [7]}, "double", oops=["7"], wait=True)),
    quiz("In which order do these three parts go?", ["Input, process, output", "Process, input, output", "Output, process, input", "Input, output, process"], 1, "First the program gets a value. Then it works out the answer. Then it shows the answer."),
    quiz("6 friends share some sweets. Which process works out the sweets for each friend?", ["Each ← Sweets / 6", "Each ← Sweets * 6", "Each ← 6 / Sweets", "Sweets / 6 ← Each"], 0, "To share, divide. The sweets come first, and the box for the answer is on the left."),
    fill("Tap the missing parts. This program works out the cost of cinema snacks at 4 dollars each.", ["INPUT [[Snacks]]", "Cost ← Snacks [[*]] [[4]]", "OUTPUT [[Cost]]"], ["/", "START"],
         "Multiply the number of snacks by 4. Then show the variable that keeps the result."),
    program("Your turn: mend the machine",
            "<p>The machine has no sum, so it cannot double.</p>"
            "<ol><li>Tap <strong>INPUT Number</strong>.</li><li>Tap <strong>Process</strong>. It goes in between.</li><li>Tap the right words.</li><li>Tap <strong>Run</strong> and type 7. You should see 14.</li></ol>",
            DOUBLE_CODE, "To double a number, multiply it by 2.", DOUBLES, start=[DOUBLE_CODE[0], DOUBLE_CODE[2]], symbols=("process",), extra=["Answer ← Number + 2", "Answer ← Number / 2"], scene="double", done="The machine doubles every number."),
    program("Your turn: share the sweets",
            "<p>Draw the whole program.</p><p><strong>Story:</strong> Type how many sweets there are. Then type how many friends there are. The program shows how many sweets each friend gets.</p>"
            "<ol><li>Two values go in, so add two inputs.</li><li>Add the sum.</li><li>Show the answer.</li></ol><p>Test it with 12 sweets and 4 friends. You should see 3.</p>",
            SWEETS, "Begin with the sweets. Then divide them by the number of friends.", [([12, 4], [3]), ([20, 5], [4]), ([6, 1], [6])], extra=["Each ← Friends / Sweets"], done="Everyone gets the same number of sweets."),
    remember2(3, "You can now make a program that does a sum.")]},

 {"id": "what-does-it-do", "title": "What Does It Do?", "summary": "Read a flowchart that you have never seen before, and say what it is for.", "steps": [
    learn("A flowchart with no title",
          "<p>You find a flowchart on a piece of paper. It has no title. What is it for? You can find out, like a detective.</p>"
          "<p>What a flowchart is for is called its <strong>purpose</strong>.</p><!--term-->"
          + rows(("It inputs two numbers, multiplies them and outputs a number.", "No. This is a list of the steps."), ("It works out the area of a rectangle.", "Yes. This is the whole job."), heads=("Sentence", "Is it the purpose?")),
          terms=[T2["Purpose"]], cheat=[{"code": "Purpose", "say": "The whole job in one sentence"}]),
    learn("Three questions for a detective",
          "<p>Ask these questions about any program:</p><ol><li><strong>What goes in?</strong> Look at the inputs. Good names are clues.</li><li><strong>What is the sum?</strong> Look at the processes.</li><li><strong>What comes out?</strong> Look at the outputs.</li></ol>"
          "<p>Then say the whole job in one sentence. Begin with \u201cIt works out\u2026\u201d, \u201cIt shows\u2026\u201d or \u201cIt changes\u2026\u201d.</p>",
          cheat=[{"code": "In, sum, out", "say": "Three questions that find the purpose"}]),
    learn("Worked example: read a flowchart",
          "<p>Here is the flowchart from the paper. Try it with real numbers: 5 and 3.</p><!--flow-->"
          + rows(("What goes in?", "Length and Width", "5 and 3"), ("What is the sum?", "Length * Width", "5 * 3 = 15"), ("What comes out?", "Area", "15"), heads=("Question", "Answer", "With real numbers")) +
          "<p>A rectangle has a length and a width. Its area is the space inside it. So the purpose is: <strong>It works out the area of a rectangle.</strong></p>", chart=AREA),
    learn("Worked example: from a purpose to a flowchart",
          "<p><strong>Purpose:</strong> It works out how far it is around a square. All 4 sides of a square are the same.</p>"
          "<p>Ask the same three questions. Then draw.</p>",
          grow=grow(SQUARE, "Every flowchart begins with START.", "What goes in? The length of one side. You need only one input, because all the sides are the same.", "What is the sum? There are 4 sides, so multiply by 4.",
                    "What comes out? The way around the square.", "Test it: a side of 5 gives 20. That is right, so stop here.")),
    learn("Watch it run",
          "<p>Choose two numbers. The picture shows a garden, and the squares in it are the area.</p><!--flow-->"
          "<p><strong>What to notice:</strong> each input goes into its own box. The sum uses both boxes.</p>",
          watch=run(AREA, {"5, 3": [5, 3], "4, 4": [4, 4], "10, 2": [10, 2]}, "area", pick="Garden")),
    quiz("What is the purpose of this flowchart?", ["It works out the change that you get in a shop", "It works out the price of two things", "It inputs two numbers and takes one away", "It shows how much you paid"], 1,
         "You pay, and you get back the money that is left. That is your change. Press Play: the price is 3 and you pay 5.", title="Be a detective", watch=run(SHOP, {"3 and 5": [3, 5]}, wait=True)),
    quiz("What is the purpose of this one?", ["It changes minutes into seconds", "It changes seconds into minutes", "It changes hours into days", "It multiplies a number"], 3,
         "There are 60 seconds in one minute. Try a real number: 2 minutes give 120 seconds.", title="Another mystery", watch=run(SECONDS, {"2": [2], "5": [5]}, pick="Minutes", wait=True)),
    quiz("Which sentence gives the purpose of a program, not a step?", ["It works out the cost of the tickets", "It inputs the number of children", "It multiplies by 3", "It goes from START to STOP"], 2, "The purpose is the whole job. The other sentences tell you about only a part of it."),
    quiz("The inputs are 6 and 2. What does this flowchart show?", ["12", "8", "62", "4"], 0, "Length is 6 and Width is 2. 6 * 2 is 12.", title="Use real numbers", chart=AREA),
    fill("Tap the words to finish each sentence.", ["The purpose is the whole [[job]].", "Look at what goes [[in]] and what comes [[out]].", "Good variable [[names]] are clues.", "Try it with real [[numbers]]."], ["arrows", "step"],
         "In, sum, out. Then say the whole job in one sentence."),
    program("Your turn: does it do its job?",
            "<p>This flowchart must work out the area of a rectangle. Tap <strong>Run</strong> and type 5, then 3. You should see 15, but you see 8!</p>"
            "<ol><li>Find the box with the wrong sum. Tap it.</li><li>Tap the right words.</li><li>Run it again.</li></ol>",
            AREA_CODE, "For an area, you multiply the length by the width.", AREAS, start=[*AREA_CODE[:2], "Area ← Length + Width", AREA_CODE[3]], symbols=("process",), extra=["Area ← Length + Width"], scene="area", done="Now the flowchart does what it is for."),
    program("Your turn: draw it from the purpose",
            "<p><strong>Purpose:</strong> It changes hours into minutes. One hour has 60 minutes.</p>"
            "<p>Ask the three questions. What goes in? What is the sum? What comes out? Then draw the whole flowchart.</p>"
            "<p>Test it with 2 hours. You should see 120.</p>",
            HOURS, "Hours go in. Multiply them by 60. Minutes come out.", [([1], [60]), ([2], [120]), ([5], [300])], extra=["Minutes ← Hours / 60"], done="Your flowchart does the whole job."),
    remember2(4, "You can now say what a flowchart is for.")]},

 {"id": "find-the-mistake", "title": "Find the Mistake", "summary": "Hunt for bugs. Test a flowchart, find what is wrong and put it right.", "steps": [
    learn("The machine is broken",
          "<p>The doubling machine worked yesterday. Today you put in 7, and nothing comes out! Somebody has changed the flowchart.</p>"
          "<p>A mistake in a program is called a <strong>bug</strong>. Everyone who writes programs makes bugs. Good programmers know how to find them.</p><!--term-->",
          terms=[T2["Bug"]], cheat=[{"code": "Bug", "say": "A mistake in a program"}]),
    learn("Three kinds of bug",
          "<p>Look for these three first:</p>"
          + rows(("Wrong order", "The sum comes before the input.", "Move the box."), ("Wrong symbol", "OUTPUT is in a rectangle.", "Use a parallelogram."), ("Missing arrow", "The run gets stuck.", "Join the two symbols."), heads=("Bug", "Example", "Put it right")),
          image=img("wrong-symbol", 360), cheat=[{"code": "Order, symbols, arrows", "say": "Three places to look for a bug"}]),
    learn("Test it",
          "<p>How do you know that a program is right? You <strong>test</strong> it. Choose an input when you already know the answer. Then run the program and compare.</p><!--term-->"
          + rows(("7", "14", "14", "Right"), ("25", "50", "50", "Right"), ("7", "14", "9", "There is a bug!"), heads=("Input", "You expect", "The screen shows", "Result")) +
          "<p>One test is not enough. Test with two or three different numbers.</p>",
          terms=[T2["Test"]], cheat=[{"code": "Test", "say": "Input a number when you know the answer, then compare"}]),
    learn("Watch a bug",
          "<p>Here the sum comes before the input. Press <strong>Play</strong>.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the run stops at the sum. The box called Number is still empty, so the computer has nothing to multiply.</p>",
          watch=run(DOUBLE_ORDER, {"7": [7]}, "double", stuck=True)),
    learn("Worked example: put it right",
          "<p>Build the machine again. At each symbol, ask: does every variable that I use have a value?</p>",
          grow=grow(DOUBLE, "Every flowchart begins with START.", "The input comes first. Now Number has a value.", "The sum uses Number. It has a value, so the sum works. Now Answer has a value too.",
                    "The output uses Answer. It has a value, so the screen can show it. This is a parallelogram, not a rectangle.", "Test it: 7 gives 14. The bug is gone!")),
    quiz("There is a bug in this flowchart. You run it. What happens?", ["It stops at the sum, because Children has no value", "It shows the right cost", "It shows 0", "It asks for the number of children two times"], 2,
         "The sum uses Children, but the input comes later. The box is still empty. Press Play and watch.", title="Predict, then run", watch=run(BUS_ORDER, {"4": [4]}, wait=True, stuck=True)),
    quiz("One symbol in this flowchart is wrong. Which one?", ["OUTPUT Cost", "INPUT Children", "The sum", "STOP"], 0, "OUTPUT Cost is in a rectangle. Output goes in a parallelogram.", title="Find the bug", chart=WRONG_BOX),
    quiz("One arrow is missing. What does the program never do?", ["It never shows the cost", "It never asks for the children", "It never does the sum", "It never starts"], 1, "The run gets stuck after the sum. There is no arrow to OUTPUT Cost.", title="Find the bug", chart=NO_ARROW),
    quiz("This machine must double a number. Sam tests it with 2 and sees 4. Is the machine right?", ["No. Test it with 7 too, and you see 9", "Yes. 2 gives 4, so it is right", "Yes. It has no missing arrows", "No. The input must come last"], 3,
         "2 + 2 and 2 * 2 are both 4, so this test does not find the bug. Another number does. Press Play for 2, then for 7.", title="One test is not enough", watch=run(DOUBLE_PLUS, {"2": [2], "7": [7]}, "double", pick="Number", oops=["7"], wait=True)),
    fill("Tap the words to finish each sentence.", ["A mistake in a program is a [[bug]].", "Give a variable a [[value]] before you use it.", "Test with an input when you know the [[answer]].", "Check the order, the [[symbols]] and the arrows."], ["colour", "robot"],
         "Test first, then look in three places: order, symbols and arrows."),
    program("Bug 1 of 3: the wrong order",
            "<p>The sum comes too early. Tap <strong>Run</strong> to see the bug. Then put it right.</p>"
            "<ol><li>Tap the box with the sum. Find <strong>Delete</strong> under the board and tap it.</li><li>Tap <strong>INPUT Number</strong>.</li><li>Tap <strong>Process</strong>. The new box goes under the input.</li><li>Tap its words.</li></ol>",
            DOUBLE_CODE, "The input must come first, because the sum needs a value for Number.", DOUBLES, start=[DOUBLE_CODE[1], DOUBLE_CODE[0], DOUBLE_CODE[2]], symbols=("input", "output", "process"), scene="double", done="Number has a value before the sum. Bug 1 is gone."),
    program("Bug 2 of 3: the wrong symbol",
            "<p>One symbol has the wrong shape. Which one?</p>"
            "<ol><li>Tap the wrong symbol. Then tap <strong>Delete</strong>.</li><li>Tap the box with the sum.</li><li>Add the right symbol and tap its words.</li></ol>",
            DOUBLE_CODE, "OUTPUT Answer must be in a parallelogram.", DOUBLES, start=D_BOX, symbols=("input", "output", "process"), scene="double", done="Every step is in the right symbol. Bug 2 is gone."),
    program("Bug 3 of 3: the missing arrow",
            "<p>Tap <strong>Run</strong> and type 7. The run gets stuck!</p>"
            "<ol><li>Tap the symbol with no arrow out.</li><li>Find <strong>Join an arrow to</strong> under the board.</li><li>Choose the symbol that comes next.</li></ol>",
            DOUBLE_CODE, "Look under INPUT Number. What comes after the input?", DOUBLES, start=D_ARROW, symbols=("process",), scene="double", done="All three bugs are gone. The machine works again!"),
    remember2(5, "You can now test a flowchart and hunt for bugs.")]},

 {"id": "pizza-party", "title": "Quiz and Project: Pizza Party", "summary": "Check what you know about input, output and variables. Then make a program that shares pizza at a party.", "steps": [
    learn("Read a longer program",
          "<p>A long program has the same three parts. There can be more than one of each.</p>"
          + rows(("INPUT", "Parallelogram", "A value goes in"), ("←", "Rectangle", "A value goes into a variable"), ("OUTPUT", "Parallelogram", "The screen shows something"), heads=("You see", "Symbol", "It means")) +
          "<!--flow--><p>One pack has 6 stickers. Try 4 packs, and give away 10 stickers. Stickers is 24, so Left is 14.</p>", chart=STICKERS),
    quiz("Which two go in a parallelogram?", ["Input and output", "Input and process", "Start and stop", "Process and output"], 1, "Input and output go in a parallelogram. A process goes in a rectangle.", title="Question 1 of 8"),
    quiz("What is a variable?", ["A named box that keeps a value", "An arrow between two symbols", "A sign for a sum", "A mistake in a program"], 3, "The box has a name, and it keeps one value at a time.", title="Question 2 of 8"),
    quiz("Goals ← 2 is done. Then Goals ← 3 is done. What is in Goals now?", ["3", "2", "5", "2 and 3"], 0, "The new value replaces the old one. The program does not add them.", title="Question 3 of 8"),
    quiz("The value of Age is 12. What does OUTPUT \"Age\" show?", ["Age", "12", "Age 12", "Nothing"], 2, "Age is in speech marks, so it is text. OUTPUT Age, with no speech marks, shows 12.", title="Question 4 of 8"),
    quiz("The input is 4. What does this flowchart show?", ["12", "7", "43", "4"], 1, "Children is 4, and 4 * 3 is 12.", title="Question 5 of 8", chart=BUS),
    true_false("You can use a variable in a sum before it has a value.", False, "An empty box has nothing to add or multiply. The run stops with a mistake.", title="Question 6 of 8"),
    fill("Tap the missing parts. One egg box holds 6 eggs. How many eggs are there?", ["INPUT [[Boxes]]", "Eggs [[←]] Boxes [[*]] 6", "[[OUTPUT]] Eggs"], ["/", "START"],
         "The number of boxes goes in. Multiply it by 6, keep it in Eggs, then show it.", title="Question 7 of 8: fill in the blanks"),
    fill("Tap the words to finish each sentence.", ["The [[purpose]] is what a flowchart is for.", "A mistake in a program is a [[bug]].", "Putting a value into a variable is an [[assignment]]."], ["output", "arrow"],
         "Purpose, bug and assignment: three words that programmers use every day.", title="Question 8 of 8: fill in the blanks"),
    learn("Project: plan the party",
          "<p>You have a pizza party! Every pizza has <strong>8 slices</strong>, and everyone gets the same number. How many slices does each person get?</p>"
          "<p>Do it by hand first, with 3 pizzas and 4 people:</p>"
          + rows(("How many slices are there?", "3 * 8 = 24", "Slices ← Pizzas * 8"), ("How many for each person?", "24 / 4 = 6", "Share ← Slices / People"), heads=("Question", "By hand", "In the flowchart")) +
          "<p>Now you know the answer for one party: 6. You can test your program with it. You will build it in two parts.</p>", project=True),
    program("Project 1 of 2: count the slices",
            "<p>Make a program that shows how many slices there are in total.</p>"
            "<ul><li>Input the number of pizzas.</li><li>Work out the slices. Each pizza has 8.</li><li>Output the slices.</li></ul>"
            "<p>Test it with 3 pizzas. You should see 24.</p>",
            PIZZA1, "Multiply the number of pizzas by 8.", [([3], [24]), ([1], [8]), ([5], [40])], extra=["Slices ← Pizzas + 8"], scene="pizza", done="You know how many slices there are. Now share them.", project=True),
    program("Project 2 of 2: share the pizza",
            "<p>The first part is on the board. Now finish the program.</p>"
            "<ul><li>Tap <strong>INPUT Pizzas</strong>. Add another input for the people.</li><li>Tap the slices box. Add the sum for one person\u2019s share.</li><li>Output the share. Then STOP.</li></ul>"
            "<p>Test it with 3 pizzas and 4 people. You should see 6.</p>",
            PIZZA, "To share, divide. The slices come first: Slices / People.", [([3, 4], [6]), ([5, 10], [4]), ([2, 1], [16]), ([1, 8], [1])], start=PIZZA1[:2], without=["STOP"],
            extra=["Share ← People / Slices", "Slices ← Pizzas * 10"], scene="pizza", done="Everyone gets the same. Enjoy the party!", project=True),
    learn("Remember",
          "<p>You finished Section 2. Your flowcharts can ask, work out and answer. Next, you will make programs that choose.</p>"
          "<p><strong>Bonus, if you like:</strong> some shops cut a pizza into 10 slices. Go back to the project and change one box. With 2 pizzas and 5 people, you should see 4. "
          "<strong>Submit</strong> will not pass this one, because it tests for 8 slices.</p>", remember=REM2[6])]},
]

if __name__ == "__main__":
    save(2, LESSONS)
