"""Builds content/logic-course/section-1.json (Logic Gates Basic, Section 1 One Gate at a Time). Run: python3 scripts/make_logic_section1.py
Diagrams: scripts/make_logic_diagrams.py (section_1). Notes: scripts/make_logic_notes1.py. Worksheet: scripts/make_logic_worksheets.py.
Tests: node scripts/test_logic_engine.js (every starter fails, every solution passes) and python3 scripts/test_logic_browser.py.

Later sections: from make_logic_section1 import T, img, live, predict, plain, only_table, quiz, true_false, fill, table, build, learn, tt, save.
Key words, Remember boxes and the project were approved by Mark (claude/logic-gates-course-plan.md, section 8). Quiz options list the right
answer first; "pos" (0 = A) sets the letter it is shown at. ask, options, explain, hint and label are plain text; html may hold tags.
Wording rule: one idea in each sentence, about 15 words at most, and always the same words: input, output, gate, circuit, truth table."""
import json
import re
from pathlib import Path

LC = Path(__file__).resolve().parent.parent / "content" / "logic-course"

T = {
    "Input": {"word": "Input", "say": "A signal that goes into a circuit. 1 means on. 0 means off.", "eg": "A switch"},
    "Output": {"word": "Output", "say": "The signal that comes out of a circuit. 1 means on. 0 means off.", "eg": "A lamp"},
    "Logic gate": {"word": "Logic gate", "say": "A part that checks its inputs, follows one rule and gives an output of 1 or 0.", "eg": "AND, OR, NOT"},
    "NOT gate": {"word": "NOT gate", "say": "Gives the opposite of its input.", "eg": "1 becomes 0"},
    "Logic expression": {"word": "Logic expression", "say": "A short way to write what a circuit does. X is the output.", "eg": "X = NOT A"},
    "Truth table": {"word": "Truth table", "say": "A table that lists every possible input and the output for each one.", "eg": "A = 0, X = 1"},
    "AND gate": {"word": "AND gate", "say": "Gives 1 only when both inputs are 1.", "eg": "1 AND 1 = 1", "mark": "AND"},
    "OR gate": {"word": "OR gate", "say": "Gives 1 when one input is 1, or both are.", "eg": "1 OR 0 = 1", "mark": "OR"},
    "Symbol": {"word": "Symbol", "say": "The shape we draw for a gate. Each gate has its own shape.", "eg": "The NOT triangle and circle"},
}
REM = {
    1: ["1 means on and 0 means off.", "A gate takes inputs and gives one output."],
    2: ["NOT gives the opposite.", "NOT has only one input.", "A truth table lists every possible input."],
    3: ["AND needs both inputs to be 1.", "Two inputs make 4 rows: 00, 01, 10, 11."],
    4: ["OR needs only one input to be 1.", "OR also gives 1 when both inputs are 1."],
    5: ["AND has a flat back and a round front.", "OR has a curved back and a pointed front.", "NOT is a triangle with a small circle."],
    6: ["Look for the words \u201cand\u201d, \u201cor\u201d and \u201cnot\u201d in the story.", "Test every row before you submit."],
}
ALT = {
    "on-off": "Two light switches. The switch on the left is off, its lamp is dark, and it is written as 0. The switch on the right is on, its lamp is yellow, and it is written as 1.",
    "in-out": "A signal moves from left to right. A switch on the left is the input. An arrow goes to a box called circuit. Another arrow goes to a lamp on the right, which is the output.",
    "gate-box": "A logic gate drawn as a box with three steps inside: check the inputs, follow the rule, give the output. Inputs A and B go in on the left. Output X, which is 1 or 0, comes out on the right.",
    "not-story": "Two fridges. The first has its door closed, so the door is 1 and the light is 0. The second has its door open, so the door is 0 and the light is 1. The light is always the opposite of the door.",
    "not-symbol": "The NOT gate symbol with labels. Input A comes in on the left. The gate is a triangle with a small circle at its tip. The label says that the small circle means the opposite. Output X goes out on the right.",
    "table-parts": "A truth table for X = NOT A with labels. Column A is the input. Column X is the output. Each row is one possible input. In row 1, A is 0 and X is 1. In row 2, A is 1 and X is 0.",
    "and-story": "A microwave with two checks. Is the door closed? Yes, so D is 1. Is Start pressed? Yes, so S is 1. Both are 1, so the microwave starts and X is 1.",
    "four-rows": "How to list two inputs. Column A is 0, 0, 1, 1. Column B is 0, 1, 0, 1. Together the four rows are 00, 01, 10 and 11, which is counting in binary from 0 to 3.",
    "or-story": "A house with two doorbell buttons, one at the front and one at the back. The front button is pressed, so F is 1. The back button is not pressed, so B is 0. One of them is 1, so the bell rings and X is 1.",
    "and-or": "The truth tables for AND and OR side by side. AND gives 0, 0, 0, 1. OR gives 0, 1, 1, 1. The rows 01 and 10 are marked because they are the only rows where the two gates are different.",
    "symbols": "The three gate symbols with their names. AND has a flat back and a round front. OR has a curved back and a pointed front. NOT is a triangle with a small circle at its tip.",
    "read-story": "A story turned into a circuit in three steps. 1, underline the key word: the light is on when it is dark and someone moves. 2, give each input a letter: D is dark, M is someone moves. 3, pick the gate: the word and means the AND gate, so X = D AND M.",
}


