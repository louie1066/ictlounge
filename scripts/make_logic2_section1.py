"""Builds content/logic-course-2/section-1.json (Logic Gates Advanced, Section 1 Six Gates, One at a Time). Run: python3 scripts/make_logic2_section1.py
Helpers come from make_logic_section1.py (Logic Gates Basic). Diagrams: scripts/make_logic2_diagrams.py. Notes: scripts/make_logic2_notes1.py.
Worksheet: scripts/make_logic_worksheets.py. Tests: node scripts/test_logic_engine.js, scripts/test_logic_browser.py and test_logic_worksheet.py.

Later sections: from make_logic2_section1 import SIX, T2, REM2, ALT2, img, write_expr, build, remember, rows_table, save2 and the other helpers.
Key words, Remember boxes, live pictures and the project were approved by Mark (claude/logic-gates-advanced-section1-proposal.md).
Wording rule: one idea in each sentence, about 15 words at most. Every new gate: the expression and its parts, what it means in words, numbers
in place of the letters, the table written in steps, and one row read aloud."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_logic_section1 as basic   # noqa: E402
from make_logic_section1 import fill, glitch, learn, live, only_table, plain, predict, quiz, save, table, true_false, values   # noqa: E402,F401

LC2 = Path(__file__).resolve().parent.parent / "content" / "logic-course-2"
SIX = ("AND", "OR", "NOT", "NAND", "NOR", "XOR")

T2 = {
    "Invert": {"word": "Invert", "say": "To change a signal to its opposite.", "eg": "1 becomes 0"},
    "Small circle": {"word": "Small circle", "say": "A circle at the output of a gate symbol. It means that the output is inverted.", "eg": "The circle on a NOT gate"},
    "NAND gate": {"word": "NAND gate", "say": "Gives 0 only when both inputs are 1. It is AND, then NOT.", "eg": "1 NAND 1 = 0", "mark": "NAND"},
    "NOR gate": {"word": "NOR gate", "say": "Gives 1 only when both inputs are 0. It is OR, then NOT.", "eg": "0 NOR 0 = 1", "mark": "NOR"},
    "XOR gate": {"word": "XOR gate", "say": "Gives 1 only when the inputs are different.", "eg": "1 XOR 0 = 1", "mark": "XOR"},
    "Exclusive": {"word": "Exclusive", "say": "One or the other, but not both. XOR is short for \u201cexclusive OR\u201d.", "eg": "Tea or coffee, but not both"},
}
REM2 = {
    1: ["AND needs both inputs to be 1. OR needs only one. NOT gives the opposite.", "A small circle on a gate means that the output is inverted."],
    2: ["NAND is the opposite of AND.", "NAND gives 0 in only one row: 11."],
    3: ["NOR is the opposite of OR.", "NOR gives 1 in only one row: 00."],
    4: ["XOR gives 1 when the inputs are different.", "XOR gives 0 when the inputs are the same."],
    5: ["OR and XOR differ in only one row: 11.", "OR gives 1 there. XOR gives 0."],
    6: ["Look at the back of the symbol first, then look for a small circle.", "An extra curved line at the back means XOR."],
    7: ["NOT has one input. The other five gates have two.", "Three tests are enough to name a gate with two inputs: 00, 01 and 11."],
}
ALT2 = {
    "invert": "Two NOT gates. In the first, 0 goes in and 1 comes out. In the second, 1 goes in and 0 comes out. The words below say: to invert a signal is to change it to its opposite.",
    "circle": "Two symbols with a small circle at the output. The first is a triangle and a circle, which is NOT. The second is the AND shape and a circle, which means AND, then NOT. An arrow points to each circle.",
    "parts-two": "The expression X = NOT (A AND B) with a label for each part. X is the output. The brackets hold the first gate, A AND B. NOT is the second gate. Below: brackets first, P = A AND B. Then invert P, X = NOT P.",
    "to-expression": "A circuit with two gates. Gate 1 is AND, with the inputs A and B. Gate 2 is NOT, and it gives X. Below, three steps: 1, write gate 1, A AND B. 2, put it in brackets. 3, write gate 2 in front, so X = NOT (A AND B).",
    "to-circuit": "Three steps to draw the circuit for X = A AND (NOT B). Step 1: do the brackets first, so draw a NOT gate on B. Step 2: draw the last gate, AND. Join A and the NOT gate to it. Step 3: join the AND gate to X.",
    "car-park": "A car park with two spaces, drawn twice. On the left, one space is empty, so the sign shows SPACE and X is 1. On the right, a car is in each space, so the sign is off and X is 0.",
    "nand-symbol": "The NAND symbol with labels. It has a flat back and a round front, like AND. A small circle at the output means that the output is inverted. Below: AND, then NOT.",
    "parts-nand": "The expression X = A NAND B with a label for each part. X is the output. The equals sign means: is. A is the first input. NAND is the gate, between the inputs. B is the second input. Below: X is 0 only when A and B are both 1.",
    "write-nand": "How to write the truth table for X = A NAND B in steps. First the headings A, B, P and X. Then the inputs 00, 01, 10 and 11. Then column P, which is A AND B: 0, 0, 0, 1. Last, column X, the opposite of P: 1, 1, 1, 0.",
    "bus": "Two buses. The first has both doors closed. F is 0 and B is 0, so X is 1 and the bus can leave. The second has its front door open. F is 1 and B is 0, so X is 0 and the bus must wait.",
    "nor-symbol": "The NOR symbol with labels. It has a curved back and a pointed front, like OR. A small circle at the output means that the output is inverted. Below: OR, then NOT.",
    "parts-nor": "The expression X = A NOR B with a label for each part. X is the output. The equals sign means: is. A is the first input. NOR is the gate, between the inputs. B is the second input. Below: X is 1 only when A and B are both 0.",
    "write-nor": "How to write the truth table for X = A NOR B in steps. First the headings A, B, P and X. Then the inputs 00, 01, 10 and 11. Then column P, which is A OR B: 0, 1, 1, 1. Last, column X, the opposite of P: 1, 0, 0, 0.",
    "one-gate": "Two circuits that do the same job. The first, from Logic Gates Basic, has four gates: OR, AND, NOT and AND. The second has only one gate, XOR. Both give the outputs 0, 1, 1, 0.",
    "xor-symbol": "The XOR symbol with labels. It has a curved back and a pointed front, like OR. There is an extra curved line at the back. There is no small circle at the output.",
    "parts-xor": "The expression X = A XOR B with a label for each part. X is the output. The equals sign means: is. A is the first input. XOR is the gate, between the inputs. B is the second input. Below: X is 1 only when A and B are different.",
    "write-xor": "How to write the truth table for X = A XOR B in three steps. Step 1: write the headings A, B and X. Step 2: write the inputs 00, 01, 10 and 11. Step 3: work out column X, which is 0, 1, 1, 0.",
    "drinks": "Two questions in a cafe. On the left: milk or sugar? You can have milk, sugar or both, so this is OR. On the right: tea or coffee? You choose one, but not both, so this is XOR.",
    "or-xor": "The truth tables for OR and XOR side by side. OR gives 0, 1, 1, 1. XOR gives 0, 1, 1, 0. The last row, 11, is marked because it is the only row that is different.",
    "six": "The symbols of the six gates with their names. AND: flat back, no circle. NAND: flat back and a small circle. OR: curved back, no circle. NOR: curved back and a small circle. XOR: curved back with an extra line. NOT: a triangle and a small circle.",
    "name-steps": "How to name a symbol. Look at the back. A flat back with no circle is AND, and with a circle is NAND. A curved back with no circle is OR, and with a circle is NOR. A curved back with an extra line is XOR. A triangle is NOT.",
    "boxes": "Six closed boxes with question marks. The first box has one switch. The other five boxes have two switches each. Every box has a lamp. Glitch the gremlin stands on top and grins.",
}


def img(name, key):
    return {"src": f"logic-course-2/{name}.svg", "alt": ALT2[key], "width": 640, "height": 480}


def write_expr(ask, expr, explain, gates=SIX, **more):
    return {"type": "write", "ask": ask, "write": {"expr": expr, "gates": list(gates)}, "explain": explain, **more}


def build(*args, gates=SIX, **more):
    return basic.build(*args, gates=gates, **more)


def remember(n, line):
    return learn("Remember", f"<p>{line}</p>", remember=REM2[n])


def save2(number, lessons):
    save(number, lessons, folder=LC2)


def rows_table(heads, *rows):
    """A small table in a lesson. The first cell of each row is bold."""
    return ('<div class="table-wrap"><table class="lesson-table"><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in heads) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{f'<strong>{c}</strong>' if k == 0 else c}</td>" for k, c in enumerate(r)) + "</tr>" for r in rows) + "</tbody></table></div>")


def key(*lines):
    """What each letter means: key("B = 1 when ...", ...)."""
    return "<ul>" + "".join(f"<li><strong>{t[0]}</strong>{t[1:]}</li>" for t in lines) + "</ul>"


FOUR = ("AND", "OR", "NOT", "NAND")   # the gates met so far, for the boards in lessons 2 and 3
FIVE = FOUR + ("NOR",)
DRONE = key("B = 1 when the battery is charged.", "G = 1 when there is a GPS signal.", "X = 1 when the drone takes off.")
SUB = key("F = 1 when the front hatch is closed.", "R = 1 when the rear hatch is closed.", "X = 1 when the \u201cDo not dive\u201d light is on.")
DRAGON = key("L = 1 when there is light.", "N = 1 when there is noise.", "X = 1 when the dragon sleeps.")
TUG = key("L = 1 when the left team pulls.", "R = 1 when the right team pulls.", "X = 1 when the rope moves.")
ICE = key("C = 1 when you press chocolate.", "M = 1 when you press mint.", "X = 1 when you get an ice cream.")
MUSEUM = key("E = 1 when someone is in the east room.", "W = 1 when someone is in the west room.", "X = 1 when the doors lock.")
TRAP = key("L = 1 when the left bar is there.", "R = 1 when the right bar is there.", "X = 1 when the trap shuts.")


OR_XOR = rows_table(("A, B", "OR: is there a 1?", "XOR: are they different?"), ("0, 0", "No: 0", "No: 0"), ("0, 1", "Yes: 1", "Yes: 1"), ("1, 0", "Yes: 1", "Yes: 1"), ("1, 1", "Yes: 1", "No: 0"))


def box_job(job, box, expr, options, pos, explain, how):
    """Jobs 2 to 7 of the project: one hidden gate. The right answer turns the box over."""
    return quiz(how, options, pos, explain, title=f"Job {job} of 9: open box {box}", circuit={"expr": expr, "mode": "live", "table": False, "mystery": True}, project=True)


LESSONS = [
 {"id": "the-small-circle", "title": "AND, OR, NOT and the Small Circle", "summary": "Go over the three basic gates, and find out what a small circle on a gate symbol means.", "steps": [
    learn("Three gates that you know", "<p>In Logic Gates Basic you met three gates. Here are their rules again.</p>"
          + rows_table(("Gate", "Rule", "Column X"), ("AND", "Gives 1 only when both inputs are 1", "0, 0, 0, 1"), ("OR", "Gives 1 when one input is 1, or both are", "0, 1, 1, 1"), ("NOT", "Gives the opposite of its input", "1, 0"))
          + "<p>Column X is read from top to bottom. The input rows are 00, 01, 10, 11.</p><p>In this section you meet three more gates: <strong>NAND</strong>, <strong>NOR</strong> and <strong>XOR</strong>.</p>",
          cheat=[{"code": "X = A AND B", "say": "1 only when both inputs are 1"}, {"code": "X = A OR B", "say": "1 when one input is 1, or both are"}, {"code": "X = NOT A", "say": "The opposite of A"}]),
    learn("Invert a signal", "<p>A NOT gate changes 0 to 1, and 1 to 0. There is a word for this.</p><!--term--><p>So a NOT gate <strong>inverts</strong> its input.</p>",
          terms=[T2["Invert"]], image=img("invert-a-signal", "invert"), cheat=[{"code": "Invert", "say": "Change 1 to 0, or 0 to 1"}]),
    learn("The small circle", "<p>Look at the tip of the NOT symbol. It has a small circle.</p><!--term--><p>Other gates can have this circle too. It always means the same: the output is <strong>inverted</strong>.</p>"
          "<p>Three of the six gates have a small circle: NOT, NAND and NOR.</p>",
          terms=[T2["Small circle"]], image=img("small-circle", "circle"), cheat=[{"code": "Small circle", "say": "The output is inverted"}]),
    learn("Invert the output of AND", "<p>Join a NOT gate to the output of an AND gate. The expression is:<br><code>X = NOT (A AND B)</code></p>"
          "<ul><li><strong>In words:</strong> X is the opposite of A AND B.</li><li><strong>With numbers:</strong> A is 1 and B is 0. First, 1 AND 0 is 0. Then NOT 0 is 1. So X = 1.</li></ul>", circuit=plain("NOT (A AND B)", work=["A AND B"])),
    learn("The parts of the expression", "<p>This expression has two gates. The brackets tell you which gate works first.</p>"
          "<ul><li><strong>First gate:</strong> A AND B, in the brackets. We call its output P.</li><li><strong>Second gate:</strong> NOT. It works on P, not on A or B alone.</li></ul>"
          "<p>If you move the brackets, you get a different circuit. Try A = 1 and B = 0:</p>"
          "<ul><li><code>NOT (A AND B)</code><br>1 AND 0 is 0. NOT 0 is <strong>1</strong>.</li><li><code>(NOT A) AND B</code><br>NOT 1 is 0. 0 AND 0 is <strong>0</strong>.</li></ul>",
          image=img("expression-parts-not-and", "parts-two"), cheat=[{"code": "( )", "say": "Do the brackets first"}]),
    learn("Write its truth table", "<ol><li><strong>Write the headings:</strong> A, B, P, X. P is the output of the AND gate.</li><li><strong>Write the inputs:</strong> 00, 01, 10, 11.</li>"
          "<li><strong>Fill in P.</strong> Work out A AND B in each row.</li><li><strong>Fill in X.</strong> Invert P in each row.</li></ol><!--circuit--><p>Read row 3: \u201cWhen A is 1 and B is 0, X is 1.\u201d</p>",
          circuit=only_table("NOT (A AND B)", work=["A AND B"]), cheat=[{"code": "P", "say": "A working column: the output of a gate in the middle"}]),
    learn("Worked example: show your working", "<p><strong>Exam-style question (2 marks):</strong> X = NOT (A OR B). A is 0 and B is 1. Work out X. Show your working.</p>"
          "<ol><li><strong>Do the brackets first.</strong> 0 OR 1 is 1. Write P = 1. (1 mark)</li><li><strong>Invert P.</strong> NOT 1 is 0. Write X = 0. (1 mark)</li></ol><p><strong>Answer:</strong> P = 1, X = 0.</p>"
          "<p>Always write the middle step. You can get a mark for it, even if X is wrong.</p>"),
    learn("Try the switches", "<p>Tap <strong>A</strong> and <strong>B</strong>. Compare columns P and X. They are always opposite.</p><p>Find the only row where the lamp is off.</p>", circuit=live("NOT (A AND B)", work=["A AND B"])),
    quiz("A gate symbol has a small circle at its output. What does it mean?", ["The output is inverted", "The output is always 0", "The gate has only one input", "The gate is switched off"], 1,
         "The small circle inverts the output. A 1 becomes 0, and a 0 becomes 1."),
    quiz("A is 0 and B is 0. What is X?", ["1", "0", "2", "00"], 2, "0 OR 0 is 0. Then NOT inverts it, so X is 1.", title="Predict, then switch on", circuit=predict("NOT (A OR B)", A=0, B=0)),
    fill("Tap the words to finish each line.", ["To [[invert]] is to change to the opposite.", "NOT 0 is [[1]].", "A small [[circle]] inverts the output.", "X = NOT ([[A AND B]])"], ["square", "0", "NOT"],
         "Invert means: change to the opposite. NOT does it, and so does a small circle."),
    learn("Worked example: from circuit to expression", "<p>Start at the inputs. Write one gate at a time.</p>"
          "<ol><li><strong>Write gate 1.</strong> A and B go into an AND gate. Write A AND B.</li><li><strong>Put it in brackets.</strong> Its output goes into another gate, so keep it together: (A AND B).</li>"
          "<li><strong>Write gate 2.</strong> NOT has one input, so it goes in front: NOT (A AND B).</li><li><strong>Write the output:</strong><br><code>X = NOT (A AND B)</code></li></ol>",
          image=img("circuit-to-expression", "to-expression"), cheat=[{"code": "Circuit to expression", "say": "Start at the inputs. Put each finished gate in brackets"}]),
    write_expr("Write the expression for this circuit. Write the first gate in brackets. Then put the second gate in front.", "NOT (A OR B)", "The first gate has a curved back, so it is OR: (A OR B). The second gate is NOT. So X = NOT (A OR B).", circuit=plain("NOT (A OR B)", unnamed=True)),
    table("Fill in P and X for X = NOT (A OR B).", "NOT (A OR B)", "P is A OR B: 0, 1, 1, 1. X is the opposite of P: 1, 0, 0, 0.", work=["A OR B"]),
    learn("Worked example: from expression to circuit", "<p>Build the circuit for this expression:<br><code>X = A AND (NOT B)</code></p>"
          "<ol><li><strong>Count the gates.</strong> There are two words for gates: NOT and AND. So you need two gates.</li><li><strong>Do the brackets first.</strong> Add a NOT gate. Join B to it.</li>"
          "<li><strong>Add the last gate.</strong> It is AND. Join A to one input. Join the NOT gate to the other input.</li><li><strong>Join the last gate to X.</strong></li></ol>"
          "<p>Check one row. When A is 1 and B is 0, NOT B is 1. Then 1 AND 1 is 1, so X is 1.</p>",
          image=img("expression-to-circuit", "to-circuit"), cheat=[{"code": "Expression to circuit", "say": "Build the brackets first. Join the last gate to X"}]),
    build("Build it: two gates", "<p>Build the circuit for this expression:<br><code>X = NOT (A OR B)</code></p><ol><li>Which gate is in the brackets? Add it, and join A and B to it.</li><li>Add the other gate. Join the first gate to it.</li><li>Join the last gate to X.</li></ol>",
          "NOT (A OR B)", "The brackets hold OR, so OR is the first gate. NOT is the last gate.", gates=("AND", "OR", "NOT"), most=2,
          steps=["1. Tap OR to add an OR gate.", "2. Join A and B to the OR gate.", "3. Tap NOT to add a NOT gate. Join the OR gate to it.", "4. Join the NOT gate to X."]),
    build("Find the mistake: Glitch was here", glitch("I took the NOT gate. Nobody will notice!") + "<p>This circuit must do <strong>X = NOT (A AND B)</strong>. But every row is wrong!</p>"
          "<ol><li>Read the expression. Which gate is missing?</li><li>Add that gate.</li><li>Join it between the AND gate and X.</li></ol>",
          "NOT (A AND B)", "Every output is the opposite of what it should be. Which gate inverts a signal?", gates=("AND", "OR", "NOT"), start="A AND B", most=2,
          steps=["1. Tap NOT to add a NOT gate.", "2. Join the AND gate to the NOT gate.", "3. Join the NOT gate to X. The old wire goes away."]),
    build("Your turn: the drone", "<p>A drone takes off when its battery is charged <strong>and</strong> it has a GPS signal.</p>" + DRONE + "<p>Build the circuit. Then tap the switches and fly!</p>",
          "B AND G", "Both things must be true. Which gate needs both inputs to be 1?", gates=("AND", "OR", "NOT"), scene="drone"),
    remember(1, "You are ready for three new gates.")]},

 {"id": "the-nand-gate", "title": "The NAND Gate", "summary": "Meet the gate that does the opposite of AND, and write its expression and truth table.", "steps": [
    learn("Is there a space?", "<p>A small car park has two spaces. A sign at the gate says SPACE.</p><p>The sign is on <strong>unless both</strong> spaces are full. So it goes off in only one case.</p><p>A NAND gate works like this.</p><!--term-->",
          terms=[T2["NAND gate"]], image=img("nand-car-park", "car-park")),
    learn("The symbol", "<p>NAND is short for <strong>NOT AND</strong>.</p><p>The symbol is the AND shape with a small circle. The circle inverts the output.</p><p>So one NAND gate does the job of two gates: AND, then NOT.</p>",
          image=img("nand-symbol", "nand-symbol"), cheat=[{"code": "NAND symbol", "say": "The AND shape with a small circle"}]),
    learn("The expression", "<p>The gate word goes between the two inputs:<br><code>X = A NAND B</code></p>"
          "<ul><li><strong>Say it:</strong> \u201cX is A NAND B\u201d.</li><li><strong>In words:</strong> X is 0 only when A and B are both 1.</li><li><strong>With numbers:</strong> A is 1 and B is 0. So X = 1 NAND 0. First, 1 AND 0 is 0. Invert it, and X = 1.</li></ul>",
          image=img("expression-parts-nand", "parts-nand"), cheat=[{"code": "X = A NAND B", "say": "0 only when both inputs are 1"}]),
    learn("Write the truth table", "<p>Work out AND first. Then invert it.</p>"
          "<ol><li><strong>Write the headings:</strong> A, B, P, X.</li><li><strong>Write the inputs:</strong> 00, 01, 10, 11.</li><li><strong>Fill in P.</strong> P is A AND B.</li><li><strong>Fill in X.</strong> X is the opposite of P.</li></ol>"
          "<p>Column P is only a helper. When you know the rule, you can leave it out.</p>", image=img("write-a-table-nand", "write-nand")),
    learn("Read the truth table", "<!--circuit--><p>X is 0 in only <strong>one</strong> row: the last one. It says: \u201cWhen A is 1 and B is 1, X is 0.\u201d</p>"
          "<p>Now read row 3: \u201cWhen A is 1 and B is 0, X is 1.\u201d</p><p>Read down column X: 1, 1, 1, 0. For AND it is 0, 0, 0, 1. Every row is the opposite.</p>", circuit=plain("A NAND B", table=True), cheat=[{"code": "1, 1, 1, 0", "say": "Column X for NAND"}]),
    learn("Worked example: explain the output", "<p><strong>Exam-style question (2 marks):</strong> A NAND gate has the inputs A = 0 and B = 1. State the output. Give a reason.</p>"
          "<ol><li><strong>Say the rule.</strong> NAND gives 0 only when both inputs are 1.</li><li><strong>Check the inputs.</strong> A is 0. So they are not both 1.</li><li><strong>Write the output.</strong> X = 1.</li></ol>"
          "<p><strong>Answer:</strong> The output is 1 (1 mark), because the inputs are not both 1 (1 mark).</p>"),
    learn("Try the switches", "<p>Tap <strong>A</strong> and <strong>B</strong>. The lamp is on most of the time.</p><p>Find the one row that turns it off.</p>", circuit=live("A NAND B")),
    quiz("When does a NAND gate give 0?", ["Only when both inputs are 1", "Only when both inputs are 0", "When the inputs are different", "When one input is 0"], 3, "NAND is the opposite of AND. AND gives 1 for 11, so NAND gives 0 there."),
    quiz("A is 1 and B is 1. What is X?", ["0", "1", "2", "11"], 0, "1 AND 1 is 1. The small circle inverts it, so X is 0.", title="Predict, then switch on", circuit=predict("A NAND B", A=1, B=1)),
    fill("Tap the words to finish each line.", ["NAND is AND, then [[NOT]].", "X = A [[NAND]] B", "0 NAND 0 = [[1]]", "1 NAND 1 = [[0]]"], ["OR", "2", "AND"], "NAND inverts the output of AND. It gives 0 only when both inputs are 1."),
    write_expr("Write the expression for this circuit. The gate has no name, so look for the small circle.", "H NAND K", "A flat back and a small circle mean NAND. The inputs are H and K. So X = H NAND K.", circuit=plain("H NAND K", unnamed=True)),
    table("Fill in the truth table for X = A NAND B.", "A NAND B", "The first three rows give 1. Only the last row, 11, gives 0."),
    build("Find the mistake: a missing circle", glitch("That small circle looked tasty. So I ate it.") + "<p>This circuit must do <strong>X = A NAND B</strong>. But its small circle is gone.</p>"
          "<ol><li>Read the name on the gate. Which gate is it now?</li><li>Tap the gate. Tap <strong>Delete</strong>.</li><li>Add the right gate and join the wires.</li></ol>",
          "A NAND B", "The AND shape with a small circle is NAND.", gates=FOUR, start="A AND B",
          steps=["1. Tap the AND gate, then tap Delete.", "2. Tap NAND to add a NAND gate.", "3. Join A and B to the NAND gate.", "4. Join the NAND gate to X."]),
    build("Your turn: the submarine", "<p>A submarine has two hatches. The \u201cDo not dive\u201d light is on <strong>unless both</strong> hatches are closed.</p>" + SUB + "<p>Build the circuit with one gate. Then close the hatches and dive!</p>",
          "F NAND R", "The light goes off in only one row: when F and R are both 1. Which gate does that?", gates=FOUR, scene="submarine"),
    remember(2, "You can use a NAND gate, and you can write its table.")]},

 {"id": "the-nor-gate", "title": "The NOR Gate", "summary": "Meet the gate that does the opposite of OR, and tell it apart from NAND.", "steps": [
    learn("Can the bus leave?", "<p>A bus has a front door and a back door.</p><p>It can leave only when the front door is not open <strong>and</strong> the back door is not open. One open door is enough to stop it.</p><p>A NOR gate works like this.</p><!--term-->",
          terms=[T2["NOR gate"]], image=img("nor-bus", "bus")),
    learn("The symbol", "<p>NOR is short for <strong>NOT OR</strong>.</p><p>The symbol is the OR shape with a small circle. The circle inverts the output.</p><p>So one NOR gate does the job of two gates: OR, then NOT.</p>",
          image=img("nor-symbol", "nor-symbol"), cheat=[{"code": "NOR symbol", "say": "The OR shape with a small circle"}]),
    learn("The expression", "<p>The gate word goes between the two inputs:<br><code>X = A NOR B</code></p>"
          "<ul><li><strong>Say it:</strong> \u201cX is A NOR B\u201d.</li><li><strong>In words:</strong> X is 1 only when A and B are both 0.</li><li><strong>With numbers:</strong> A is 1 and B is 0. So X = 1 NOR 0. First, 1 OR 0 is 1. Invert it, and X = 0.</li></ul>",
          image=img("expression-parts-nor", "parts-nor"), cheat=[{"code": "X = A NOR B", "say": "1 only when both inputs are 0"}]),
    learn("Write the truth table", "<p>Work out OR first. Then invert it.</p>"
          "<ol><li><strong>Write the headings:</strong> A, B, P, X.</li><li><strong>Write the inputs:</strong> 00, 01, 10, 11.</li><li><strong>Fill in P.</strong> P is A OR B.</li><li><strong>Fill in X.</strong> X is the opposite of P.</li></ol>",
          image=img("write-a-table-nor", "write-nor")),
    learn("Read the truth table", "<!--circuit--><p>X is 1 in only <strong>one</strong> row: the first one. It says: \u201cWhen A is 0 and B is 0, X is 1.\u201d</p>"
          "<p>Now read row 3: \u201cWhen A is 1 and B is 0, X is 0.\u201d</p><p>Read down column X: 1, 0, 0, 0. For OR it is 0, 1, 1, 1. Every row is the opposite.</p>", circuit=plain("A NOR B", table=True), cheat=[{"code": "1, 0, 0, 0", "say": "Column X for NOR"}]),
    learn("NAND or NOR?", "<p>The names sound the same. The tables are not the same.</p>"
          + rows_table(("Gate", "Column X", "What to look for"), ("NAND", "1, 1, 1, 0", "One 0, in the last row"), ("NOR", "1, 0, 0, 0", "One 1, in the first row"))
          + "<p>They agree when both inputs are the same. They are different in two rows: <strong>01</strong> and <strong>10</strong>.</p>"),
    learn("Worked example: explain the output", "<p><strong>Exam-style question (2 marks):</strong> A NOR gate has the inputs A = 0 and B = 1. State the output. Give a reason.</p>"
          "<ol><li><strong>Say the rule.</strong> NOR gives 1 only when both inputs are 0.</li><li><strong>Check the inputs.</strong> B is 1. So they are not both 0.</li><li><strong>Write the output.</strong> X = 0.</li></ol>"
          "<p><strong>Answer:</strong> The output is 0 (1 mark), because one of the inputs is 1 (1 mark).</p>"),
    learn("Try the switches", "<p>Leave both switches off. The lamp is on!</p><p>Now tap <strong>A</strong> or <strong>B</strong>. One switch is enough to turn the lamp off.</p>", circuit=live("A NOR B")),
    quiz("When does a NOR gate give 1?", ["Only when both inputs are 0", "Only when both inputs are 1", "When the inputs are different", "When one input is 1"], 1, "NOR is the opposite of OR. OR gives 0 for 00, so NOR gives 1 there."),
    quiz("A is 0 and B is 1. What is X?", ["0", "1", "2", "01"], 2, "0 OR 1 is 1. The small circle inverts it, so X is 0.", title="Predict, then switch on", circuit=predict("A NOR B", A=0, B=1)),
    fill("Tap the words to finish each line.", ["NOR is [[OR]], then NOT.", "X = A [[NOR]] B", "0 NOR 0 = [[1]]", "1 NOR 1 = [[0]]"], ["AND", "2", "XOR"], "NOR inverts the output of OR. It gives 1 only when both inputs are 0."),
    write_expr("A \u201cRoom free\u201d sign is on when there is no guest and no cleaner in the room. C = 1 when a cleaner is there. G = 1 when a guest is there. Use one gate. Write the expression.", "C NOR G",
               "X is 1 only when C and G are both 0. That is the NOR rule. So X = C NOR G."),
    table("Fill in the truth table for X = A NOR B.", "A NOR B", "Only the first row, 00, gives 1. Every row with a 1 in it gives 0."),
    build("Find the mistake: the wrong name", glitch("NAND, NOR... they sound the same to me!") + "<p>This circuit must do <strong>X = A NOR B</strong>. But the lamp is on too often.</p>"
          "<ol><li>Tap the switches. Find a row that is wrong.</li><li>Tap the gate. Tap <strong>Delete</strong>.</li><li>Add the right gate and join the wires.</li></ol>",
          "A NOR B", "Turn on only one switch. A NOR gate gives 0 there.", gates=FIVE, start="A NAND B",
          steps=["1. Tap the NAND gate, then tap Delete.", "2. Tap NOR to add a NOR gate.", "3. Join A and B to the NOR gate.", "4. Join the NOR gate to X."]),
    build("Your turn: the sleeping dragon", "<p>A dragon sleeps only when there is <strong>no</strong> light and <strong>no</strong> noise.</p>" + DRAGON + "<p>Build the circuit with one gate. Then test every row, very quietly.</p>",
          "L NOR N", "The dragon sleeps in only one row: when L and N are both 0. Which gate does that?", gates=FIVE, scene="dragon"),
    remember(3, "You can use a NOR gate, and you did not wake the dragon.")]},

 {"id": "the-xor-gate", "title": "The XOR Gate", "summary": "Meet the gate that looks for a difference, and replace four gates with one.", "steps": [
    learn("Four gates become one", "<p>Think about a light on the stairs. It has a switch at the bottom and a switch at the top.</p><p>The light is on when the two switches are <strong>different</strong>.</p>"
          "<p>In Logic Gates Basic this needed four gates. An XOR gate does it alone.</p><!--term-->", terms=[T2["XOR gate"]], image=img("four-gates-or-one", "one-gate")),
    learn("The symbol", "<p>XOR is said \u201cex-or\u201d.</p><p>The symbol is the OR shape with an <strong>extra curved line</strong> at the back.</p><p>There is no small circle, so nothing is inverted.</p>",
          image=img("xor-symbol", "xor-symbol"), cheat=[{"code": "XOR symbol", "say": "The OR shape with an extra curved line at the back"}]),
    learn("The expression", "<p>The gate word goes between the two inputs:<br><code>X = A XOR B</code></p>"
          "<ul><li><strong>Say it:</strong> \u201cX is A XOR B\u201d.</li><li><strong>In words:</strong> X is 1 only when A and B are different.</li><li><strong>With numbers:</strong> A is 1 and B is 0. So X = 1 XOR 0. They are different, so X = 1.</li></ul>",
          image=img("expression-parts-xor", "parts-xor"), cheat=[{"code": "X = A XOR B", "say": "1 only when the inputs are different"}]),
    learn("Write the truth table", "<p>You need no working column. Ask one question in each row: are the inputs different?</p>"
          "<ol><li><strong>Write the headings:</strong> A, B, X.</li><li><strong>Write the inputs:</strong> 00, 01, 10, 11.</li><li><strong>Fill in X.</strong> Write 1 for different. Write 0 for the same.</li></ol>",
          image=img("write-a-table-xor", "write-xor")),
    learn("Read the truth table", "<!--circuit--><p>X is 1 in the two middle rows. Row 3 says: \u201cWhen A is 1 and B is 0, X is 1.\u201d</p>"
          "<p>Row 4 says: \u201cWhen A is 1 and B is 1, X is <strong>0</strong>.\u201d Both inputs are on, but they are the same.</p>", circuit=plain("A XOR B", table=True), cheat=[{"code": "0, 1, 1, 0", "say": "Column X for XOR"}]),
    learn("Worked example: finish the table", "<p><strong>Exam-style question (2 marks):</strong> Complete column X for X = A XOR B.</p>"
          + rows_table(("A, B", "Same or different?", "X"), ("0, 0", "Same", "0"), ("0, 1", "Different", "1"), ("1, 0", "Different", "1"), ("1, 1", "Same", "0"))
          + "<ol><li><strong>Compare A and B</strong> in each row.</li><li><strong>Write 1</strong> if they are different. Write 0 if they are the same.</li></ol><p><strong>Marks:</strong> 1 mark for rows 1 and 2, and 1 mark for rows 3 and 4.</p>"),
    learn("Try the switches", "<p>Turn the lamp on with <strong>A</strong>. Now turn it off with <strong>B</strong>.</p><p>Every tap changes the lamp. That is why this gate is so good for lights on stairs.</p>", circuit=live("A XOR B")),
    quiz("When does an XOR gate give 1?", ["Only when the inputs are different", "Only when the inputs are the same", "Only when both inputs are 1", "When one input is 1, or both are"], 3, "XOR looks for a difference. 01 and 10 are different, so they give 1."),
    quiz("A is 1 and B is 1. What is X?", ["0", "1", "2", "11"], 1, "Both inputs are 1, so they are the same. XOR gives 0.", title="Predict, then switch on", circuit=predict("A XOR B", A=1, B=1)),
    fill("Tap the words to finish each line.", ["X = A [[XOR]] B", "XOR gives 1 when the inputs are [[different]].", "0 XOR 1 = [[1]]", "1 XOR 1 = [[0]]"], ["OR", "the same", "2"], "Ask: are the inputs different? Yes gives 1, and no gives 0."),
    write_expr("Two friends each choose heads or tails. A lamp is on when they choose differently. J = 1 when Jo chooses heads. K = 1 when Kai chooses heads. Write the expression.", "J XOR K", "The lamp looks for a difference. That is the XOR rule. So X = J XOR K."),
    table("Fill in the truth table for X = A XOR B.", "A XOR B", "Rows 01 and 10 are different, so X is 1. Rows 00 and 11 are the same, so X is 0."),
    build("Find the mistake: same or different?", glitch("Same? Different? I mixed them up!") + "<p>This circuit must do <strong>X = A XOR B</strong>. But every row is wrong!</p>"
          "<ol><li>Leave both switches off. The lamp should be off.</li><li>Which gate inverts every output? Tap it, then tap <strong>Delete</strong>.</li><li>Join the wire again.</li></ol>",
          "A XOR B", "The NOT gate changes every output to its opposite. XOR does not need it.", start="NOT (A XOR B)",
          steps=["1. Tap the NOT gate, then tap Delete.", "2. Join the XOR gate to X."]),
    build("Your turn: tug of war", "<p>Two teams pull a rope. They are equally strong. The rope moves when <strong>only one</strong> team pulls.</p>" + TUG + "<p>Build the circuit with one gate. Then test every row.</p>",
          "L XOR R", "When both teams pull, the rope does not move. When nobody pulls, it does not move. So L and R must be different.", scene="tug"),
    remember(4, "You can use an XOR gate. It does the work of four gates.")]},

 {"id": "xor-and-or", "title": "XOR and OR Side by Side", "summary": "Find the only row where XOR and OR are different, and choose the right one for a story.", "steps": [
    learn("Two kinds of \u201cor\u201d", "<p>In a cafe you hear two questions.</p><ul><li><strong>\u201cMilk or sugar?\u201d</strong> You can have both. This is OR.</li><li><strong>\u201cTea or coffee?\u201d</strong> You choose one, but not both. This is XOR.</li></ul><!--term-->",
          terms=[T2["Exclusive"]], image=img("tea-or-coffee", "drinks")),
    learn("Fill in both tables, row by row", "<p>Write the inputs first: 00, 01, 10, 11. Then ask one question for each gate.</p>"
          + OR_XOR + "<p>Row 4 is the important one. There is a 1, so OR gives 1. But 1 and 1 are the same, so XOR gives 0.</p>", cheat=[{"code": "OR", "say": "Ask: is there a 1?"}, {"code": "XOR", "say": "Ask: are the inputs different?"}]),
    learn("Only one row is different", "<p>Compare the two tables, row by row.</p><p>Rows 00, 01 and 10 are the same. Only the last row is different.</p><ul><li>1 OR 1 = <strong>1</strong></li><li>1 XOR 1 = <strong>0</strong></li></ul>",
          image=img("or-and-xor-tables", "or-xor"), cheat=[{"code": "Row 11", "say": "OR gives 1, XOR gives 0"}]),
    learn("Which gate does the story need?", "<p>Look for small words that tell you about \u201cboth\u201d.</p>"
          + rows_table(("Words in the story", "Gate"), ("A or B, or both", "OR"), ("at least one", "OR"), ("A or B, but not both", "XOR"), ("only one of them", "XOR"), ("they are different", "XOR"))
          + "<p>Sometimes a story says only \u201cor\u201d, with nothing about \u201cboth\u201d. Then use OR.</p>", cheat=[{"code": "but not both", "say": "Use XOR"}, {"code": "or both", "say": "Use OR"}]),
    learn("Read and write the expressions", "<p>The two expressions look almost the same.</p>"
          "<ul><li><code>X = A OR B</code><br>X is 1 when A is 1, when B is 1, or both.</li><li><code>X = A XOR B</code><br>X is 1 when A is 1 or B is 1, but not both.</li></ul>"
          "<p>To see the difference, put 1 in place of both letters. 1 OR 1 is 1. 1 XOR 1 is 0.</p>"),
    learn("Worked example: from a story", "<p><strong>Exam-style question (2 marks):</strong> A game starts when button P or button T is pressed, but not both. Write the logic expression.</p>"
          "<ol><li><strong>Find the inputs.</strong> P = 1 when button P is pressed. T = 1 when button T is pressed.</li><li><strong>Find the key words.</strong> \u201cBut not both\u201d means XOR.</li><li><strong>Write it in order:</strong> output, equals, input, gate, input.</li></ol>"
          "<p><strong>Answer:</strong> <code>X = P XOR T</code></p><p>1 mark for the right gate, and 1 mark for the right inputs.</p>"),
    learn("Test the last row", "<p>This is <strong>X = A XOR B</strong>. Turn on <strong>A</strong>. The lamp is on, just like OR.</p><p>Now turn on <strong>B</strong> too. An OR gate would stay on. What does XOR do?</p>", circuit=live("A XOR B")),
    quiz("Which row gives different outputs for OR and XOR?", ["11", "00", "01", "10"], 0, "When both inputs are 1, OR gives 1 and XOR gives 0. The other three rows are the same."),
    quiz("A is 1 and B is 1. What is X?", ["1", "0", "2", "11"], 3, "Read the name on the gate. This is OR, and OR gives 1 when both inputs are 1.", title="Predict, then switch on", circuit=predict("A OR B", A=1, B=1)),
    quiz("A prize is \u201ca book or a pen, but not both\u201d. Which gate is this?", ["XOR", "OR", "AND", "NAND"], 1, "\u201cBut not both\u201d means one or the other. This is exclusive, so it is XOR."),
    fill("Tap the words to finish each line.", ["XOR is short for [[exclusive]] OR.", "1 OR 1 = [[1]]", "1 XOR 1 = [[0]]", "\u201cor both\u201d means [[OR]]."], ["extra", "XOR", "2"], "OR lets both inputs be 1. XOR does not."),
    write_expr("A path light comes on when sensor A or sensor B sees someone, or both. Write the expression.", "A OR B", "The story says \u201cor both\u201d. So it is OR, not XOR."),
    write_expr("Write the expression for this circuit. Look at the back of the gate with care.", "D XOR S", "There is an extra curved line at the back. So this is XOR, and X = D XOR S.", circuit=plain("D XOR S", unnamed=True)),
    table("Fill in the truth table for X = C XOR M. Take care with the last row.", "C XOR M", "In the last row both inputs are 1. They are the same, so XOR gives 0."),
    build("Find the mistake: one wrong row", glitch("Only one row is wrong. You will never find it!") + "<p>This circuit must do <strong>X = A XOR B</strong>. Three rows are right, and one row is wrong.</p>"
          "<ol><li>Test all four rows. Which one is wrong?</li><li>Tap the gate. Tap <strong>Delete</strong>.</li><li>Add the right gate and join the wires.</li></ol>",
          "A XOR B", "Turn on both switches. XOR should give 0 there.", start="A OR B",
          steps=["1. Tap the OR gate, then tap Delete.", "2. Tap XOR to add an XOR gate.", "3. Join A and B to the XOR gate.", "4. Join the XOR gate to X."]),
    build("Your turn: the ice cream machine", "<p>A machine makes chocolate <strong>or</strong> mint ice cream, <strong>but not both</strong>. If you press both buttons, you get nothing.</p>" + ICE + "<p>Build the circuit with one gate. Then get your ice cream!</p>",
          "C XOR M", "Look for the words \u201cbut not both\u201d.", scene="icecream"),
    remember(5, "You can choose between OR and XOR. Look for the word \u201cboth\u201d.")]},

 {"id": "name-the-gate", "title": "Name the Gate", "summary": "Name all six gates from a symbol, a truth table or a description.", "steps": [
    learn("Six symbols", "<p>In an exam, the symbols have no names on them. You must know all six shapes.</p><p>Look for pairs. NAND is AND with a circle. NOR is OR with a circle.</p>", image=img("six-gate-symbols", "six"),
          cheat=[{"code": "Flat back", "say": "AND, or NAND with a circle"}, {"code": "Curved back", "say": "OR, or NOR with a circle"}, {"code": "Extra line", "say": "XOR"}, {"code": "Triangle", "say": "NOT"}]),
    learn("Name a symbol in two steps", "<ol><li><strong>Look at the back.</strong> Is it flat, curved, or a triangle? Is there an extra line?</li><li><strong>Look at the output.</strong> Is there a small circle?</li></ol>", image=img("name-a-symbol", "name-steps")),
    learn("Six rules, six tables", "<p>Each gate has its own rule and its own column X.</p>"
          + rows_table(("Gate", "Rule", "Column X"), ("AND", "1 only when both inputs are 1", "0001"), ("OR", "1 when one input is 1, or both are", "0111"), ("NAND", "0 only when both inputs are 1", "1110"),
                       ("NOR", "1 only when both inputs are 0", "1000"), ("XOR", "1 only when the inputs are different", "0110"), ("NOT", "The opposite of its one input", "10"))
          + "<p>Column X is written from top to bottom, for the rows 00, 01, 10, 11. For example, NOR gives 1 in the first row only.</p>",
          cheat=[{"code": "0001, 0111", "say": "Column X for AND, OR"}, {"code": "1110, 1000", "say": "Column X for NAND, NOR"}, {"code": "0110", "say": "Column X for XOR"}]),
    learn("Worked example: name the gate from its table", "<p><strong>Exam-style question (1 mark):</strong> Which gate has this truth table?</p><!--circuit-->"
          "<ol><li><strong>Count the inputs.</strong> There are two, so it is not NOT.</li><li><strong>Look at row 00.</strong> X is 1. So the gate has a small circle: NAND or NOR.</li><li><strong>Look at row 01.</strong> X is 0. NAND gives 1 there, so it is not NAND.</li></ol>"
          "<p><strong>Answer:</strong> NOR.</p>", circuit=only_table("A NOR B")),
    learn("From a gate to its expression", "<p>When you know the name, you can write the expression.</p><!--circuit-->"
          "<ol><li><strong>Write the output:</strong> <code>X =</code></li><li><strong>Name the symbol.</strong> A flat back and a small circle mean NAND.</li><li><strong>Put the name between the inputs:</strong><br><code>X = K NAND T</code></li></ol>"
          "<p>Check it with one row. When K is 1 and T is 1, X is 0. That is right for NAND.</p>", circuit=plain("K NAND T", unnamed=True)),
    learn("Try a gate with no name", "<p>This gate has no name. Name it from its shape first.</p><p>Then tap the switches to check. Is the lamp on only when the inputs are different?</p>", circuit=live("A XOR B", unnamed=True)),
    quiz("Which gate is this?", ["NOR", "NAND", "OR", "XOR"], 2, "The back is curved, and there is a small circle at the output. This is NOR.", title="Name the symbol", circuit=plain("A NOR B", unnamed=True)),
    quiz("Which gate is this?", ["XOR", "OR", "NOR", "AND"], 0, "There is an extra curved line at the back. Only XOR has it.", title="Name the symbol", circuit=plain("A XOR B", unnamed=True)),
    quiz("Which gate has this truth table?", ["NAND", "AND", "NOR", "XOR"], 3, "X is 0 in only one row, 11. That is the NAND rule.", title="Name the table", circuit=only_table("A NAND B")),
    quiz("\u201cIts output is 1 only when both inputs are 1.\u201d Which gate is this?", ["AND", "NAND", "OR", "XOR"], 1, "Both inputs must be 1. That is the AND rule.", title="Name the description"),
    fill("Match each symbol with its gate.", ["Flat back, small circle: [[NAND]]", "Curved back, small circle: [[NOR]]", "Curved back, extra line: [[XOR]]", "Triangle, small circle: [[NOT]]"], ["AND", "OR"], "Look at the back first. Then look for a small circle."),
    write_expr("Write the expression for this circuit. Name the gate from its symbol.", "A NOR B", "A curved back and a small circle mean NOR. So X = A NOR B.", circuit=plain("A NOR B", unnamed=True)),
    table("Read the symbol. Then fill in its truth table.", "A NAND B", "A flat back and a small circle mean NAND. Only the last row gives 0.", circuit=plain("A NAND B", unnamed=True)),
    build("Find the mistake: match the table", glitch("I swapped the gates while you were reading!") + "<p>This circuit must match the truth table. At the moment it does not.</p><ol><li>Read column X. Which gate gives 1, 1, 1, 0?</li><li>Tap the wrong gate. Tap <strong>Delete</strong>.</li><li>Add the right gate and join the wires.</li></ol>",
          "A NAND B", "Column X has only one 0, in the last row.", start="A NOR B", circuit=only_table("A NAND B"),
          steps=["1. The table is for NAND. Tap the NOR gate, then tap Delete.", "2. Tap NAND to add a NAND gate.", "3. Join A and B to the NAND gate.", "4. Join the NAND gate to X."]),
    build("Your turn: the night museum", "<p>A museum closes for the night. The doors lock only when the east room and the west room are <strong>both empty</strong>.</p>" + MUSEUM + "<p>All six gates are on the buttons. Choose the right one.</p>",
          "E NOR W", "Empty means 0. The doors lock in only one row: 00.", scene="museum"),
    remember(6, "You can name all six gates. The museum is safe.")]},

 {"id": "gate-detective", "title": "Quiz and Project: Gate Detective", "summary": "Answer ten questions, then test six hidden gates, name each one and set a trap for Glitch.", "steps": [
    quiz("Which gate gives 0 only when both inputs are 1?", ["NAND", "AND", "NOR", "XOR"], 1, "NAND is the opposite of AND. It gives 0 only for 11.", title="Question 1 of 10"),
    quiz("What does the small circle on a gate do?", ["It inverts the output", "It joins two wires", "It adds an extra input", "It turns the gate off"], 3, "The small circle changes 1 to 0, and 0 to 1.", title="Question 2 of 10"),
    quiz("Which gate is this?", ["NAND", "NOR", "AND", "NOT"], 0, "It has the AND shape and a small circle. So it is NAND.", title="Question 3 of 10", circuit=plain("A NAND B", unnamed=True)),
    quiz("X = A XOR B. Which inputs make X = 1?", ["A = 1 and B = 0", "A = 1 and B = 1", "A = 0 and B = 0", "No inputs make X = 1"], 2, "XOR needs different inputs. 1 and 0 are different.", title="Question 4 of 10"),
    quiz("Which gate has this truth table?", ["NOR", "NAND", "OR", "XOR"], 1, "X is 1 in only one row, 00. That is the NOR rule.", title="Question 5 of 10", circuit=only_table("A NOR B")),
    true_false("OR and XOR give the same output when both inputs are 1.", False, "1 OR 1 is 1, but 1 XOR 1 is 0. This is the only row that is different.", title="Question 6 of 10"),
    quiz("What is 1 NOR 0?", ["0", "1", "10", "2"], 3, "1 OR 0 is 1. Invert it, and you get 0.", title="Question 7 of 10"),
    quiz("Two lamps should never be on together. An alarm rings when both are on. Which gate is this?", ["AND", "NAND", "NOR", "XOR"], 0, "The alarm gives 1 only when both inputs are 1. So it is AND.", title="Question 8 of 10"),
    {**fill("Tap the words to finish each line.", ["AND, then NOT is [[NAND]].", "OR, then NOT is [[NOR]].", "Different inputs give 1: [[XOR]]."], ["AND", "OR"], "NAND and NOR invert the output. XOR looks for a difference."), "title": "Question 9 of 10: fill in the blanks"},
    {**fill("Tap the words to finish the table for X = A NAND B.", ["A = 0, B = 0, X = [[1]]", "A = 0, B = 1, X = [[1]]", "A = 1, B = 0, X = [[1]]", "A = 1, B = 1, X = [[0]]"], ["0"], "Only the last row gives 0, because both inputs are 1."), "title": "Question 10 of 10: fill in the blanks"},
    learn("The case of the six boxes", "<p>Glitch has taken six gates. He has hidden each one in a box!</p><p>You cannot see inside. But you can tap the switches and watch the lamp.</p>"
          "<p>You are the gate detective. Test each box, and name its gate. Then set a trap for Glitch. You have nine jobs.</p>", image=img("six-hidden-gates", "boxes")),
    quiz("One box has only one switch, so it is easy. The other boxes have two. Which tests are enough to name their gates?", ["00, 01 and 11", "Only 11", "01 and 10", "Only 00"], 2,
         "Each gate gives a different answer. AND gives 001 and OR gives 011. NAND gives 110, NOR gives 100 and XOR gives 010.", title="Job 1 of 9: make a plan", project=True),
    box_job(2, 1, "NOT A", ["NOT", "Only a wire, with no gate", "AND", "OR"], 1, "There is one switch. The lamp always does the opposite. So the gate is NOT.", "This box has one switch. Tap it twice. Which gate is inside?"),
    box_job(3, 2, "A AND B", ["AND", "OR", "XOR", "NOR"], 3, "The tests 00, 01 and 11 give 0, 0, 1. The lamp needs both switches. So it is AND.", "Test 00, 01 and 11. Write down the lamp each time. Which gate is inside?"),
    box_job(4, 3, "A XOR B", ["XOR", "OR", "NAND", "AND"], 0, "The tests 00, 01 and 11 give 0, 1, 0. The lamp is on only when the switches are different. So it is XOR.", "Test 00, 01 and 11. Take care with 11. Which gate is inside?"),
    box_job(5, 4, "A NOR B", ["NOR", "NAND", "NOT", "OR"], 2, "The tests 00, 01 and 11 give 1, 0, 0. The lamp is on only when both switches are off. So it is NOR.", "The lamp is already on! Test 00, 01 and 11. Which gate is inside?"),
    box_job(6, 5, "A OR B", ["OR", "XOR", "AND", "NAND"], 1, "The tests 00, 01 and 11 give 0, 1, 1. One switch is enough, and both work too. So it is OR.", "Test 00, 01 and 11. Which gate is inside?"),
    box_job(7, 6, "A NAND B", ["NAND", "NOR", "AND", "XOR"], 3, "The tests 00, 01 and 11 give 1, 1, 0. The lamp goes off only when both switches are on. So it is NAND.", "This is the last box. Test 00, 01 and 11. Which gate is inside?"),
    write_expr("Now write the case file for box 6. It had a NAND gate with the inputs A and B. Write its expression.", "A NAND B", "The gate word goes between the two inputs. So X = A NAND B.", title="Job 8 of 9: the case file, part 1", project=True),
    table("Finish the case file. Fill in the truth table for box 6.", "A NAND B", "Your tests gave rows 1, 2 and 4. Row 3 is 1 NAND 0, which is 1.", title="Job 8 of 9: the case file, part 2", project=True),
    build("Job 9 of 9: set the trap", "<p>Glitch loves chocolate. Two bars sit on a trap. It must shut when he takes one bar, or both.</p>" + TRAP + "<p>So the trap stays open only when both bars are there. Build the circuit with one gate.</p>",
          "L NAND R", "X is 0 in only one row: when L and R are both 1. Which gate does that?", scene="trap", project=True),
    remember(7, "Case closed! You found six gates and caught Glitch.")]},
]

if __name__ == "__main__":
    save2(1, LESSONS)
