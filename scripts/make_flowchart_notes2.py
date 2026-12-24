"""Builds content/flowchart-course/notes-2.json (Flowcharts Basic, Section 2 notes: the same theory in full, for revision and printing).
Key word cards, alt text, Remember points and flowcharts come from make_flowchart_section2.py. Run: python3 scripts/make_flowchart_notes2.py
Section 3: from make_flowchart_notes2 import terms2, ptask."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_flowchart_notes1 import im, save_notes, wrong   # noqa: E402
from make_flowchart_section2 import (T2, REM2, IO, chart, grow, rows, run, program, io_chart, HELLO, SCORES, DOUBLE, DOUBLE_ORDER, AREA, SECONDS, PIZZA)   # noqa: E402


def terms2(*names):
    return [{"term": T2[n]["word"], "say": T2[n]["say"], "eg": T2[n]["eg"]} for n in names]


def ptask(level, title, text, answer, cases, *explain, **more):
    """A program to draw on the notes page. more: the same options as program() in make_flowchart_section2.py."""
    d = program(title, "", answer, "", cases, **more)
    return {"level": level, "title": title, "task": f"<p>{text}</p>", "starter": {"flow": d["flow"], "checks": [{"type": c["type"]} for c in d["checks"]]},
            "solution": chart(title, *answer), "explain": '<ul class="pc-points">' + "".join(f"<li>{e}</li>" for e in explain) + "</ul>"}


COLOUR = ["INPUT Colour", 'OUTPUT "I like ", Colour']
CITY = ["INPUT City", 'OUTPUT "Welcome to ", City']
TEAMS = ["INPUT Home", "INPUT Away", 'OUTPUT Home, " plays ", Away']
GOALS = ["Goals ← 0", "Goals ← 1", "OUTPUT Goals"]
TEMP = ["Heat ← 20", "OUTPUT Heat", "Heat ← 25"]
PENS = ["Pens ← 12", "Pens ← 11", "OUTPUT Pens"]
LEGS = ["INPUT Spiders", "Legs ← Spiders * 8", "OUTPUT Legs"]
AGE = ["INPUT Age", "NextAge ← Age + 1", "OUTPUT NextAge"]
CARDS = ["INPUT Cards", "INPUT Players", "Each ← Cards / Players", "OUTPUT Each"]
WEEKS = ["INPUT Weeks", "Days ← Weeks * 7", "OUTPUT Days"]
SEATS = ["INPUT Rows", "INPUT Seats", "Total ← Rows * Seats", "OUTPUT Total"]
METRES = ["INPUT Metres", "Centimetres ← Metres * 100", "OUTPUT Centimetres"]
LEFT = ["INPUT Money", "INPUT Price", "Left ← Money - Price", "OUTPUT Left"]
EGGS = ["INPUT Boxes", "Eggs ← Boxes * 6", "OUTPUT Eggs"]
HALF = ["INPUT Number", "Half ← Number / 2", "OUTPUT Half"]
TICKETS = ["INPUT Adults", "INPUT Children", "Cost ← Adults * 10", "Total ← Cost + Children", "OUTPUT Total"]
JUICE = ["INPUT Bottles", "Cups ← Bottles * 5", "OUTPUT Cups"]
BEADS = ["INPUT Bags", "INPUT Friends", "Beads ← Bags * 20", "Each ← Beads / Friends", "OUTPUT Each"]
EGG_BOX = io_chart(("terminator", "START"), ("process", EGGS[0]), ("process", EGGS[1]), ("io", EGGS[2]), ("terminator", "STOP"), name="Wrong symbol")["chart"]

CONCEPTS = [
 {"id": "programs-input-and-output", "lesson": "input-and-output", "title": "Programs, input and output",
  "intro": "<p>A <strong>program</strong> is an algorithm that a computer can follow. A flowchart is a good plan for a program.</p>"
           "<p>Most programs need a value from you. This value is an <strong>input</strong>. The program also shows something on the screen. This is an <strong>output</strong>. Both go in a <strong>parallelogram</strong>.</p>"
           "<p>After INPUT, write a name for the value. After OUTPUT, write what to show:</p>"
           + rows(('OUTPUT "Hello"', "The text in the speech marks", "Hello"), ("OUTPUT Name", "The value of Name", "Ana"), ('OUTPUT "Hello ", Name', "The text, then the value", "Hello Ana"), heads=("You write", "It shows", "On the screen")),
  "terms": terms2("Program", "Input", "Output"),
  "steps": ["Find what goes in. Draw a parallelogram with INPUT and a name.", "Find what comes out. Draw a parallelogram with OUTPUT.", "Put your own text in speech marks.", "Do not put the name of a value in speech marks.", "If the text and the value touch, add a space inside the speech marks."],
  "images": [im("io-symbol"), im("output-parts")],
  "example": {"title": "say hello", "intro": "<p>Choose a name. Watch the variable box and the screen.</p>", "watch": run(HELLO, {"Ana": ["Ana"], "Leo": ["Leo"]}, "hello", pick="Name"),
              "explain": ["START: begin here.", "INPUT Name: the program waits. You type Ana, and the value goes in.", "OUTPUT: \u201cHello \u201d is text, so it shows as it is. Name has no speech marks, so its value shows.", "The screen says Hello Ana. Then the program stops."]},
  "mistakes": [wrong('OUTPUT "Name"', "The screen shows the word Name, not the value.", "OUTPUT Name"),
               wrong("OUTPUT Good morning", "The computer looks for a value called Good.", 'OUTPUT "Good morning"'),
               wrong('OUTPUT "Hello", Name', "There is no space, so the screen shows HelloAna.", 'OUTPUT "Hello ", Name')],
  "remember": REM2[1],
  "practice": [
    ptask("Easy", "I like blue", "This program shows the wrong thing: I like Colour. Tap the output, then tap the right words.", COLOUR, [(["blue"], ["I like blue"]), (["red"], ["I like red"]), (["green"], ["I like green"])], "Colour was in speech marks. Now the value shows.", start=[COLOUR[0], 'OUTPUT "I like Colour"'], symbols=("output",), extra=['OUTPUT "I like Colour"']),
    ptask("Medium", "Welcome", "Draw the whole program. It asks for a city. For Paris, it shows: Welcome to Paris.", CITY, [(["Paris"], ["Welcome to Paris"]), (["Cairo"], ["Welcome to Cairo"]), (["Lima"], ["Welcome to Lima"])], "The input comes first. Then the program knows the city.", symbols=IO[:3], extra=['OUTPUT "Welcome to City"']),
    ptask("Challenge", "Match day", "Draw the whole program. It asks for the home team, then the away team. For Reds and Blues, it shows: Reds plays Blues.", TEAMS, [(["Reds", "Blues"], ["Reds plays Blues"]), (["Lions", "Bears"], ["Lions plays Bears"]), (["Stars", "Suns"], ["Stars plays Suns"])], "Two values go in, so there are two inputs.", "One output can show a value, then text, then another value.", symbols=IO[:3])]},

 {"id": "variables-and-assignment", "lesson": "variables", "title": "Variables and assignment",
  "intro": "<p>A <strong>variable</strong> is a box with a name. It keeps a value, such as a number or text. The value can change while the program runs.</p>"
           "<p>There are two ways to put a value in a variable:</p><ul><li><strong>INPUT Score:</strong> the user types the value.</li><li><strong>Score ← 10:</strong> the program puts it in. This is an <strong>assignment</strong>. It goes in a rectangle.</li></ul>"
           "<p>Say the arrow as \u201cput into\u201d: put 10 into Score.</p><p>A box has room for only one value. When a new value goes in, the old one is gone.</p>",
  "terms": terms2("Variable", "Assignment"),
  "steps": ["Choose a name that tells you what is in the box.", "Write the name as one word, with no spaces.", "Draw the arrow so that it points to the name.", "Write the value on the right.", "To change the value, use the same name again."],
  "images": [im("variable-box"), im("assignment-parts"), im("new-value")],
  "example": {"title": "a game score", "intro": "<p>Press Play. After each symbol, look at the box called Score.</p>", "watch": run(SCORES, scene="score"),
              "explain": ["Score ← 10: the box was empty, and now it has 10.", "OUTPUT Score: the screen shows 10. The 10 also stays in the box.", "Score ← 15: 15 goes in, and 10 is gone.", "OUTPUT Score: the screen shows 15 under the 10. Old output does not change."]},
  "mistakes": [wrong("10 ← Score", "The arrow must point to the name of the box.", "Score ← 10"),
               wrong("High Score ← 10", "A variable name has no spaces.", "HighScore ← 10"),
               wrong("Score ← 10 in a parallelogram", "Nothing goes in from the user, and nothing shows.", "Score ← 10 in a rectangle")],
  "remember": REM2[2],
  "practice": [
    ptask("Easy", "One goal", "Your team scores, but the program still shows 0. Add the missing process, so that it shows 1.", GOALS, [([], [1])], "The new value goes in before the output.", start=[GOALS[0], GOALS[2]], symbols=("process",), extra=["Goals ← 2"]),
    ptask("Medium", "Too warm too soon", "The heater begins at 20. The program must show 20, but it shows 25. Two boxes have changed places. Tap each wrong symbol and choose Delete. Then add it again in the right place.", TEMP, [([], [20])], "The output must come before the new value.", "Show 20 first. Then change it to 25.", start=[TEMP[0], TEMP[2], TEMP[1]], symbols=("output", "process")),
    ptask("Challenge", "Lend a pen", "Draw the whole program. You have 12 pens. You lend one to a friend, so now you have 11. Show how many pens you have.", PENS, [([], [11])], "It is the same box, so use the same name two times.", extra=['OUTPUT "Pens"'], symbols=("terminator", "output", "process"))]},

 {"id": "input-process-and-output", "lesson": "work-it-out", "title": "Input, process, output",
  "intro": "<p>Most programs have three parts. First, values go in. Then the program works with them. Last, it shows the answer.</p>"
           "<p>The work is often a sum. The sign that tells the computer what to do is an <strong>operator</strong>:</p>"
           + rows(("+", "add", "9 + 3 is 12"), ("-", "take away", "9 - 3 is 6"), ("*", "multiply", "9 * 3 is 27"), ("/", "divide", "9 / 3 is 3"), heads=("Operator", "It means", "Example"))
           + "<p>To read <strong>Answer ← Number * 2</strong>, begin on the right. Work out the sum. Then put the result into the box on the left.</p>",
  "terms": terms2("Operator"),
  "steps": ["Ask: what goes in? Draw an input for each value.", "Ask: what is the sum? Draw a process and keep the result in a new variable.", "Ask: what comes out? Draw an output with this variable.", "Do the sum by hand for one number. Then run the program and compare."],
  "images": [im("input-process-output")],
  "example": {"title": "the doubling machine", "intro": "<p>Choose a number, or type your own number and press Go.</p>", "watch": run(DOUBLE, {"7": [7], "25": [25]}, "double", pick="Number", own="Number"),
              "explain": ["INPUT Number: 7 goes into the box called Number.", "The sum is Number * 2. Number is 7, so this is 7 * 2.", "7 * 2 is 14. The 14 goes into Answer.", "OUTPUT Answer: the screen shows 14."]},
  "mistakes": [wrong("Answer ← Number x 2", "A computer reads x as a name, not as multiply.", "Answer ← Number * 2"),
               wrong("Number * 2", "The result goes nowhere. No box keeps it.", "Answer ← Number * 2"),
               wrong("Each ← Friends / Sweets", "The numbers are the wrong way round.", "Each ← Sweets / Friends")],
  "remember": REM2[3],
  "practice": [
    ptask("Easy", "Spider legs", "One spider has 8 legs. The program has no sum. Add it between the two boxes.", LEGS, [([1], [8]), ([3], [24]), ([10], [80])], "Multiply the number of spiders by 8.", start=[LEGS[0], LEGS[2]], symbols=("process",), extra=["Legs ← Spiders + 8"]),
    ptask("Medium", "Next birthday", "Draw the whole program. You type your age. It shows how old you will be on your next birthday.", AGE, [([11], [12]), ([13], [14]), ([40], [41])], "You will be one year older, so add 1.", extra=["NextAge ← Age * 1"]),
    ptask("Challenge", "Deal the cards", "Draw the whole program. Type the number of cards, then the number of players. It shows how many cards each player gets. 20 cards and 4 players gives 5.", CARDS, [([20, 4], [5]), ([52, 2], [26]), ([30, 5], [6])], "Share means divide. The cards come first.", extra=["Each ← Players / Cards"])]},

 {"id": "the-purpose-of-a-flowchart", "lesson": "what-does-it-do", "title": "The purpose of a flowchart",
  "intro": "<p>The <strong>purpose</strong> of a flowchart is what it is for. It is the whole job in one sentence.</p>"
           "<p>Do not list the steps. \u201cIt inputs a number and multiplies it by 60\u201d is a list. \u201cIt changes minutes into seconds\u201d is the purpose.</p>"
           "<p>The names of the variables are clues. Real numbers help too. Put them in and see what comes out.</p>",
  "terms": terms2("Purpose"),
  "steps": ["Look at the inputs. What goes in?", "Look at the processes. What is the sum?", "Look at the outputs. What comes out?", "Try it with real numbers.", "Say the whole job. Begin with \u201cIt works out\u201d, \u201cIt shows\u201d or \u201cIt changes\u201d."],
  "example": {"title": "a mystery flowchart", "intro": "<p>What is this flowchart for? Run it, then read the answer.</p>", "watch": run(SECONDS, {"2": [2], "5": [5]}, pick="Minutes"),
              "explain": ["Minutes go in.", "The sum multiplies them by 60. There are 60 seconds in one minute.", "Seconds come out. 2 gives 120.", "So the purpose is: it changes minutes into seconds."]},
  "watch": run(AREA, {"5, 3": [5, 3], "10, 2": [10, 2]}, "area", pick="Garden"),
  "mistakes": [wrong("It multiplies two numbers", "This tells you a step, not the job.", "It works out the area of a rectangle"),
               wrong("It is a flowchart with 6 symbols", "This tells you what it looks like.", "Say what you can use it for"),
               wrong("A ← B * C", "These names give no clues.", "Area ← Length * Width")],
  "remember": REM2[4],
  "practice": [
    ptask("Easy", "Weeks and days", "The purpose is to change weeks into days. But the sum is wrong! Tap it, then tap the right words.", WEEKS, [([1], [7]), ([2], [14]), ([10], [70])], "One week has 7 days, so multiply by 7.", start=[WEEKS[0], "Days ← Weeks / 7", WEEKS[2]], symbols=("process",), extra=["Days ← Weeks / 7", "Days ← Weeks + 7"]),
    ptask("Medium", "Seats in a hall", "Draw it from its purpose. It works out how many seats a hall has. Type the number of rows, then the seats in one row. 10 rows of 12 gives 120.", SEATS, [([10, 12], [120]), ([5, 5], [25]), ([1, 8], [8])], "Every row has the same number of seats, so multiply.", extra=["Total ← Rows + Seats"]),
    ptask("Challenge", "Metres and centimetres", "Draw it from its purpose. It changes metres into centimetres. There are 100 centimetres in one metre.", METRES, [([1], [100]), ([3], [300]), ([12], [1200])], "Metres go in and centimetres come out. Multiply by 100.", extra=["Centimetres ← Metres / 100"])]},

 {"id": "bugs-and-tests", "lesson": "find-the-mistake", "title": "Bugs and tests",
  "intro": "<p>A <strong>bug</strong> is a mistake in a program. To find one, you <strong>test</strong> the program. You choose an input when you already know the answer, and you compare.</p>"
           "<p>Look in three places first:</p>"
           + rows(("Order", "Does every variable have a value before you use it?"), ("Symbols", "Are input and output in parallelograms? Are sums in rectangles?"), ("Arrows", "Does every symbol lead on to the next one?"), heads=("Check", "Ask"))
           + "<p>Sometimes the run does not stop, but the answer is wrong. Then look at the sum: is the operator right?</p>",
  "terms": terms2("Bug", "Test"),
  "steps": ["Choose a number. Work out the answer by hand.", "Run the program with this number.", "Compare. If the answers are not the same, there is a bug.", "Check the order, the symbols, the arrows and the sum.", "Put it right. Then test again, with two or three numbers."],
  "images": [im("wrong-symbol", 360)],
  "example": {"title": "the sum comes too early", "intro": "<p>Press Play. The run stops at the bug.</p>", "watch": run(DOUBLE_ORDER, {"7": [7]}, "double", stuck=True),
              "explain": ["The first box is a sum with Number.", "Nobody has typed a value yet, so the box called Number is empty.", "The run stops, and the message says which variable has no value.", "Put it right: move INPUT Number above the sum."]},
  "mistakes": [wrong("Test it one time only", "2 + 2 and 2 * 2 are both 4, so 2 hides the bug.", "Test it with 2, 7 and 25"),
               wrong("Run it and trust the screen", "You do not know if the answer is right.", "Work out the answer by hand first"),
               wrong("Change many boxes at once", "You cannot see which change helped.", "Change one thing, then test again")],
  "remember": REM2[5],
  "practice": [
    ptask("Easy", "Change from the shop", "You have 10 and the price is 3. The program must show 7, but it shows 13. Find the bug and put it right.", LEFT, [([10, 3], [7]), ([5, 5], [0]), ([20, 1], [19])], "The operator was +. To find what is left, take away.", start=[*LEFT[:2], "Left ← Money + Price", LEFT[3]], symbols=("process",), extra=["Left ← Money + Price"]),
    ptask("Medium", "A box of eggs", "One symbol has the wrong shape. Tap it and choose Delete. Then tap START and add the right symbol.", EGGS, [([1], [6]), ([2], [12]), ([5], [30])], "INPUT Boxes was in a rectangle. It goes in a parallelogram.", start=EGG_BOX, symbols=("input", "output", "process")),
    ptask("Challenge", "Half a number", "Two bugs! The sum comes too early, and it is the wrong sum. Delete the sum. Then add the right one in the right place. For 10, you should see 5.", HALF, [([10], [5]), ([4], [2]), ([50], [25])], "First give Number a value. Then use it.", "Half means divide by 2.", start=["Half ← Number * 2", HALF[0], HALF[2]], symbols=("input", "output", "process"), extra=["Half ← Number * 2"])]},

 {"id": "plan-a-program", "lesson": "pizza-party", "title": "Plan a program",
  "intro": "<p>Some problems need more than one sum. Do the problem by hand first. Then turn each sum into a process.</p>"
           "<p><strong>Problem:</strong> You have 3 pizzas and 4 people. Each pizza has 8 slices. How many slices does each person get?</p>"
           + rows(("How many slices are there?", "3 * 8 = 24", "Slices ← Pizzas * 8"), ("How many for each person?", "24 / 4 = 6", "Share ← Slices / People"), heads=("Question", "By hand", "In the flowchart")),
  "steps": ["Read the problem to the end.", "Do it by hand with small numbers.", "Write down what goes in and what comes out.", "Turn each sum into a process, in the same order.", "Test it with the numbers that you used."],
  "example": {"title": "pizza party", "intro": "<p>Press Next symbol to draw it.</p>",
              "grow": grow(chart("Pizza party", *PIZZA), "Every flowchart begins with START.", "The first value that goes in: how many pizzas?", "The second value: how many people?", "First sum. Each pizza has 8 slices, so multiply by 8.",
                           "Second sum. Share the slices, so divide by the number of people. Slices has a value now, so you can use it.", "Show the answer.", "Test it: 3 pizzas and 4 people give 6."),
              "explain": ["Two values go in, so there are two inputs.", "There are two sums, so there are two processes.", "The second sum uses the result of the first. The order matters.", "One value comes out, so there is one output."]},
  "mistakes": [wrong("Share ← People / Slices", "This shares the people, not the slices.", "Share ← Slices / People"),
               wrong("The second sum comes first", "Slices has no value yet, so the run stops.", "Do the sums in order"),
               wrong("Test it with 1 pizza and 8 people", "8 / 8 is 1 both ways round, so it hides a bug.", "Also test 3 pizzas and 4 people")],
  "remember": REM2[6],
  "practice": [
    ptask("Easy", "Cups of juice", "Draw the whole program. One bottle fills 5 cups. Type the number of bottles. It shows the number of cups.", JUICE, [([1], [5]), ([4], [20]), ([10], [50])], "One input, one sum and one output.", extra=["Cups ← Bottles / 5"]),
    ptask("Medium", "Museum tickets", "Draw the whole program. An adult pays 10 dollars and a child pays 1 dollar. Type the adults, then the children. 2 adults and 3 children pay 23.", TICKETS, [([2, 3], [23]), ([1, 0], [10]), ([4, 6], [46])], "First work out the cost for the adults.", "Then add 1 dollar for each child. That is the same as adding the number of children."),
    ptask("Challenge", "Beads for bracelets", "Draw the whole program. One bag has 20 beads. Type the bags, then the friends. It shows how many beads each friend gets. 3 bags and 4 friends gives 15.", BEADS, [([3, 4], [15]), ([1, 2], [10]), ([5, 10], [10])], "It works like the pizza party: multiply first, then divide.", extra=["Each ← Friends / Beads"])]},
]

if __name__ == "__main__":
    save_notes(2, "Section 2 Notes: Your First Programs", "Input, output, variables, sums, the purpose of a flowchart and how to find bugs, with worked examples and programs to draw.", CONCEPTS)