def img(name, key):
    return {"src": f"logic-course/{name}.svg", "alt": ALT[key], "width": 640, "height": 480}


def values(expr):
    """[({"A": 0, "B": 0}, 0), ...] for every row, worked out in Python (js/logic-course.js works it out again)."""
    names, t = sorted(set(re.findall(r"\b[A-Z]\b", expr))), tree(expr)
    rows = []
    for k in range(2 ** len(names)):
        v = {n: k >> (len(names) - 1 - i) & 1 for i, n in enumerate(names)}
        rows.append((v, run(t, v)))
    return rows


def live(expr, table=True, **more):
    return {"expr": expr, "mode": "live", "table": table, **more}


def predict(expr, **at):
    return {"expr": expr, "mode": "predict", "at": at}


def plain(expr, table=False, **more):
    return {"expr": expr, "mode": "plain", "table": table, **more}


def only_table(expr, **more):
    return {"expr": expr, "mode": "table", **more}


def learn(title, html, **more):
    return {"type": "learn", "title": title, "html": html, **more}


def quiz(ask, options, pos, explain, **more):
    return {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain, "pos": pos, **more}


def true_false(ask, right, explain, **more):
    return {"type": "quiz", "ask": ask, "options": ["True", "False"], "answer": 0 if right else 1, "explain": explain, **more}


def fill(ask, lines, extra, explain):
    return {"type": "fill", "title": "Fill in the blanks", "ask": ask, "code": lines, "extra": extra, "explain": explain}


def table(ask, expr, explain, given=0, work=None, work_given=False, **more):
    """work: the working columns, such as ["A AND B"]. work_given: they are filled in already, so only X is asked."""
    spec = {"expr": expr, "given": given, **({"work": work} if work else {}), **({"workGiven": True} if work_given else {})}
    return {"type": "table", "ask": ask, "table": spec, "explain": explain, **more}


def write_expr(ask, expr, explain, **more):
    """An expression to write, by typing or by tapping tiles (Section 3 on). Any expression with the same output passes."""
    return {"type": "write", "ask": ask, "write": {"expr": expr}, "explain": explain, **more}


def an(gate):
    return ("an " if gate[0] in "AOX" else "a ") + gate


PAIRS = {"AND": lambda a, b: a & b, "OR": lambda a, b: a | b, "NAND": lambda a, b: 1 - (a & b), "NOR": lambda a, b: 1 - (a | b), "XOR": lambda a, b: a ^ b}


def run(t, v):
    """The output, 0 or 1, of a tree from tree(). v: the value of each input, such as {"A": 1, "B": 0}."""
    return v[t] if isinstance(t, str) else 1 - run(t[1], v) if t[0] == "NOT" else PAIRS[t[0]](run(t[1], v), run(t[2], v))


def tree(expr):
    """"NOT (A AND B)" as ("NOT", ("AND", "A", "B")). Mixed gates always have brackets, so there is no order to work out."""
    words = re.findall(r"[A-Z]+|[()]", expr)

    def part():
        w = words.pop(0)
        if w == "NOT":
            return ("NOT", part())
        if w == "(":
            t = whole()
            words.pop(0)
            return t
        return w

    def whole():
        a = part()
        while words and words[0] in PAIRS:
            a = (words.pop(0), a, part())
        return a
    return whole()


def gates_in(t):
    """The gates of a tree, in the order to build them."""
    return [] if isinstance(t, str) else [g for kid in t[1:] for g in gates_in(kid)] + [t]


def long_solution(answer):
    """The help ladder for two or more gates. Gates of the same kind are numbered as on the board: AND gate 1, AND gate 2."""
    order, names, lines = gates_in(tree(answer)), {}, []
    for g in order:
        same = [x for x in order if x[0] == g[0]]
        names[g] = f"{g[0]} gate {same.index(g) + 1}" if len(same) > 1 else f"the {g[0]} gate"
    for g in order:
        again = [x for x in order[:order.index(g)] if x[0] == g[0]]
        lines.append(f"Tap {g[0]} to add {'another' if again else an(g[0])[:-len(g[0]) - 1]} {g[0]} gate.")
        kids = [k if isinstance(k, str) else names[k] for k in g[1:]]
        lines.append(f"Join {' and '.join(kids)} to {names[g]}.")
    lines.append(f"Join {names[order[-1]]} to X.")
    return [f"{k}. {x}" for k, x in enumerate(lines, 1)]


def solution(answer):
    """The help ladder for a circuit, one move on each line."""
    m = re.fullmatch(r"([A-Z]) (AND|OR|NAND|NOR|XOR) ([A-Z])", answer)
    if m:
        a, gate, b = m.groups()
        return [f"1. Tap {gate} to add {an(gate)} gate.", f"2. Join the dot of {a} to the top dot of the {gate} gate.", f"3. Join the dot of {b} to the bottom dot of the {gate} gate.", f"4. Join the {gate} gate to X."]
    m = re.fullmatch(r"NOT ([A-Z])", answer)
    if m:
        return ["1. Tap NOT to add a NOT gate.", f"2. Join the dot of {m.group(1)} to the NOT gate.", "3. Join the NOT gate to X."]
    return long_solution(answer) if " " in answer else [f"Join the dot of {answer} to the dot of X."]


