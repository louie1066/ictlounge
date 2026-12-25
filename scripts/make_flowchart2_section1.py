"""Builds content/flowchart-course-2/section-1.json (Flowcharts Advanced, Section 1 Plan the Solution). Run: python3 scripts/make_flowchart2_section1.py
Key words, Remember boxes, the project and the quizzes were approved by Mark (claude/flowchart-advanced-section1-proposal.md). The helpers are in make_flowchart_section1.py to 4.
Pictures: node scripts/make_flowchart2_diagrams.js. Tests: node scripts/test_flowchart_course.js. Syllabus: Cambridge 0478 for 2026 to 2028, topic 7 (pages 25, 26, 33, 35 to 44).

New here:
  tree(ask, spec, explain)          a structure diagram to finish. spec: diagram(name, ["Job", ["part", "part"]], ...), and "*" in front of a word makes its box empty
  sort(ask, groups, items, explain) parts to put in groups
  sub(spec, name, *code)            a subroutine with its own flowchart beside the main one
  beside(pseudo, python)            the flowchart beside its pseudocode, with "See it in Python" and the exam note
Wording: for a 13-year-old, one idea in each sentence, and nothing that only Flowcharts Basic explains."""
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "scripts")]
from generate import pc_pseudo   # noqa: E402
import make_flowchart_section1 as one   # noqa: E402
from make_flowchart_section1 import ALT, chart, choose, fill, grow, laid_out, quiz, rows, save, until   # noqa: E402
from make_flowchart_section2 import run   # noqa: E402
from make_flowchart_section3 import learn, out, program, signs, true_false   # noqa: E402
from make_flowchart_section4 import loop, same   # noqa: E402

FC2 = ROOT / "content" / "flowchart-course-2"
one.NAMES["subroutine"] = "Subroutine"
IO = ("terminator", "input", "output", "process")
ASK = ("terminator", "input", "output", "process", "decision")

T21 = {w: {"word": w, "say": s, "eg": e} for w, s, e in (
    ("Program development life cycle", "The four stages of making a program.", "Analysis, design, coding, testing"),
    ("Analysis", "Find out what the problem is and what the program must do.", "Ask the stall owner what she needs"),
    ("Abstraction", "Keep the details that matter. Leave out the rest.", "Keep the price, not the colour of the cake"),
    ("Design", "Plan how the program will work, before you write code.", "Draw a flowchart"),
    ("Coding", "Write the program in a programming language.", "Python"),
    ("Iterative testing", "Test each part while you write it. Fix it, then test it again.", "Test the cost before you add the change"),
    ("Testing", "Run the finished program with test data, to check that it works.", "2 cakes, 10 paid: the change must be 4"),
    ("Sub-system", "A smaller system inside a bigger system.", "The payment part of a shop app"),
    ("Decomposition", "Break a big problem into smaller parts.", "Take the order, work out the change, show it"),
    ("Input", "Data that goes into the system.", "Number of cakes"),
    ("Process", "Work that is done on the data.", "Cost ← Cakes * 3"),
    ("Output", "Information that comes out of the system.", "The change"),
    ("Storage", "Data that is kept to use later.", "A file of today\u2019s sales"),
    ("Structure diagram", "A diagram that shows a system split into sub-systems, level by level.", "The whole job is at the top"),
    ("Subroutine", "A named set of steps with its own flowchart. Use its name to run it.", "Heat oven"),
    ("Condition", "A test that is true or false.", "Paid >= Cost"),
    ("Pseudocode", "The steps of an algorithm, written in words that look like code.", "OUTPUT Cost"),
    ("Assignment", "Store a value in a variable.", "Cost ← 6"),
    ("Selection", "Choose which steps to do.", "IF ... THEN ... ELSE ... ENDIF"),
    ("Iteration", "Do steps again and again.", "REPEAT ... UNTIL"))}
REM21 = {k: [signs(x) for x in v] for k, v in {
    1: ["The four stages are analysis, design, coding and testing.", "If a test finds a mistake, go back, fix it and test again."],
    2: ["Split every problem into inputs, processes, outputs and storage.", "Keep splitting until each part does one small job."],
    3: ["Put the whole job at the top and smaller jobs below it.", "A structure diagram shows which jobs there are. A flowchart shows their order."],
    4: ["Write exact conditions: <strong>x > y</strong>, not \u201cx is greater than y\u201d.", "A subroutine has its own flowchart, with its own start and stop."],
    5: ["A decision becomes IF. An arrow that goes back becomes a loop.", "REPEAT stops when the UNTIL condition is true."],
    6: ["Test the numbers at the edge: 50 and 51 students."],
}.items()}
ALT.update({
    "life-cycle": "Four boxes in a row down the page, joined by arrows: 1 Analysis, find out what is needed. 2 Design, plan it. 3 Coding, write it. 4 Testing, check it. An orange arrow goes back up from Testing, with the words: found a mistake, go back and fix it.",
    "abstraction": "Two lists about a cake stall. Keep, with a tick: the price of a cake, how many cakes, how much money. Leave out, with a cross: the colour of the cake, the name of the customer, the weather.",
    "iterative-testing": "A loop of three boxes: write a small part, test it, fix it. The arrow from fix it goes back to test it. When the test is right, the way out goes to the next part.",
    "sub-systems": "A big box called Shop app holds three smaller boxes: Find an item, Basket and Payment. The Payment box holds two boxes that are smaller still: Check the card and Send a receipt.",
    "four-parts": "Input, process and output in a row, joined by arrows. Input: cakes and money paid. Process: work out the cost and the change. Output: show the change. Below them is storage, a file of sales, joined to the process box.",
    "tree-parts": "A structure diagram with labels. The top box, Cake stall, is the whole job. Under it are three smaller jobs: Take the order, Work out the change and Finish the sale. Under Take the order are two small tasks: Input the cakes and Input the money.",
    "six-symbols": "The six flowchart symbols with their names. Terminator: round ends, START. Input or output: a parallelogram, INPUT Paid. Process: a rectangle, Cost \u2190 6. Decision: a diamond, Paid >= Cost? Subroutine: a rectangle with a double line on the left and right, Heat oven. Flow line: an arrow.",
    "subroutine-symbol": "Two separate flowcharts. On the left, the main flowchart has the subroutine symbol, a box with double sides and the name Heat oven. On the right is the flowchart of the subroutine. It begins with the name Heat oven and ends with STOP. A dotted arrow shows the jump to it, and another shows the way back.",
    "if-in-pseudocode": "A decision beside its pseudocode. The diamond Weight > 20? matches the line IF Weight > 20. The Yes path matches the lines under THEN. The No path matches the lines under ELSE. The place where the paths join matches ENDIF.",
    "repeat-in-pseudocode": "A loop beside its pseudocode. The first box of the loop matches the line REPEAT and the steps under it. The diamond Height >= Depth? matches the line UNTIL Height >= Depth. The No arrow goes back to the top of the loop. The Yes arrow goes on.",
})
EXAM = "<p><strong>Exam note:</strong> in Cambridge 0478 exams up to 2028, write your answers in pseudocode. Python gets no marks there, except in the 15-mark question.</p>"