def glitch(says):
    """Glitch, our own small gremlin who breaks circuits: put this first in the html of a "find the mistake" task. js/logic-course.js catches him when the
    circuit is right. says: his line, plain text."""
    return ('<div class="lb-glitch" data-lb-glitch><img src="../images/logic-course/glitch-loose.svg" width="84" height="84" alt="Glitch, a small purple gremlin with three eyes and a plug for a tail. He holds a spanner and grins.">'
            f"<p><strong>Glitch was here!</strong> \u201c{says}\u201d</p></div>")


def build(title, html, answer, hint, gates=("AND", "OR", "NOT"), start=None, steps=None, most=1, order=None, scene=None, **more):
    """A circuit to build ("start": a circuit with a mistake to fix). scene: a live picture from js/logic-scenes.js."""
    logic = {"inputs": sorted(set(re.findall(r"\b[A-Z]\b", answer))), "outputs": ["X"], "gates": list(gates), "answer": answer}
    if start:
        logic["start"] = start
    if order:   # where the switches sit, so that wires do not cross
        logic["order"] = list(order)
    if scene:
        logic["scene"] = scene
    checks = [{"type": "joined", "label": "Has a wire at every dot", "fail": "A part has no wire."},
              {"type": "output", "label": "Gives the right output in every row", "fail": "A row is wrong."}]
    if gates:
        checks.append({"type": "gates", "max": most, "label": f"Uses {most} gate{'s' if most > 1 else ''}", "fail": "There are too many gates."})
    return {"type": "code", "title": title, "html": html, "logic": logic, "hint": hint, "checks": checks, "solution": steps or solution(answer), **more}


def remember(n, line):
    return learn("Remember", f"<p>{line}</p>", remember=REM[n])


def save(number, lessons, folder=LC):
    text = json.dumps({"lessons": lessons}, ensure_ascii=False, indent=1)
    (folder / f"section-{number}.json").write_text(text + "\n", encoding="utf-8")
    steps = [s for les in lessons for s in les["steps"]]
    letters = ["ABCD"[s["pos"]] for s in steps if s["type"] == "quiz" and "pos" in s]
    runs = [i for i in range(len(letters) - 2) if letters[i] == letters[i + 1] == letters[i + 2]]
    print(f"section {number}: {len(lessons)} lessons, {len(steps)} steps, answers {''.join(letters)}" + (f"  THREE IN A ROW at {runs}" if runs else ""))
    for s in steps:   # wording rule: no sentence over 18 words
        for part in [s.get("html", ""), s.get("ask", ""), s.get("explain", ""), s.get("hint", "")]:
            for sentence in re.split(r"(?<=[.?!])\s+|</p>|</li>|<br>", part):
                words = re.sub(r"<[^>]+>", " ", sentence).split()
                if len(words) > 18:
                    print("  long sentence:", len(words), " ".join(words))