def img(name, height=480):
    return {"src": f"flowchart-course-2/{name}.svg", "alt": ALT[name], "width": 640, "height": height}


def diagram(name, *jobs, extra=(), why=None):
    """A structure diagram. jobs: ["Take the order", ["Input the cakes", ...]]. A word that begins with * is an empty box."""
    def part(t):
        return {"t": t.lstrip("*"), **({"gap": True} if t[0] == "*" else {})}
    return {"name": name, "root": {"t": name, "kids": [{**part(j[0]), **({"kids": [part(x) for x in j[1]]} if len(j) > 1 else {})} for j in jobs]},
            **({"extra": list(extra)} if extra else {}), **({"why": list(why)} if why else {})}


def tree(ask, spec, explain, **more):
    return {"type": "tree", "ask": ask, "tree": spec, "explain": explain, **more}


def sort(ask, groups, items, explain, **more):
    return {"type": "sort", "ask": ask, "sort": {"groups": list(groups), "items": [list(i) for i in items]}, "explain": explain, **more}


def sub(spec, name, *code):
    return {**spec, "sub": {"name": name, "code": "\n".join(code)}}


def python(lines):
    return (f'<details class="pc-hint"><summary>See it in Python</summary><pre class="pc-code"><code>{escape(chr(10).join(lines), quote=False)}</code></pre>{EXAM}</details>')


def beside(pseudo, code=None):
    return f'<div class="pc-pair"><div class="pc-pair-col"><p class="pc-pair-label">Flowchart</p><!--flow--></div>{pc_pseudo(pseudo, "Pseudocode")}</div>' + (python(code) if code else "")


def remember(n, line):
    return learn("Remember", f"<p>{line}</p>", remember=REM21[n])


def cases(d):
    return [(list(a), list(b)) for a, b in d]


STALL = ["INPUT Cakes", "INPUT Paid", "Cost ← Cakes * 3", "Change ← Paid - Cost", "OUTPUT Change"]
STALL_BUG = [x.replace("Paid - Cost", "Cost - Paid") for x in STALL]
ENOUGH = ["INPUT Cakes", "INPUT Paid", "Cost ← Cakes * 3", *choose("Paid >= Cost?", ["OUTPUT Paid - Cost"], out("Not enough"))]
SWIM = ["INPUT Lengths", "Distance ← Lengths * 25", "OUTPUT Distance"]
OVEN = ["INPUT Temp", *choose("Temp < 200?", ["CALL Heat oven"]), "OUTPUT Temp"]
HEAT = until("Temp >= 200?", "Temp ← Temp + 10")
POSTER = ["CALL Stars", *out("Show tonight"), "CALL Stars"]
STARS = out("* * * * *")
PHONE = ["INPUT Battery", *choose("Battery < 20?", out("Charge me")), *choose("Battery = 100?", out("Full"))]
PARCEL = ["INPUT Weight", *choose("Weight > 20?", out("Too heavy"), out("Accepted"))]
FROG = ["INPUT Depth", "Height ← 0", "Jumps ← 0", *until("Height >= Depth?", "Height ← Height + 3", "Jumps ← Jumps + 1"), "OUTPUT Jumps"]
BEAN = ["INPUT Target", "Height ← 5", "Days ← 0", *until("Height >= Target?", "Height ← Height * 2", "Days ← Days + 1"), "OUTPUT Days"]
TIP = ["INPUT Bill", *choose("Bill >= 50?", ["Bill ← Bill - 5"]), "OUTPUT Bill"]
TRIP = ["INPUT Students", "Coaches ← 0", *until("Coaches * 50 >= Students?", "Coaches ← Coaches + 1"), "Cost ← Coaches * 400", "OUTPUT Coaches", "OUTPUT Cost"]
TRIP_DIV = ["INPUT Students", "Coaches ← DIV(Students, 50)", *choose("MOD(Students, 50) > 0?", ["Coaches ← Coaches + 1"]), "Cost ← Coaches * 400", "OUTPUT Coaches", "OUTPUT Cost"]

P_STALL = STALL
P_PARCEL = ["INPUT Weight", "IF Weight > 20", "  THEN", '    OUTPUT "Too heavy"', "  ELSE", '    OUTPUT "Accepted"', "ENDIF"]
P_FROG = ["INPUT Depth", "Height ← 0", "Jumps ← 0", "REPEAT", "    Height ← Height + 3", "    Jumps ← Jumps + 1", "UNTIL Height >= Depth", "OUTPUT Jumps"]
P_BEAN = ["INPUT Target", "Height ← 5", "Days ← 0", "REPEAT", "    Height ← Height * 2", "    Days ← Days + 1", "UNTIL Height >= Target", "OUTPUT Days"]
P_TIP = ["INPUT Bill", "IF Bill >= 50", "  THEN", "    Bill ← Bill - 5", "ENDIF", "OUTPUT Bill"]
P_TRIP = ["INPUT Students", "Coaches ← 0", "REPEAT", "    Coaches ← Coaches + 1", "UNTIL Coaches * 50 >= Students", "Cost ← Coaches * 400", "OUTPUT Coaches", "OUTPUT Cost"]
P_TRIPLE = ["Number ← 2", "REPEAT", "    Number ← Number * 3", "UNTIL Number > 20", "OUTPUT Number"]
PY_STALL = ["cakes = int(input())", "paid = int(input())", "cost = cakes * 3", "change = paid - cost", "print(change)"]
PY_PARCEL = ["weight = int(input())", "if weight > 20:", '    print("Too heavy")', "else:", '    print("Accepted")']
PY_FROG = ["depth = int(input())", "height = 0", "jumps = 0", "while True:", "    height = height + 3", "    jumps = jumps + 1", "    if height >= depth:", "        break", "print(jumps)"]

SALE = [([2, 10], [4]), ([3, 9], [0]), ([1, 5], [2])]
TRIPS = [([120], [3, 1200]), ([50], [1, 400]), ([51], [2, 800]), ([100], [2, 800]), ([1], [1, 400])]
CAKES = (["Take the order", ["Input the cakes", "Input the money"]], ["Work out the change", ["Find the cost", "Take it from the money"]], ["Finish the sale", ["Output the change", "Save the sale"]])
STAGES = ("Analysis", "Design", "Coding", "Testing")
PARTS = ("Input", "Process", "Output", "Storage")
STALL_RUN = {"2 cakes, 10 paid": [2, 10], "3 cakes, 9 paid": [3, 9]}


def phone_start():
    """The two conditions are written in words."""
    c = laid_out("\n".join(PHONE))
    for s in c["shapes"]:
        s["text"] = {"Battery < 20?": "Battery is less than 20?", "Battery = 100?": "Battery is full?"}.get(s["text"], s["text"])
    return c