LESSONS = [
 {"id": "on-and-off", "title": "On and Off: 1 and 0", "summary": "Find out what 1 and 0 mean, and how a signal goes into a circuit and comes out.", "steps": [
    learn("Everything is on or off",
          "<p>A light switch has two positions: on and off. A computer works in the same way.</p>"
          "<p>A computer chip has billions of tiny switches inside. Each one is on or off.</p>"
          "<p>We write <strong>1</strong> for on. We write <strong>0</strong> for off.</p>",
          image=img("switch-on-off", "on-off"), cheat=[{"code": "1", "say": "On"}, {"code": "0", "say": "Off"}]),
    learn("In and out",
          "<p>A <strong>circuit</strong> is a path that signals move along. A signal is a 1 or a 0.</p>"
          "<p>A signal goes in on the left.</p><!--term--><p>A signal comes out on the right.</p><!--term-->"
          "<p>We use letters as names. <strong>A</strong> is an input. <strong>X</strong> is the output.</p>",
          terms=[T["Input"], T["Output"]], image=img("input-circuit-output", "in-out"),
          cheat=[{"code": "A, B", "say": "Names for inputs"}, {"code": "X", "say": "The name for the output"}]),
    learn("Try the switch",
          "<p>Here is a very small circuit. One wire joins switch A to lamp X.</p>"
          "<ol><li>Tap <strong>A</strong>. It changes from 0 to 1.</li><li>Look at the wire. A thick green wire carries a 1.</li><li>Look at lamp X. It is on when it shows 1.</li><li>Tap <strong>A</strong> again to turn it off.</li></ol>",
          circuit=live("A", table=False)),
    quiz("Switch A is 1. A wire joins it to lamp X. What is X?", ["1", "0", "2", "10"], 1,
         "The wire carries the 1 from A to X. So X is 1, and the lamp is on.", title="Predict, then switch on", circuit=predict("A", A=1)),
    learn("What is a logic gate?",
          "<p>A wire only passes a signal on. It cannot make a decision.</p><p>A <strong>logic gate</strong> can. It sits between the inputs and the output.</p><!--term-->"
          "<p>In this course you will use three gates: <strong>NOT</strong>, <strong>AND</strong> and <strong>OR</strong>. Each one has its own rule.</p>",
          terms=[T["Logic gate"]], image=img("logic-gate-steps", "gate-box"), cheat=[{"code": "Logic gate", "say": "Checks its inputs, follows one rule, gives 1 or 0"}]),
    learn("Worked example: find the input and the output",
          "<p><strong>Question:</strong> You press a doorbell and it rings. What is the input? What is the output?</p>"
          "<ol><li><strong>Ask: what goes in?</strong> You press the button. So the button is the input.</li>"
          "<li><strong>Ask: what comes out?</strong> The bell rings. So the bell is the output.</li>"
          "<li><strong>Write 1 and 0.</strong> Button pressed = 1, not pressed = 0. Bell ringing = 1, quiet = 0.</li></ol>"
          "<p><strong>Answer:</strong> The input is the button. The output is the bell.</p>"),
    quiz("You open a fridge door and a light comes on. What is the input?", ["The door", "The light", "The food", "The shelf"], 2,
         "The door is what you change, so it is the input. The light is what happens, so it is the output."),
    fill("Tap the words to finish each sentence.", ["[[1]] means on.", "[[0]] means off.", "A signal goes in at the [[input]].", "It comes out at the [[output]]."], ["wire", "2"],
         "1 is on and 0 is off. A signal goes in at the input and comes out at the output."),
    true_false("A logic gate can give an output of 5.", False, "A gate gives only 1 or 0. There is nothing in between."),
    build("Your turn: join your first wire", "<p>Make the lamp work. Join switch A to lamp X.</p>"
          "<ol><li>Tap the dot beside <strong>A</strong>.</li><li>Tap the dot beside <strong>X</strong>. A wire joins them.</li><li>Tap <strong>A</strong> to test it.</li><li>Tap <strong>Submit</strong>.</li></ol>",
          "A", "The dot of A is on its right side. The dot of X is on its left side.", gates=()),
    remember(1, "You can now read 1 and 0, and you know what goes in and what comes out.")]},

 {"id": "the-not-gate", "title": "The NOT Gate", "summary": "Meet the gate that gives the opposite, write your first logic expression and read your first truth table.", "steps": [
    learn("The opposite", "<p>Think about a fridge. When the door is closed, the light is off. When the door is open, the light is on.</p>"
          "<p>The light always does the <strong>opposite</strong> of the door. A NOT gate does this.</p><!--term-->",
          terms=[T["NOT gate"]], image=img("not-fridge", "not-story")),
    learn("The symbol and the expression", "<p>This is the NOT gate. It has <strong>one</strong> input and one output.</p>"
          "<p>We can also write the circuit in words. This is quicker than drawing it.</p><!--term--><p>Say it like this: \u201cX equals NOT A\u201d.</p>",
          terms=[T["Logic expression"]], image=img("not-gate-symbol", "not-symbol"),
          cheat=[{"code": "X = NOT A", "say": "X is the opposite of A"}]),
    learn("Your first truth table", "<p>An input can be 0 or 1. We want to know the output for both.</p><p>A table shows this.</p><!--term-->"
          "<p>NOT has one input, so its truth table has <strong>2 rows</strong>.</p>",
          terms=[T["Truth table"]], image=img("truth-table-parts", "table-parts"),
          cheat=[{"code": "Truth table", "say": "Every possible input, with its output"}]),
    learn("Worked example: use the NOT rule", "<p><strong>Question:</strong> X = NOT A, and A is 0. What is X?</p><!--circuit-->"
          "<ol><li><strong>Read the input.</strong> A is 0.</li><li><strong>Say the rule.</strong> NOT gives the opposite of its input.</li><li><strong>Use the rule.</strong> The opposite of 0 is 1.</li></ol>"
          "<p><strong>Answer:</strong> X = 1.</p>", circuit=plain("NOT A")),
    learn("Try the switch", "<p>Tap <strong>A</strong>. Watch the lamp and the truth table.</p><p>The row with the orange edge matches the switch.</p>", circuit=live("NOT A")),
    quiz("What does a NOT gate do to a 1?", ["It changes it to 0", "It keeps it as 1", "It changes it to 2", "It stops the signal, so there is no output"], 3,
         "NOT gives the opposite. The opposite of 1 is 0."),
    quiz("A is 1. What is X?", ["0", "1", "2", "10"], 0, "The input is 1. NOT gives the opposite, so X is 0.", title="Predict, then switch on", circuit=predict("NOT A", A=1)),
    fill("Tap the words to finish the expression and the sentences.", ["X = [[NOT]] A", "NOT has [[one]] input.", "If A = 0, then X = [[1]]."], ["two", "0", "WIRE"],
         "X = NOT A means that X is the opposite of A. NOT is the only gate with one input."),
    table("Fill in the truth table for X = NOT A.", "NOT A", "X is always the opposite of A. When A is 0, X is 1. When A is 1, X is 0."),
    build("Find the mistake: the lamp is wrong", glitch("Hi, I am Glitch! I break circuits. One NOT gate is good, so I added one more.") + "<p>This circuit must do <strong>X = NOT A</strong>. But it has two NOT gates.</p>"
          "<p>The second NOT turns the signal back again. So X is the same as A.</p><ol><li>Tap one NOT gate. Tap <strong>Delete</strong>.</li><li>Join the wires again.</li></ol>",
          "NOT A", "Keep one NOT gate. It needs a wire from A, and a wire to X.", start="NOT (NOT A)",
          steps=["1. Tap one NOT gate, then tap Delete.", "2. Join the dot of A to the NOT gate that is left.", "3. Join the NOT gate to X."]),
    build("Your turn: a garden lamp", "<p>A garden lamp comes on when the sun is <strong>not</strong> up.</p><ul><li><strong>S</strong> = 1 when the sun is up.</li><li><strong>X</strong> = 1 when the lamp is on.</li></ul>"
          "<p>Build the circuit. Then tap S to test it.</p>", "NOT S", "The lamp is the opposite of the sun. Which gate gives the opposite?", scene="garden"),
    remember(2, "You know your first gate, and you can read its truth table.")]},

 {"id": "the-and-gate", "title": "The AND Gate", "summary": "Use a gate that needs both inputs to be 1, and find out why two inputs need four rows.", "steps": [
    learn("Both must be true", "<p>A microwave has two checks. The door must be closed <strong>and</strong> you must press Start.</p>"
          "<p>If only one is true, the microwave does not start. An AND gate works like this.</p><!--term-->", terms=[T["AND gate"]], image=img("and-microwave", "and-story")),
    learn("The symbol and the expression", "<p>The AND gate has <strong>two</strong> inputs and one output.</p><p>Its back is flat. Its front is round, like the letter D.</p>"
          "<p>The logic expression is <strong>X = A AND B</strong>.</p>", circuit=plain("A AND B"), cheat=[{"code": "X = A AND B", "say": "X is 1 only when A and B are both 1"}]),
    learn("Why four rows?", "<p>Two inputs can be set in four ways. The truth table needs one row for each way.</p>"
          "<p>Always write the rows in this order: <strong>00, 01, 10, 11</strong>. It is counting in binary. Then you never miss a row.</p>",
          image=img("four-rows", "four-rows"), cheat=[{"code": "00, 01, 10, 11", "say": "The four rows for two inputs, always in this order"}]),
    learn("The AND truth table", "<p>Read each row from left to right. X is 1 in only <strong>one</strong> row: the last one.</p><p>In that row, A and B are both 1.</p>", circuit=plain("A AND B", table=True)),
    learn("Worked example: use the AND rule", "<p><strong>Question:</strong> X = A AND B. A is 1 and B is 0. What is X?</p>"
          "<ol><li><strong>Read the inputs.</strong> A is 1. B is 0.</li><li><strong>Say the rule.</strong> AND gives 1 only when both inputs are 1.</li><li><strong>Check.</strong> Are both 1? No. B is 0.</li></ol>"
          "<p><strong>Answer:</strong> X = 0.</p>"),
    learn("Try the switches", "<p>Tap <strong>A</strong> and <strong>B</strong>. Try all four rows of the table.</p><p>You can also tap a row. The switches change to match it.</p>", circuit=live("A AND B")),
    quiz("When does an AND gate give 1?", ["Only when both inputs are 1", "When one input is 1 and the other is 0", "When both inputs are 0", "When the first input is 1"], 1,
         "AND needs both inputs to be 1. One is not enough."),
    quiz("A is 0 and B is 1. What is X?", ["0", "1", "2", "01"], 2, "Only B is 1. AND needs both inputs to be 1, so X is 0.", title="Predict, then switch on", circuit=predict("A AND B", A=0, B=1)),
    fill("Tap the words to finish the expression and the sentences.", ["X = A [[AND]] B", "X is 1 only when [[both]] inputs are 1.", "Two inputs make [[4]] rows."], ["NOT", "one", "2"],
         "AND gives 1 only when both inputs are 1. Two inputs can be set in 4 ways, so there are 4 rows."),
    table("Fill in the truth table for X = A AND B.", "A AND B", "Only the last row gives 1, because only there are both inputs 1."),
    build("Find the mistake: the wrong gate", glitch("AND is so strict. I put in my favourite gate!") + "<p>This circuit must do <strong>X = A AND B</strong>. But the lamp comes on too often.</p>"
          "<ol><li>Tap the switches. Find a row that is wrong.</li><li>Tap the gate. Tap <strong>Delete</strong>.</li><li>Add the right gate and join the wires.</li></ol>",
          "A AND B", "Read the name on the gate. Is it the gate in the expression?", start="A OR B",
          steps=["1. Tap the OR gate, then tap Delete.", "2. Tap AND to add an AND gate.", "3. Join A and B to the AND gate.", "4. Join the AND gate to X."]),
    build("Your turn: a safe ride", "<p>A park ride starts when the gate is shut <strong>and</strong> the button is pressed.</p>"
          "<ul><li><strong>B</strong> = 1 when the button is pressed.</li><li><strong>G</strong> = 1 when the gate is shut.</li><li><strong>X</strong> = 1 when the ride starts.</li></ul><p>Build the circuit. Test all four rows.</p>",
          "B AND G", "Both things must be true. Look for the small word in the story.", scene="ride"),
    remember(3, "You can use an AND gate and write four rows in the right order.")]},

 {"id": "the-or-gate", "title": "The OR Gate", "summary": "Use a gate that needs only one input to be 1, and compare it with AND.", "steps": [
    learn("One is enough", "<p>A house has two doorbell buttons. One is at the front and one is at the back.</p>"
          "<p>The bell rings when someone presses the front button <strong>or</strong> the back button. One press is enough.</p><p>An OR gate works like this.</p><!--term-->",
          terms=[T["OR gate"]], image=img("or-doorbell", "or-story")),
    learn("The symbol and the expression", "<p>The OR gate has two inputs and one output.</p><p>Its back is curved. Its front has a point.</p><p>The logic expression is <strong>X = A OR B</strong>.</p>",
          circuit=plain("A OR B"), cheat=[{"code": "X = A OR B", "say": "X is 1 when A is 1, B is 1, or both are"}]),
    learn("The OR truth table", "<p>X is 0 in only <strong>one</strong> row: the first one. There, both inputs are 0.</p>"
          "<p>Look at the last row. Both inputs are 1, and X is <strong>still 1</strong>.</p><p>In everyday talk, \u201cor\u201d can mean \u201cone, but not both\u201d. An OR gate is different. Both is fine.</p>", circuit=plain("A OR B", table=True)),
    learn("AND and OR side by side", "<p>AND needs both inputs to be 1. OR needs only one.</p><p>So they are different in only two rows: <strong>01</strong> and <strong>10</strong>.</p>", image=img("and-or-tables", "and-or")),
    learn("Worked example: use the OR rule", "<p><strong>Question:</strong> X = A OR B. A is 0 and B is 1. What is X?</p>"
          "<ol><li><strong>Read the inputs.</strong> A is 0. B is 1.</li><li><strong>Say the rule.</strong> OR gives 1 when one input is 1, or both are.</li><li><strong>Check.</strong> Is there a 1? Yes. B is 1.</li></ol><p><strong>Answer:</strong> X = 1.</p>"),
    learn("Try the switches", "<p>Tap <strong>A</strong> and <strong>B</strong>. Can you find the only row where the lamp is off?</p>", circuit=live("A OR B")),
    quiz("How many rows of the OR truth table give 1?", ["3", "1", "2", "4"], 3, "The rows 01, 10 and 11 all have a 1 in them. Only 00 gives 0."),
    quiz("A is 1 and B is 1. What is X?", ["1", "0", "2", "11"], 0, "OR gives 1 when both inputs are 1. The output is never 2.", title="Predict, then switch on", circuit=predict("A OR B", A=1, B=1)),
    fill("Tap the words to finish the expression and the sentences.", ["X = A [[OR]] B", "X is 0 only when both inputs are [[0]].", "If both inputs are 1, X is [[1]]."], ["AND", "2", "NOT"],
         "OR gives 0 only when there is no 1 at all. When both inputs are 1, X is 1."),
    table("Fill in the truth table for X = A OR B.", "A OR B", "Every row with a 1 in it gives 1. Only the first row gives 0."),
    build("Find the mistake: one gate too many", glitch("You say yes, I say no! I changed every answer.") + "<p>This circuit must do <strong>X = A OR B</strong>. But every row is wrong!</p>"
          "<ol><li>Look at the gates. Which one should not be there?</li><li>Tap that gate. Tap <strong>Delete</strong>.</li><li>Join the wire again.</li></ol>",
          "A OR B", "The last gate changes every output to the opposite.", start="NOT (A OR B)",
          steps=["1. Tap the NOT gate, then tap Delete.", "2. Join the OR gate to X."]),
    build("Your turn: a car light", "<p>The light inside a car comes on when the left <strong>or</strong> right door is open.</p>"
          "<ul><li><strong>L</strong> = 1 when the left door is open.</li><li><strong>R</strong> = 1 when the right door is open.</li><li><strong>X</strong> = 1 when the light is on.</li></ul><p>Build the circuit. Test all four rows.</p>",
          "L OR R", "One open door is enough. Look for the small word in the story.", scene="carlight"),
    remember(4, "You can use an OR gate, and you know how it is different from AND.")]},

 {"id": "which-gate-is-it", "title": "Which Gate Is It?", "summary": "Tell AND, OR and NOT apart from a symbol, a truth table or a story.", "steps": [
    learn("Three shapes", "<p>In an exam, a gate has no name on it. You need to know its shape.</p><!--term--><p>Look at the <strong>back</strong> of the gate first. Then look at the front.</p>",
          terms=[T["Symbol"]], image=img("three-symbols", "symbols"),
          cheat=[{"code": "AND symbol", "say": "Flat back, round front"}, {"code": "OR symbol", "say": "Curved back, pointed front"}, {"code": "NOT symbol", "say": "Triangle with a small circle"}]),
    learn("Three rules", "<p>Each gate also has its own pattern in the truth table. Read column X from top to bottom.</p>"
          '<div class="table-wrap"><table class="lesson-table"><thead><tr><th scope="col">Gate</th><th scope="col">Rule</th><th scope="col">Column X</th></tr></thead><tbody>'
          "<tr><td><strong>NOT</strong></td><td>Gives the opposite</td><td>1, 0</td></tr><tr><td><strong>AND</strong></td><td>Both inputs must be 1</td><td>0, 0, 0, 1</td></tr>"
          "<tr><td><strong>OR</strong></td><td>One input must be 1, or both</td><td>0, 1, 1, 1</td></tr></tbody></table></div>",
          cheat=[{"code": "0, 0, 0, 1", "say": "Column X for AND"}, {"code": "0, 1, 1, 1", "say": "Column X for OR"}, {"code": "1, 0", "say": "Column X for NOT"}]),
    learn("Worked example: name the gate from its table", "<p><strong>Question:</strong> Which gate has this truth table?</p><!--circuit-->"
          "<ol><li><strong>Count the inputs.</strong> There are two: A and B. So it is not NOT.</li><li><strong>Find the rows where X is 1.</strong> There is only one: 11.</li><li><strong>Match the rule.</strong> X is 1 only when both inputs are 1.</li></ol>"
          "<p><strong>Answer:</strong> It is an AND gate.</p>", circuit=only_table("A AND B")),
    quiz("Which gate is this?", ["OR", "AND", "NOT", "It is only a wire"], 1, "The back is curved and the front has a point. This is the OR symbol.", title="Name the symbol", circuit=plain("A OR B", unnamed=True)),
    quiz("Which gate is this?", ["AND", "OR", "NOT", "It is only a wire"], 3, "The back is flat and the front is round. This is the AND symbol.", title="Name the symbol", circuit=plain("A AND B", unnamed=True)),
    quiz("Which gate has this truth table?", ["OR", "AND", "NOT", "None of the three gates"], 0, "X is 1 in every row that has a 1 in it. This is the OR rule.", title="Name the table", circuit=only_table("A OR B")),
    quiz("You can go on the ride if you are tall enough and you have a ticket. Which gate is this?", ["AND", "OR", "NOT", "No gate can do this"], 2,
         "You need both things: you must be tall enough and have a ticket. So it is AND.", title="Name the story"),
    quiz("The gate is hidden. Tap the switches to test it. Which gate is it?", ["AND", "OR", "NOT", "It is only a wire"], 1,
         "The lamp is on only when both switches are 1. So the hidden gate is AND.", title="Gate detective", circuit={"expr": "A AND B", "mode": "live", "table": False, "mystery": True}),
    fill("Match each shape with its gate.", ["Flat back, round front: [[AND]]", "Curved back, pointed front: [[OR]]", "Triangle, small circle: [[NOT]]"], ["LAMP", "WIRE"],
         "Look at the back first. A flat back is AND, a curved back is OR, and a triangle is NOT."),
    table("Read the symbol. Then fill in its truth table.", "A OR B", "The symbol has a curved back, so it is OR. X is 1 when one input is 1, or both are.", circuit=plain("A OR B", unnamed=True)),
    build("Find the mistake: match the table", glitch("Your table and my circuit do not match. Oops!") + "<p>This circuit must match the truth table. At the moment it does not.</p><p>Work out which gate the table needs. Then change the gate.</p>",
          "A AND B", "Look at column X. It has only one 1, in the last row.", start="A OR B", circuit=only_table("A AND B"),
          steps=["1. The table is for AND. Tap the OR gate, then tap Delete.", "2. Tap AND to add an AND gate.", "3. Join A and B to the AND gate.", "4. Join the AND gate to X."]),
    build("Your turn: from table to circuit", "<p>Build a circuit with this truth table. You need only one gate.</p>", "A OR B", "X is 0 in only one row. Which gate does that?", circuit=only_table("A OR B")),
    remember(5, "You can tell the three gates apart from a symbol, a table or a story.")]},

 {"id": "my-smart-room", "title": "Quiz and Project: My Smart Room", "summary": "Check what you know about AND, OR and NOT, then build three circuits for a smart room.", "steps": [
    learn("From a story to a circuit", "<p>You will soon build circuits for a smart room. First, learn how to read a story.</p>"
          "<ol><li><strong>Underline</strong> the words and, or, not.</li><li><strong>Give each input a letter.</strong> Write what 1 means.</li><li><strong>Pick the gate</strong> that matches the word.</li></ol>",
          image=img("story-to-circuit", "read-story"), cheat=[{"code": "Story to circuit", "say": "Underline the word, name the inputs, pick the gate"}]),
    quiz("What does 0 mean in a circuit?", ["Off", "On", "Broken", "Nothing is joined"], 2, "0 means off. 1 means on.", title="Question 1 of 10"),
    quiz("Which gate has only one input?", ["NOT", "AND", "OR", "All three gates"], 0, "NOT has one input. AND and OR have two.", title="Question 2 of 10"),
    quiz("X = A AND B. Which inputs make X = 1?", ["A = 1 and B = 1", "A = 1 and B = 0", "A = 0 and B = 1", "A = 0 and B = 0"], 3, "AND needs both inputs to be 1.", title="Question 3 of 10"),
    quiz("X = A OR B. Which inputs make X = 0?", ["A = 0 and B = 0", "A = 0 and B = 1", "A = 1 and B = 0", "A = 1 and B = 1"], 1, "OR gives 0 only when both inputs are 0.", title="Question 4 of 10"),
    true_false("A truth table lists every possible input.", True, "It has one row for each way to set the inputs. So nothing is missed.", title="Question 5 of 10"),
    quiz("How many rows does a truth table with two inputs have?", ["4", "2", "3", "8"], 2, "The rows are 00, 01, 10 and 11. That is 4 rows.", title="Question 6 of 10"),
    quiz("Which gate is this?", ["NOT", "AND", "OR", "It is only a wire"], 1, "A triangle with a small circle is the NOT symbol.", title="Question 7 of 10", circuit=plain("NOT A", unnamed=True)),
    quiz("A phone buzzes when you get a call or a message. Which gate is this?", ["OR", "AND", "NOT", "No gate can do this"], 3, "One of the two is enough. So it is OR.", title="Question 8 of 10"),
    {**fill("Tap the words to finish the three rules.", ["[[NOT]] gives the opposite.", "[[AND]] needs both inputs to be 1.", "[[OR]] needs only one input to be 1."], ["LAMP", "INPUT"],
            "These are the three rules of this section. Say them out loud to learn them."), "title": "Question 9 of 10: fill in the blanks"},
    {**fill("Tap the words to finish the sentences.", ["X = NOT A is a logic [[expression]].", "A [[truth table]] lists every input.", "The shape of a gate is its [[symbol]]."], ["lamp", "wire"],
            "An expression is written in words. A truth table shows every row. A symbol is a shape."), "title": "Question 10 of 10: fill in the blanks"},
    table("Plan the night light. It is on when it is dark and someone moves. Fill in its truth table.", "D AND M", "The word is \u201cand\u201d, so both inputs must be 1. Only the last row gives 1.",
          title="Project: plan the night light", html="<ul><li><strong>D</strong> = 1 when it is dark.</li><li><strong>M</strong> = 1 when someone moves.</li><li><strong>X</strong> = 1 when the light is on.</li></ul>", project=True),
    build("Project 1 of 3: night light", "<p>The night light is on when it is dark <strong>and</strong> someone moves.</p>"
          "<ul><li><strong>D</strong> = 1 when it is dark.</li><li><strong>M</strong> = 1 when someone moves.</li><li><strong>X</strong> = 1 when the light is on.</li></ul><p>Build the circuit. Test every row with your table.</p>",
          "D AND M", "Both things must be true.", scene="nightlight", project=True),
    build("Project 2 of 3: fan", "<p>The fan is on when the room is hot <strong>or</strong> the button is pressed.</p>"
          "<ul><li><strong>B</strong> = 1 when the button is pressed.</li><li><strong>H</strong> = 1 when the room is hot.</li><li><strong>X</strong> = 1 when the fan is on.</li></ul><p>Build the circuit. Test every row.</p>",
          "B OR H", "One of them is enough.", scene="fan", project=True),
    build("Project 3 of 3: door alarm", "<p>The alarm is on when the door is <strong>not</strong> closed.</p>"
          "<ul><li><strong>C</strong> = 1 when the door is closed.</li><li><strong>X</strong> = 1 when the alarm is on.</li></ul><p>Build the circuit. Test both rows.</p>",
          "NOT C", "The alarm does the opposite of C.", scene="alarm", project=True),
    remember(6, "Your smart room works! You turned three stories into three circuits.")]},
]

COURSE = {
 "title": "Logic Gates Basic: Build Circuits That Decide",
 "page_title": "Learn Logic Gates: Free Course on AND, OR and NOT",
 "intro": "Find out how a computer makes decisions. A logic gate looks at 1s and 0s and gives an answer: 1 or 0. In this course you learn three gates, AND, OR and NOT. You join them with wires, tap the switches and watch the lamp.",
 "description": "A free logic gates course for beginners aged 11 and up. Learn AND, OR and NOT with truth tables, symbols and expressions, and build circuits in your browser.",
 "level": "Beginner",
 "teaches": "Logic gates: inputs and outputs, NOT, AND and OR gates, gate symbols, truth tables, logic expressions and logic circuits",
 "before": "You do not need to know anything first. If you know that a light can be on or off, you can start.",
 "how": [
  "<strong>Learn:</strong> each lesson explains one idea with a story, a picture and a worked example.",
  "<strong>Try:</strong> tap the switches in a real circuit. The lamp and the truth table change at once.",
  "<strong>Check:</strong> answer quick quiz questions, fill in the blanks and fill in truth tables.",
  "<strong>Build:</strong> tap a gate to add it. Tap a dot, then another dot, to join them with a wire. <strong>Submit</strong> tests every row. If a row is wrong, it shows you which one.",
  "<strong>Stuck?</strong> Open the hint, or ask for more help under the board.",
  "<strong>Save:</strong> your progress and your circuits are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below).",
  "<strong>Links to your exam:</strong> the symbols, words and tables match <a href=\"../igcse-cs/boolean-logic.html\">Unit 10 Boolean Logic</a> of Cambridge IGCSE Computer Science. You can also build freely in the <a href=\"../tools/logic-gate-simulator.html\">Logic Gate Simulator</a>."],
 "sections": [
  {"number": 1, "title": "One Gate at a Time", "summary": "Learn what 1 and 0 mean, then meet the NOT, AND and OR gates one by one.", "file": "section-1.json", "notes": "notes-1.json",
   "worksheet": {"online": "worksheet-1.json", "file": "logic-course/section-1-worksheet.pdf", "answer": "logic-course/section-1-answers.pdf"}},
  {"number": 2, "title": "Pairs", "summary": "Join two gates together, use three inputs and learn why brackets matter."},
  {"number": 3, "title": "Threes", "summary": "Build circuits with three gates, and turn stories and expressions into circuits."},
  {"number": 4, "title": "Bigger Circuits", "summary": "Use four and five gates, and build the door of an escape room."}],
}

if __name__ == "__main__":
    save(1, LESSONS)
    if not (LC / "course.json").exists():   # after this, edit course.json by hand (the section pictures are added by their own script)
        (LC / "course.json").write_text(json.dumps(COURSE, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("course.json written")