LESSONS = [
 {"id": "program-life-cycle", "title": "The Program Development Life Cycle", "summary": "Follow one program through its four stages: analysis, design, coding and testing.", "steps": [
    learn("Mia\u2019s cake stall",
          "<p>Mia sells cakes at a school fair. Each cake costs 3 dollars. She is very busy, and she often gives the wrong change.</p>"
          "<p>She asks you to make a program. What do you do first? Do not start with the code! If you guess what she needs, you may make the wrong program.</p>"
          "<p>Programmers work in four stages. Together, the stages are called the <strong>program development life cycle</strong>.</p><!--term-->",
          terms=[T21["Program development life cycle"]], image=img("life-cycle", 624), cheat=[{"code": "Life cycle", "say": "Analysis, design, coding, testing"}]),
    learn("Stage 1: analysis",
          "<p>In <strong>analysis</strong>, you ask questions. You find out what the problem is. Then you list what the program must do. This list is called the <strong>requirements</strong>.</p><!--term-->"
          + rows(("What is the problem?", "She gives the wrong change"), ("What do you know at the start?", "How many cakes, and the money paid"), ("What must the program do?", "Work out the change and show it"), ("Is there a rule?", "Each cake costs 3 dollars"), heads=("You ask", "Mia says")) +
          "<p>In analysis you also break the problem into smaller parts. You will do this in the next lesson.</p>",
          terms=[T21["Analysis"]], cheat=[{"code": "Analysis", "say": "Find out what the program must do"}, {"code": "Requirements", "say": "The list of things the program must do"}]),
    learn("Keep only what matters",
          "<p>Mia tells you a lot. One cake is pink. It is a sunny day. The first customer is called Leo. Does the program need this? No!</p>"
          "<p>Choosing what to keep and what to leave out is called <strong>abstraction</strong>. It is part of analysis. It makes the problem simpler.</p><!--term-->"
          "<p>Ask about each detail: \u201cDoes it change the answer?\u201d If not, leave it out.</p>",
          terms=[T21["Abstraction"]], image=img("abstraction"), cheat=[{"code": "Abstraction", "say": "Keep what matters. Leave out the rest"}]),
    learn("Stage 2: design",
          "<p>In <strong>design</strong>, you make a plan. You decide how the program will work, but you do not write code yet.</p><!--term-->"
          "<p>There are three ways to show a design. You will learn all of them in this section:</p>"
          "<ul><li>a <strong>structure diagram</strong> shows the smaller jobs;</li><li>a <strong>flowchart</strong> shows the steps as a picture;</li><li><strong>pseudocode</strong> shows the steps in words.</li></ul>"
          "<p>Here is a flowchart for Mia. Start at the top and follow the arrows.</p>",
          terms=[T21["Design"]], chart=chart("Mia\u2019s cake stall", *STALL), cheat=[{"code": "Design", "say": "Structure diagram, flowchart or pseudocode"}]),
    learn("Stage 3: coding",
          "<p>Now you write the program in a programming language, such as Python. This stage is called <strong>coding</strong>.</p>"
          "<p>Do not write everything at once. Write a small part and test it. Is it wrong? Fix it, then test it again. This is called <strong>iterative testing</strong>. Iterative means again and again.</p><!--term--><!--term-->",
          terms=[T21["Coding"], T21["Iterative testing"]], image=img("iterative-testing"), cheat=[{"code": "Coding", "say": "Write the program"}, {"code": "Iterative testing", "say": "Test each part while you write it"}]),
    learn("Stage 4: testing",
          "<p>The program is finished. Now you check <strong>all</strong> of it. You run it with <strong>test data</strong>: values that you choose. This stage is called <strong>testing</strong>.</p><!--term-->"
          "<p>Work out the right answer by hand <strong>before</strong> you run the program. Then compare.</p>"
          + rows(("2", "10", "10 - 6", "4"), ("3", "9", "9 - 9", "0"), ("1", "5", "5 - 3", "2"), heads=("Cakes", "Paid", "By hand", "Change must be")) +
          "<p>If one answer is wrong, go back to an earlier stage. Fix it there. Then test again.</p>",
          terms=[T21["Testing"]], cheat=[{"code": "Test data", "say": "Values that you choose to test a program"}]),
    learn("Watch it run",
          "<p>Test Mia\u2019s design. Choose some test data and press <strong>Play</strong>.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the change is the same as the change you worked out by hand. The design passes both tests.</p>",
          watch=run(chart("Mia\u2019s cake stall", *STALL), STALL_RUN, "cakestall", pick="Test")),
    quiz("You ask a shop owner what the new program must do. Which stage is this?", ["Analysis", "Design", "Coding", "Testing"], 1, "In analysis you find out what the problem is and what the program must do."),
    quiz("A bus app shows the bus stops. It does not show the houses in the street. What is this called?", ["Abstraction", "Iterative testing", "Coding", "Test data"], 3, "The app keeps the details that matter, and leaves out the rest."),
    quiz("When do you do iterative testing?", ["During coding, on each small part", "Before analysis", "Only after the program is finished", "While you ask the customer questions"], 0, "Iterative testing happens while you write the code. The testing stage checks the finished program."),
    sort("Which stage is each job in? Choose one stage for each job.", STAGES,
         [("Draw a flowchart", "Design"), ("Find out what the customer needs", "Analysis"), ("Write the program in Python", "Coding"), ("Run the finished program with test data", "Testing"), ("List the requirements", "Analysis")],
         "Analysis asks what is needed. Design plans it. Coding writes it. Testing checks it.", title="Which stage?"),
    fill("Tap the words to finish each sentence.", ["Leaving out details is called [[abstraction]].", "You plan the program in the [[design]] stage.", "A list of what the program must do is the [[requirements]].", "Values that check a program are called test [[data]]."], ["coding", "code"],
         "These words are often in exam questions about the life cycle."),
    program("Your turn: test it and fix it",
            "<p>Glitch the gremlin changed one box in Mia\u2019s program. Now the change is wrong. Do the work of a tester.</p>"
            "<ol><li>Work it out by hand: 2 cakes, 10 dollars paid. What is the change?</li><li>Tap <strong>Run</strong>. Type 2, then 10. Is the answer the same?</li><li>Find the wrong box. Tap it, then tap the right words.</li><li>Test it again.</li></ol>",
            STALL, "The change is what is left of the money, after you take away the cost.", SALE, asks=False, start="\n".join(STALL_BUG), symbols=("process",), extra=["Change ← Cost - Paid", "Cost ← Cakes + 3"], scene="cakestall", done="You found the mistake, fixed it and tested it again."),
    remember(1, "You now know the four stages of the life cycle.")]},

 {"id": "decomposition", "title": "Decomposition: Break It Down", "summary": "Split a problem into inputs, processes, outputs and storage, and turn a story into a flowchart.", "steps": [
    learn("A system inside a system",
          "<p>Think of an app that sells shoes. It looks like one thing, but it has many parts. One part finds the shoes. One part keeps your basket. One part takes the payment.</p>"
          "<p>Each part is a <strong>sub-system</strong>. A sub-system can have smaller sub-systems inside it. Every computer system is made like this.</p><!--term-->",
          terms=[T21["Sub-system"]], image=img("sub-systems"), cheat=[{"code": "Sub-system", "say": "A smaller system inside a bigger one"}]),
    learn("Why break it down?",
          "<p>A big problem is hard. A small problem is easy. So break the big problem into small ones. This is called <strong>decomposition</strong>.</p><!--term-->"
          "<p>It helps in three ways:</p><ul><li>you can solve one small part at a time;</li><li>different people can work on different parts;</li><li>you can test each part alone.</li></ul>"
          "<p>When do you stop? Stop when each part does <strong>one small job</strong>.</p>",
          terms=[T21["Decomposition"]], cheat=[{"code": "Decomposition", "say": "Break a big problem into smaller parts"}]),
    learn("Input, process, output",
          "<p>How do you find the parts? Look for these three first. Almost every problem has them.</p><!--term--><!--term--><!--term-->",
          terms=[T21["Input"], T21["Process"], T21["Output"]], cheat=[{"code": "Input", "say": "Data that goes in"}, {"code": "Process", "say": "Work done on the data"}, {"code": "Output", "say": "Information that comes out"}]),
    learn("The fourth part: storage",
          "<p>Mia wants to know how much she sold today. But when a program stops, its variables are gone.</p>"
          "<p>So the program saves each sale in a file. Tomorrow, the data is still there. This is <strong>storage</strong>.</p><!--term-->"
          "<p>Not every program needs storage. Ask: \u201cDo we need this data again later?\u201d</p>",
          terms=[T21["Storage"]], image=img("four-parts"), cheat=[{"code": "Storage", "say": "Data that is kept to use later"}]),
    learn("Find the parts in a story",
          "<p>Read the story slowly. Some words help you to find each part.</p>"
          + rows(("Input", "types, enters, scans", "The customer types the number of cakes"), ("Process", "works out, adds, checks", "The program works out the cost"), ("Output", "shows, prints, plays", "The screen shows the change"), ("Storage", "saves, keeps, records", "The program saves the sale in a file"), heads=("Part", "Look for", "Example")) +
          "<p>Be careful: the <strong>change</strong> is worked out by the program. Nobody types it. So it is not an input.</p>"),
    learn("Worked example: from the parts to a flowchart",
          "<p>You have the parts of the cake stall. Now draw them in order: inputs first, then processes, then the output.</p><p>Press <strong>Next symbol</strong>.</p>",
          grow=grow(chart("Mia\u2019s cake stall", *STALL), "Every flowchart begins with START.", "The first input: how many cakes?", "The second input: how much money did the customer pay?", "The first process. Each cake costs 3, so multiply by 3.",
                    "The second process. Take the cost away from the money.", "The output: show the change.", "The job is finished.")),
    learn("Watch it run",
          "<p>Say \u201cinput\u201d, \u201cprocess\u201d or \u201coutput\u201d at each symbol.</p><!--flow-->"
          "<p><strong>What to notice:</strong> inputs and outputs are blue parallelograms. Processes are yellow rectangles.</p>",
          watch=run(chart("Mia\u2019s cake stall", *STALL), STALL_RUN, "cakestall", pick="Try")),
    quiz("What is decomposition?", ["Breaking a problem into smaller parts", "Leaving out details that do not matter", "Writing the code again", "Saving data in a file"], 2, "Decomposition breaks a problem down. Leaving out details is abstraction."),
    quiz("A quiz app keeps the best score, so you can see it next week. Which part is this?", ["Storage", "Input", "Process", "Output"], 0, "The data is used again later, so it must be stored."),
    quiz("A program asks for your height. Then it works out your shoe size. What is the shoe size at this moment?", ["The result of a process", "An input", "Storage", "Test data"], 3, "Nobody types the shoe size. The program works it out."),
    sort("Sam makes an app for his dog walking job. Put each part in its group.", PARTS,
         [("Sam types how many minutes he walked", "Input"), ("The app works out the price of the walk", "Process"), ("The screen shows the price", "Output"), ("The app saves the walk in a file", "Storage"), ("Sam chooses the name of the dog", "Input"), ("The app adds up the walks of this week", "Process")],
         "Sam gives the inputs. The app does the processes. The screen shows the output. The file is the storage.", title="A dog walking app"),
    fill("Tap the words to finish each sentence.", ["A system is made of [[sub-systems]].", "Stop when each part does one small [[job]].", "Data that a user types is an [[input]].", "A file that you use again later is [[storage]]."], ["process", "output"],
         "Inputs, processes, outputs and storage are the four parts to look for."),
    program("Your turn: swimming lengths",
            "<p><strong>Story:</strong> One length of the pool is 25 metres. You type how many lengths you swim. The program works out the distance and shows it.</p>"
            "<ol><li>Find the input, the process and the output.</li><li>Add START. Then add your three parts in order. Then add STOP.</li><li>Tap each symbol and choose its words.</li></ol>"
            "<p>Test it with 4 lengths. The answer must be 100.</p>",
            SWIM, "One input, one process, one output.", [([4], [100]), ([10], [250]), ([1], [25])], asks=False, symbols=IO, extra=["Distance ← Lengths + 25", "OUTPUT Lengths"], done="You found the parts, and then you drew them in order."),
    remember(2, "You can now break a problem into its parts.")]},

 {"id": "structure-diagrams", "title": "Structure Diagrams", "summary": "Draw the parts of a problem as a diagram, level by level, and see how it is different from a flowchart.", "steps": [
    learn("A picture of the jobs",
          "<p>You can write the parts of a problem in a list. But a list does not show which small job belongs to which big job.</p>"
          "<p>A <strong>structure diagram</strong> shows this. It looks like a family tree.</p><!--term-->",
          terms=[T21["Structure diagram"]], image=img("tree-parts", 552), cheat=[{"code": "Structure diagram", "say": "Shows the jobs, level by level"}]),
    learn("How to read it",
          "<ol><li>Start at the <strong>top</strong> box. It is the whole job.</li><li>Go down one level. These boxes are the smaller jobs.</li><li>Go down again. These jobs are smaller still.</li></ol>"
          "<p>A line means \u201cis part of\u201d. So \u201cInput the cakes\u201d is part of \u201cTake the order\u201d.</p>"
          "<p>There are no arrows, because the diagram does not show when each job happens.</p>",
          tree=diagram("Cake stall", *CAKES), cheat=[{"code": "A line", "say": "Is part of the box above"}]),
    learn("Worked example: one level at a time",
          "<p>Here is how to draw it. Do not try to do everything at once. Finish one level, then begin the next.</p><p>Press <strong>Next level</strong>.</p>",
          tree=diagram("Cake stall", *CAKES, why=["Write the name of the whole job at the top.", "Ask: what are the big jobs? Mia takes the order, works out the change, and finishes the sale. Draw one box for each.",
                                                   "Ask the same question about each box. \u201cTake the order\u201d needs two inputs. Stop here, because each box now does one small job."])),
    learn("Structure diagram or flowchart?",
          "<p>Both are designs, but they answer different questions.</p>"
          + rows(("It shows", "Which jobs there are", "The order of the steps"), ("Joined by", "Lines", "Arrows"), ("Decisions and loops", "No", "Yes"), ("Draw it", "First", "Next, for each small job"), heads=("", "Structure diagram", "Flowchart")) +
          "<p>In exams, a structure diagram has plain boxes. Do not use diamonds or arrows in it.</p>",
          cheat=[{"code": "Structure diagram", "say": "Which jobs"}, {"code": "Flowchart", "say": "In which order"}]),
    learn("From one box to a flowchart",
          "<p>Take the box \u201cWork out the change\u201d. What if the customer does not pay enough? The structure diagram cannot show that. The flowchart can.</p><!--flow-->"
          "<p><strong>What to notice:</strong> 6 dollars is enough for 2 cakes. So the condition is <strong>Paid >= Cost</strong>. The sign >= means more than or equal to.</p>",
          watch=run(chart("Did they pay enough?", *ENOUGH), {"2, 10": [2, 10], "2, 6": [2, 6], "2, 5": [2, 5]}, "cakestall", pick="Cakes, paid")),
    quiz("What does a line in a structure diagram mean?", ["The lower box is part of the box above", "Do the upper box again", "Do this step next", "The two boxes are the same"], 3, "The lower box is a smaller job. It belongs to the box above it."),
    true_false("A structure diagram shows the order of the steps.", False, "It shows which jobs there are. A flowchart shows the order."),
    quiz("Look at this structure diagram. One small job is in the wrong place. Which one?", ["Brush the dog", "Fill the bowl", "Open the food", "Fill the bath"], 1, "Brushing is not part of feeding the dog. It belongs under \u201cWash the dog\u201d.", title="Find the mistake",
         tree=diagram("Look after a dog", ["Feed the dog", ["Fill the bowl", "Open the food", "Brush the dog"]], ["Wash the dog", ["Fill the bath", "Use the shampoo"]])),
    tree("Two boxes of the cake stall are empty. Which job goes in each box?",
         diagram("Cake stall", ["Take the order", ["Input the cakes", "Input the money"]], ["*Work out the change", ["Find the cost", "Take it from the money"]], ["Finish the sale", ["Output the change", "*Save the sale"]], extra=["Input the change"]),
         "The box in the middle is a big job. It has two small jobs under it."),
    tree("Now finish the structure diagram of a music app.",
         diagram("Music app", ["Choose a song", ["Search by name", "*Pick from a list"]], ["*Play the song", ["*Load the song", "Turn it up or down"]], ["Make a playlist", ["*Add a song", "*Save the playlist"]], extra=["Buy a phone"]),
         "Each small job is part of the box above it. \u201cBuy a phone\u201d is not a job for the app.", title="Your turn: a music app"),
    fill("Tap the words to finish each sentence.", ["The whole job goes at the [[top]].", "The boxes are joined by [[lines]].", "The order of the steps is in the [[flowchart]].", "Stop when each box does [[one]] small job."], ["arrows", "bottom"],
         "Structure diagram: which jobs. Flowchart: in which order."),
    program("Your turn: draw one box",
            "<p>Now draw the flowchart for \u201cWork out the change\u201d. The cost is already there. Finish it.</p>"
            "<ol><li>Tap <strong>Cost ← Cakes * 3</strong>. Add a decision: did the customer pay enough?</li><li>For Yes, show the change. For No, show: Not enough.</li><li>Join both outputs to STOP.</li></ol>"
            "<p>Test it with 2, 10. Then test it with 2, 6 and with 2, 5.</p>",
            ENOUGH, "6 dollars is enough for 2 cakes, so the sign needs the equal part.", [([2, 10], [4]), ([2, 6], [0]), ([2, 5], ["Not enough"])], symbols=ASK, extra=["Paid > Cost?", "OUTPUT Cost - Paid"],
            start=laid_out("\n".join(ENOUGH[:3]), drop=("Cost ← Cakes * 3", "STOP")), scene="cakestall", done="One box of the structure diagram is now a flowchart. That is how a design grows."),
    remember(3, "You can now read and finish a structure diagram.")]},

 {"id": "symbols-and-subroutines", "title": "All the Symbols, and Subroutines", "summary": "Use the six exam symbols, write exact conditions, and give a job its own flowchart.", "steps": [
    learn("Six symbols for the exam",
          "<p>In the exam, you must use the right symbol for each step. There are only six.</p>"
          + rows(("Terminator", "START or STOP"), ("Input / output", "Data goes in or comes out"), ("Process", "Something is done"), ("Decision", "A question with two answers"), ("Subroutine", "A job with its own flowchart"), ("Flow line", "Shows which step is next"), heads=("Name", "Use it for")) +
          "<p>Five of them you have already used in this course. The new one is the subroutine.</p>",
          image=img("six-symbols", 700), cheat=[{"code": "Diamond", "say": "Decision"}, {"code": "Parallelogram", "say": "Input / output"}, {"code": "Rectangle", "say": "Process"}, {"code": "Double sides", "say": "Subroutine"}]),
    learn("Draw it so that it is correct",
          "<p>Check these five things in every flowchart:</p>"
          "<ul><li>It has START and STOP.</li><li>Every line has an arrow.</li><li>A decision has two lines out.</li><li>Both lines have a label: Yes and No, or True and False.</li><li>Every path gets to STOP.</li></ul>",
          cheat=[{"code": "Decision", "say": "Two lines out, both with a label"}]),
    learn("Write exact conditions",
          "<p>The question in a decision is a <strong>condition</strong>. It is true or false.</p><!--term-->"
          "<p>A computer cannot guess what you mean. So write the condition with a sign, not with words. In the exam, <strong>x > y</strong> is right, and \u201cx is greater than y\u201d is not.</p>"
          + rows(("The battery is under 20", "Battery < 20"), ("The customer paid enough", "Paid >= Cost"), ("You have no lives left", "Lives = 0"), ("The answer is wrong", "Answer <> 12"), heads=("In words", "Exact condition")) +
          "<p>The signs are: = equal to, <> not equal to, < less than, > more than, <= less than or equal to, >= more than or equal to.</p>",
          terms=[T21["Condition"]], cheat=[{"code": "x > y", "say": "Exact: use a sign, not words"}, {"code": "<>", "say": "Not equal to"}]),
    learn("One job, its own flowchart",
          "<p>You want to bake bread. The oven must be at 200 degrees. \u201cHeat the oven\u201d is a job with many small steps: make it 10 degrees hotter, look at the temperature, do it again.</p>"
          "<p>These steps would fill your flowchart. So give the job a name and its own flowchart. This is a <strong>subroutine</strong>.</p><!--term-->"
          "<p>In the main flowchart you draw only one symbol, with the name inside.</p>",
          terms=[T21["Subroutine"]], image=img("subroutine-symbol", 580), cheat=[{"code": "Subroutine", "say": "Double sides, and the name of the job"}]),
    learn("How a subroutine runs",
          "<ol><li>The program gets to the subroutine symbol.</li><li>It jumps to the flowchart with the same name.</li><li>It does all the steps there.</li><li>At STOP, it goes <strong>back</strong> to the subroutine symbol.</li><li>It follows the arrow to the next step.</li></ol>"
          "<p>So STOP in a subroutine does not end the whole program. It ends only that job.</p>",
          cheat=[{"code": "STOP in a subroutine", "say": "Go back to the main flowchart"}]),
    learn("Watch it run",
          "<p>Watch the jump to the second flowchart, and the way back. Try all three temperatures.</p><!--flow-->"
          "<p><strong>What to notice:</strong> with 180, the subroutine runs. With 200 and 210, the oven is hot enough, so the program does not need it.</p>",
          watch=sub(run(chart("Is the oven hot?", *OVEN), {"180": [180], "200": [200], "210": [210]}, "oven", pick="Temp"), "Heat oven", *HEAT)),
    learn("Worked example: draw the main flowchart",
          "<p><strong>Story:</strong> You type the temperature of the oven. If it is under 200, the program heats the oven. Then it shows the temperature.</p><p>Press <strong>Next symbol</strong>.</p>",
          grow=grow(chart("Is the oven hot?", *OVEN), "Every flowchart begins with START.", "You type the temperature, so this is an input.", "\u201cUnder 200\u201d is an exact condition: Temp < 200. It goes in a diamond.",
                    "For Yes, the oven needs heat. That is a big job, so use a subroutine. Write only its name.", "Show the temperature. Both paths come here.", "The job is finished.")),
    learn("Why use subroutines?",
          "<ul><li>The main flowchart is short and easy to read.</li><li>You write the steps once, and use them many times.</li><li>You can test the job alone.</li><li>If the job has a mistake, you fix it in one place.</li></ul>"
          "<p>Do you remember the structure diagram? Each box can become a subroutine.</p>"),
    quiz("Which symbol shows a job that has its own flowchart?", ["A rectangle with double sides", "A diamond", "A parallelogram", "A shape with round ends"], 2, "The double line on each side means: this is a subroutine. Look for its own flowchart."),
    quiz("Which condition is exact?", ["Age >= 18", "Age is 18 or more", "Old enough", "18 years"], 0, "It has a variable, a sign and a value. The computer can work it out."),
    quiz("A subroutine gets to its STOP. What happens next?", ["The program goes back to the main flowchart", "The whole program ends", "The subroutine starts again", "The program asks for a new input"], 3, "STOP ends only the subroutine. The main flowchart goes on with its next step."),
    fill("Tap the missing signs. Make each condition exact.", ["The score is 50 or more: Score [[>=]] 50", "The speed is over 30: Speed [[>]] 30", "The code is not 7: Code [[<>]] 7", "There are no tickets left: Tickets [[=]] 0"], ["<", "<="],
         "\u201c50 or more\u201d includes 50, so it needs the equal part. \u201cOver 30\u201d does not include 30."),
    program("Your turn: use a job twice",
            "<p>You make a poster for a talent show. First there is a row of stars. Then come the words \u201cShow tonight\u201d. Then the same stars again.</p>"
            "<p>The subroutine <strong>Stars</strong> is already drawn on the right. Use it two times.</p>"
            "<ol><li>Tap START. Add a subroutine symbol, and tap the word Stars.</li><li>Tap the output. Add a second subroutine symbol, and tap Stars again.</li><li>Tap <strong>Run</strong>, and watch the program jump there and back.</li></ol>",
            POSTER, "The subroutine symbol has double sides. You need one above the output and one below it.", [([], ["* * * * *", "Show tonight", "* * * * *"])], asks=False, symbols=("subroutine",), start="\n".join(out("Show tonight")), done="You drew the stars once and used them twice. That is why programmers like subroutines."),
    program("Your turn: make it exact",
            "<p>This phone program has two conditions in words. The computer cannot work them out, so it asks <strong>you</strong> for the answer. In the exam, they lose marks.</p>"
            "<ol><li>Tap each diamond.</li><li>Tap the exact condition for it.</li><li>Test it with 10, with 20 and with 100.</li></ol>",
            PHONE, "Under 20 does not include 20. A full battery is 100.", [([10], ["Charge me"]), ([19], ["Charge me"]), ([20], []), ([100], ["Full"])], symbols=("decision",), start=phone_start(), extra=["Battery is less than 20?", "Battery <= 20?", "Battery is full?"], done="Now the computer can work out both conditions."),
    remember(4, "You now know all six symbols.")]},

 {"id": "flowchart-and-pseudocode", "title": "Flowchart and Pseudocode", "summary": "Write a flowchart as pseudocode, and turn pseudocode back into a flowchart, line by line.", "steps": [
    learn("The same steps, in words",
          "<p>A flowchart is easy to read, but it needs a lot of space. You can write the same steps in lines of text. This is called <strong>pseudocode</strong>.</p><!--term-->"
          "<p>\u201cPseudo\u201d means \u201cnot real\u201d. Pseudocode looks like code, but no computer runs it. It is a plan for people.</p>" + EXAM,
          terms=[T21["Pseudocode"]], cheat=[{"code": "Pseudocode", "say": "The steps in words that look like code"}]),
    learn("One line for each symbol",
          beside(P_STALL, PY_STALL) +
          "<p>Read them together. Each symbol is one line. START and STOP have no line.</p>"
          "<ul><li>INPUT and OUTPUT are the same in both. Write them in capital letters.</li><li>The arrow ← stores a value in a variable. This is an <strong>assignment</strong>.</li><li>Begin each variable name with a capital letter: Cost, Change.</li></ul><!--term-->",
          terms=[T21["Assignment"]], chart=chart("Mia\u2019s cake stall", *STALL), cheat=[{"code": "Cost ← 6", "say": "Assignment: store 6 in Cost"}, {"code": "INPUT Paid", "say": "Capital letters for INPUT and OUTPUT"}]),
    learn("A decision becomes IF",
          "<p>A decision has two paths. In pseudocode, this is called <strong>selection</strong>.</p><!--term-->"
          "<ul><li>The condition goes after <strong>IF</strong>. Leave out the question mark.</li><li>The Yes path goes under <strong>THEN</strong>.</li><li>The No path goes under <strong>ELSE</strong>.</li><li><strong>ENDIF</strong> is the place where the paths join again.</li></ul>"
          "<p>Is there nothing on the No path? Then leave out ELSE.</p>",
          terms=[T21["Selection"]], image=img("if-in-pseudocode", 610), cheat=[{"code": "IF ... THEN", "say": "The Yes path"}, {"code": "ELSE", "say": "The No path"}, {"code": "ENDIF", "say": "The paths join again"}]),
    learn("Worked example: flowchart to pseudocode",
          "<p><strong>Story:</strong> A post office checks a parcel. Over 20 kg is too heavy.</p>" + beside(P_PARCEL, PY_PARCEL) +
          "<ol><li>The input is the first line.</li><li>The diamond becomes <strong>IF Weight > 20</strong>.</li><li>Follow Yes. Write its step under THEN.</li><li>Go back to the diamond. Follow No. Write its step under ELSE.</li><li>The paths join, so write ENDIF.</li></ol>"
          "<p>The spaces at the start of a line show what belongs together. THEN and ELSE have 2 spaces. Their steps have 4.</p>",
          chart=chart("Check a parcel", *PARCEL)),
    learn("A loop becomes REPEAT",
          "<p>An arrow that goes back makes a loop. In pseudocode, doing steps again is called <strong>iteration</strong>.</p><!--term-->"
          "<p>When the question is at the <strong>end</strong> of the loop, use REPEAT and UNTIL:</p>"
          "<ul><li><strong>REPEAT</strong> goes where the arrow comes back in.</li><li>The steps of the loop go under it, with 4 spaces.</li><li><strong>UNTIL</strong> and the condition go at the end.</li></ul>"
          "<p>Yes is the way out. So the loop stops when the UNTIL condition is <strong>true</strong>.</p>",
          terms=[T21["Iteration"]], image=img("repeat-in-pseudocode", 570), cheat=[{"code": "REPEAT", "say": "The top of the loop"}, {"code": "UNTIL Height >= 10", "say": "Stop when this is true"}]),
    learn("Worked example: pseudocode to flowchart",
          "<p><strong>Story:</strong> A frog sits in a well. Each jump takes it up 3. How many jumps does it need?</p>" + pc_pseudo(P_FROG, "Pseudocode") +
          "<p>Go down the lines. Press <strong>Next symbol</strong> for each one.</p><!--flow-->" + python(PY_FROG),
          grow=grow(chart("A frog in a well", *FROG), "START has no line in the pseudocode, but the flowchart needs it.", "INPUT Depth. Data goes in, so use a parallelogram.", "Height ← 0. An assignment is a process.", "Jumps ← 0. Another process.",
                    "REPEAT has no symbol. It only marks the top of the loop. This is the first step in the loop.", "The second step in the loop.", "UNTIL becomes a diamond. For No, the arrow goes back to the first step of the loop.", "Yes is the way out. Now show the answer.", "STOP has no line either.")),
    learn("Watch it run",
          "<p>Try two wells: one is 10 deep, and one is 9 deep.</p><!--flow-->"
          "<p><strong>What to notice:</strong> 9 needs exactly 3 jumps, because 9 >= 9 is true. For 10, the frog must jump one more time.</p>",
          watch=run(chart("A frog in a well", *FROG), {"9": [9], "10": [10]}, "frog", pick="Depth")),
    quiz("Which line of pseudocode is the No path of a decision?", ["The lines under ELSE", "The lines under THEN", "The line with ENDIF", "The line with UNTIL"], 2, "THEN is the Yes path. ELSE is the No path."),
    quiz("What does this pseudocode show when Bill is 50?", ["45", "50", "5", "55"], 0, "50 >= 50 is true, so the program takes 5 away.", pseudo=P_TIP, title="Read the pseudocode"),
    quiz("A loop ends with UNTIL Lives = 0. When does the loop stop?", ["When Lives is 0", "When Lives is not 0", "After one time round", "When Lives is 1"], 3, "The loop stops when the UNTIL condition is true."),
    fill("Look at the flowchart. Tap the missing words in its pseudocode.", ["INPUT Bill", "[[IF]] Bill >= 50", "  [[THEN]]", "    Bill [[←]] Bill - 5", "[[ENDIF]]", "[[OUTPUT]] Bill"], ["ELSE", "UNTIL"],
         "There is nothing on the No path, so there is no ELSE.", chart=chart("Money off the bill", *TIP), title="Complete the pseudocode"),
    loop("Your turn: the magic beanstalk",
         "<p>Read the pseudocode. Then draw its flowchart.</p>" + pc_pseudo(P_BEAN, "Pseudocode") +
         "<p>The beanstalk is 5 high. Each day it grows to twice its height. How many days until it gets to the cloud?</p>"
         "<ol><li>Draw one symbol for each line. Remember START and STOP.</li><li>REPEAT has no symbol. UNTIL is a diamond.</li><li>Tap the diamond. Join its No arrow to the first step of the loop.</li></ol>"
         "<p>Test it with 40 and with 41.</p>",
         BEAN, "The two lines under REPEAT are in the loop. The three lines above it are not.", [([40], [3]), ([41], [4]), ([10], [1])], extra=["Height ← Height + 2", "Height > Target?"], scene="beanstalk", done="You can turn pseudocode into a flowchart."),
    remember(5, "You can now go from a flowchart to pseudocode and back.")]},

 {"id": "school-trip", "title": "Quiz and Project: School Trip", "summary": "Answer 8 questions, then plan a school trip from the first idea to a tested design.", "steps": [
    learn("Section 1 review",
          "<p>You can now plan a program from the start. Time to show it!</p>"
          "<ul><li>First, answer 8 questions.</li><li>Then do the project: sort the parts, finish the structure diagram, draw the flowchart and write the pseudocode.</li></ul>"
          "<p>If you get stuck, go back to the lesson and come again.</p>"),
    quiz("Which stage comes straight after analysis?", ["Design", "Coding", "Testing", "Abstraction"], 2, "The order is analysis, design, coding, testing. Abstraction is not a stage. It is part of analysis.", title="Question 1 of 8"),
    quiz("A map app shows roads but not trees. What is this?", ["Abstraction", "Iterative testing", "Storage", "Iteration"], 0, "The map keeps what you need to find your way, and leaves out the rest.", title="Question 2 of 8"),
    quiz("A shop app keeps a list of old orders. Which part is this?", ["Storage", "Input", "Process", "Output"], 3, "The list is kept to use later.", title="Question 3 of 8"),
    quiz("What does a structure diagram show?", ["The smaller jobs inside a big job", "The order of the steps", "The value of each variable", "The test data"], 1, "The order of the steps is in the flowchart.", title="Question 4 of 8"),
    quiz("Which symbol has a double line on its left and right sides?", ["Subroutine", "Process", "Decision", "Input or output"], 2, "A process has single lines. The double lines mean that the job has its own flowchart.", title="Question 5 of 8"),
    quiz("What does this pseudocode show?", ["54", "18", "21", "6"], 0, "Number is 2, 6, 18, 54. 18 > 20 is false, so the loop goes round once more. 54 > 20 is true.", title="Question 6 of 8", pseudo=P_TRIPLE),
    fill("Tap the two missing stages of the life cycle.", ["1. Analysis", "2. [[Design]]", "3. Coding", "4. [[Testing]]"], ["Storage", "Pseudocode"], "Analysis, design, coding, testing.", title="Question 7 of 8: fill in the blanks"),
    fill("Tap the missing words.", ["IF Weight > 20", "  [[THEN]]", '    OUTPUT "Too heavy"', "  [[ELSE]]", '    OUTPUT "Accepted"', "[[ENDIF]]"], ["UNTIL", "REPEAT"], "THEN is the Yes path, ELSE is the No path, and ENDIF ends the decision.", title="Question 8 of 8: fill in the blanks"),
    learn("Project: plan the school trip",
          "<p>A school goes on a trip by coach. A coach has <strong>50 seats</strong> and costs <strong>400 dollars</strong>. The program must work out how many coaches the school needs, and the cost.</p>"
          "<p>Work out some answers by hand first. This is your test data:</p>"
          + rows(("50", "1", "400"), ("51", "2", "800"), ("120", "3", "1200"), heads=("Students", "Coaches", "Cost")) +
          "<p>Look at 51. One student has no seat in the first coach, so the school needs a second one.</p>", project=True),
    sort("Project 1 of 4: analysis. Put each part of the problem in its group.", ("Input", "Process", "Output"),
         [("The number of students", "Input"), ("Find out how many coaches are enough", "Process"), ("Multiply the coaches by 400", "Process"), ("Show the number of coaches", "Output"), ("Show the cost", "Output")],
         "Only the number of students goes in. The program works out everything else.", title="Project 1 of 4: find the parts", project=True),
    tree("Project 2 of 4: design. Finish the structure diagram.",
         diagram("School trip", ["Get the data", ["*Input the students"]], ["*Do the sums", ["Count the coaches", "*Work out the cost"]], ["Show the results", ["Output the coaches", "*Output the cost"]], extra=["Input the cost"]),
         "The user does not know the cost, so nobody can input it.", title="Project 2 of 4: the structure diagram", project=True),
    loop("Project 3 of 4: draw the flowchart",
         "<p>Now draw the program. Here is a good plan:</p>"
         "<ol><li>Input the number of students.</li><li>Begin with 0 coaches.</li><li>Add 1 coach.</li><li>Are there enough seats? Each coach has 50. No: go back and add one more.</li><li>Yes: work out the cost.</li><li>Show the coaches first. Then show the cost. Show <strong>only the numbers</strong>.</li></ol>"
         "<p>There is always at least 1 student. Test it with 50, with 51 and with 120.</p>",
         TRIP, "The seats are Coaches * 50. The No arrow goes back to the box that adds 1.", TRIPS, extra=["Coaches * 50 > Students?", "Cost ← Students * 400"], scene="coaches", done="Everyone has a seat, and the school knows the cost.", project=True),
    fill("Project 4 of 4: write it as pseudocode. Tap the missing parts.", ["INPUT Students", "Coaches ← [[0]]", "[[REPEAT]]", "    Coaches ← Coaches [[+]] 1", "[[UNTIL]] Coaches * 50 >= Students", "Cost ← Coaches [[*]] 400", "OUTPUT Coaches", "OUTPUT [[Cost]]"], ["1", "ENDIF", "Students"],
         "Now you have the same design three times: a structure diagram, a flowchart and pseudocode.", title="Project 4 of 4: the pseudocode", project=True),
    learn("Bonus: DIV and MOD",
          "<p>This part is extra. You can do the trip <strong>without a loop</strong>.</p>"
          + rows(("DIV(120, 50)", "2", "How many full coaches?"), ("MOD(120, 50)", "20", "How many students are left over?"), ("DIV(100, 50)", "2", "Two full coaches"), ("MOD(100, 50)", "0", "Nobody is left over"), heads=("Pseudocode", "Gives", "It answers")) +
          "<p><strong>DIV</strong> divides and throws away the part after the point. <strong>MOD</strong> gives what is left over.</p>"
          "<p>So: use DIV to find the full coaches. If MOD gives more than 0, add one more coach.</p>",
          cheat=[{"code": "DIV(120, 50)", "say": "2: how many times 50 fits"}, {"code": "MOD(120, 50)", "say": "20: what is left over"}]),
    program("Bonus, if you like: no loop",
            "<p>Draw the school trip again, but with DIV and MOD and <strong>no loop</strong>. You can skip this task.</p>"
            "<ol><li>Input the students. Use DIV to find the full coaches.</li><li>Is anybody left over? If Yes, add 1 coach. If No, go straight to the cost.</li><li>Work out the cost. Show the coaches, then the cost.</li></ol>",
            TRIP_DIV, "The question is about MOD: is it more than 0?", TRIPS, symbols=ASK, extra=["Coaches ← MOD(Students, 50)", "DIV(Students, 50) > 0?"], scene="coaches", done="Two designs, and the same right answers. Which one do you like better?", project=True, optional=True),
    remember(6, "You planned a whole program, from the first idea to a tested design.")]},
]
_bonus = LESSONS[-1]["steps"][-2]
_bonus["checks"].insert(-1, {"type": "no_loop", "label": "Has no loop", "fail": "Look at this part again."})
_poster = next(s for s in LESSONS[3]["steps"] if s.get("flow", {}).get("symbols") == ["subroutine"])
_poster["flow"]["sub"] = {"name": "Stars", "code": "\n".join(STARS)}

if __name__ == "__main__":
    import re
    same(PY_STALL, STALL, [2, 10], [3, 9])
    same(PY_PARCEL, PARCEL, [20], [21])
    same(PY_FROG, FROG, [1], [9], [10])
    for a, b in ((P_PARCEL, PARCEL), (P_FROG, FROG), (P_BEAN, BEAN), (P_TIP, TIP), (P_TRIP, TRIP)):      # the pseudocode and the flowchart are the same program
        x, y = (laid_out("\n".join(c)) for c in (a, b))
        assert [s["text"] for s in x["shapes"]] == [s["text"] for s in y["shapes"]] and len(x["lines"]) == len(y["lines"]), a
    for les in LESSONS:      # the text of a lesson and of a draw task is HTML: no bare sign may be left
        for st in les["steps"]:
            text = re.sub(r"<!--.*?-->", "", st.get("html", ""))
            assert not re.search(r"[ \u00a0][<>]=?[ \u00a0]|<>|<=|(?<![a-z-])>=", text), text
    FC2.mkdir(parents=True, exist_ok=True)
    save(1, LESSONS, FC2)
