"""Builds content/logic-course-2/section-3.json (Logic Gates Advanced, Section 3 Threes: the Exam Skills). Run: python3 scripts/make_logic2_section3.py
Helpers and the lists T2, REM2 and ALT2 come from make_logic2_section1.py; this file adds to the lists (Remember boxes 31 to 38).
Diagrams: section_3a() in scripts/make_logic2_diagrams.py. Cards, stories and the project were approved by Mark
(claude/logic-gates-advanced-section3-proposal.md). Lessons 1 to 4 are PR 8a. Lessons 5 to 8, the notes and the worksheet are PR 8b.
RULE for circuits with two or more gates (Mark, 24 Dec 2026): before the task, show the parts of the expression and what the brackets do, a worked
example of circuit to expression, a worked example of expression to circuit, and the truth table column by column.
"As given": build(..., given=True) and write_expr(..., given=True) also ask for the same gates in the same places, as in the exam."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_logic2_section1 as first   # noqa: E402
import make_logic2_section2 as pairs   # noqa: E402,F401   (its lines are in ALT2 too)
from make_logic2_section1 import ALT2, REM2, T2, fill, glitch, img, key, learn, live, plain, predict, quiz, remember, rows_table, save2, table, true_false, values   # noqa: E402,F401

T2.update({
    "First gates": {"word": "First gates", "say": "Gates that are joined only to inputs. Work them out first.", "eg": "NAND and NOT in (A NAND B) XOR (NOT C)"},
    "Substitute": {"word": "Substitute", "say": "To put one thing in place of another. Here, P and Q take the place of the brackets.", "eg": "X = P XOR Q"},
    "As given": {"word": "As given", "say": "Draw every gate in the expression, in the same place. Do not make the circuit simpler.", "eg": "3 gates in the expression, 3 gates in the drawing"},
    "Junction": {"word": "Junction", "say": "A dot where one wire splits, so one signal goes to two gates.", "eg": "A goes to NOR and to XOR"},
})
REM2.update({
    31: ["Give each gate before X its own column.", "Fill in P, then Q, then X."],
    32: ["Work out the brackets first.", "X uses columns P and Q, not the letters inside the brackets."],
    33: ["Draw the circuit as given. Do not simplify it.", "Count the gates in the expression, then in your drawing."],
    34: ["Start with the gates that are joined only to inputs.", "Put brackets around each gate before you join it to the next."],
})


def four_alts(n, p, last, q):
    """The alt text of the four diagrams of X = (p) last (q). Their columns are worked out here."""
    expr = f"({p}) {last} ({q})"
    col = lambda e: ", ".join(str(first.basic.run(first.basic.tree(e), v)) for v, _ in values(expr))
    ALT2.update({
        f"s3-parts-{n}": f"The expression X = {expr} with a label for each part. Gate 1 is {p}, column P. Gate 2 is {q}, column Q. The last gate, {last}, is between the brackets. Below: X = P {last} Q.",
        f"s3-table-{n}": f"The truth table for X = {expr}, written one column at a time. First column P, {p}: {col(p)}. Then column Q, {q}: {col(q)}. Last, column X, P {last} Q: {col(expr)}.",
        f"s3-expr-{n}": f"A circuit with three gates, numbered 1 to 3. Below, three steps. Gate 1 is ({p}). Gate 2 is ({q}). Gate 3 is {last} and joins them, so X = {expr}.",
        f"s3-circuit-{n}": f"Two steps to draw the circuit for X = {expr}. Step 1: draw the gates in the brackets, {p} and {q}. Step 2: join both gates to the last gate, {last}, and join {last} to X.",
    })


four_alts(1, "A NAND B", "XOR", "NOT C")
four_alts(2, "A NOR B", "XOR", "NOT C")
four_alts(3, "A XOR B", "NAND", "NOT C")
four_alts(4, "A NOR B", "NAND", "A XOR C")
ALT2.update({
    "gate-columns": "A circuit with three gates. The NAND gate has the letter P at its output, and the NOT gate has the letter Q. Both go into an XOR gate, which gives X. Below, the headings of the truth table: A, B, C, P for NAND, Q for NOT and X for XOR.",
    "substitute": "The expression X = (A NOR B) XOR (NOT C). An arrow goes from the first brackets to P, and from the second brackets to Q. Below: X = P XOR Q. For column X, look at P and Q only.",
    "as-given": "Two circuits for X = (A XOR B) NAND (NOT C). The first has a tick. It has three gates: XOR, NOT and NAND. The second has a cross. It uses AND and then NOT in place of NAND, so it has four gates. Its output is the same, but it is not as given.",
    "junction": "A circuit where input A goes to a NOR gate and to an XOR gate. A red ring shows the junction, a dot where the wire splits. Below: a dot means that wires are joined. With no dot, the wires only cross.",
})


def build(*args, given=False, most=3, **more):
    """A circuit to build. given: it must have the gates of the answer, in the same places."""
    task = first.build(*args, most=most, **more)
    if given:
        task["checks"].append({"type": "given", "label": "Is drawn as given", "fail": "The gates are not the ones in the expression, or they are in a different place."})
    return task


def write_expr(ask, expr, explain, given=True, **more):
    """An expression to write from a circuit. It must match the circuit, gate by gate."""
    task = first.write_expr(ask, expr, explain, **more)
    if given:
        task["write"]["given"] = True
    return task


CHEF = "<p>What each letter means:</p>" + key("E = 1 when the eggs are in the bowl.", "M = 1 when the milk is in the bowl.", "S = 1 when the stove is on.", "X = 1 when the alarm rings.")
BATS = "<p>What each letter means:</p>" + key("D = 1 when the cave door is open.", "L = 1 when there is light.", "N = 1 when there is noise.", "X = 1 when the bats stay asleep.")
ROPE = key("L = 1 when the left bucket is full.", "R = 1 when the right bucket is full.", "S = 1 when the walker holds a stick.", "X = 1 when the walker stays on the rope.")
PIZZA = "<p>What each letter means:</p>" + key("C = 1 when there is cheese.", "H = 1 when there is ham.", "T = 1 when there is tuna.", "X = 1 when the machine bakes the pizza.")

LESSONS = [
 {"id": "table-from-a-circuit", "title": "Truth Table from a Circuit", "summary": "Read a circuit with three gates, give each gate its own column, and fill in all eight rows.", "steps": [
    learn("Three gates, three columns", "<p>In an exam you often get a circuit and an empty truth table. You must fill in column X.</p><p>Three gates are too many to do in your head. So give each gate its own column.</p><!--term-->"
          "<ul><li><strong>P</strong> is the output of the NAND gate.</li><li><strong>Q</strong> is the output of the NOT gate.</li><li><strong>X</strong> is the output of the XOR gate. It is the last gate.</li></ul>",
          terms=[T2["First gates"]], image=img("threes-gate-columns", "gate-columns"), cheat=[{"code": "P, Q, X", "say": "One column for each gate. X is the last gate"}]),
    learn("The parts of the expression", "<p>Here is the same circuit as an expression:<br><code>X = (A NAND B) XOR (NOT C)</code></p>"
          "<ul><li><strong>Gate 1:</strong> A NAND B, in the first brackets. Its output is P.</li><li><strong>Gate 2:</strong> NOT C, in the second brackets. Its output is Q.</li><li><strong>Last gate:</strong> XOR, between the brackets. Its inputs are P and Q.</li></ul>"
          "<p>If you move the brackets, you get a different circuit. Try A = 0, B = 0 and C = 0:</p>"
          "<ul><li><code>(A NAND B) XOR (NOT C)</code><br>P is 1 and Q is 1. 1 XOR 1 is <strong>0</strong>.</li><li><code>A NAND (B XOR (NOT C))</code><br>0 XOR 1 is 1. 0 NAND 1 is <strong>1</strong>.</li></ul>",
          image=img("threes-parts-nand-xor-not", "s3-parts-1")),
    learn("Fill in one column at a time", "<p>First write the inputs, from 000 to 111. Then finish one column before you start the next.</p>"
          "<ol><li><strong>Column P.</strong> Look at A and B. P is 0 only when both are 1.</li><li><strong>Column Q.</strong> Look at C only. Write its opposite.</li><li><strong>Column X.</strong> Look at P and Q. Are they different? Yes: write 1. No: write 0.</li></ol>"
          "<p>Read row 2: \u201cWhen A is 0, B is 0 and C is 1, P is 1, Q is 0 and X is 1.\u201d</p>", image=img("threes-table-nand-xor-not", "s3-table-1")),
    learn("Worked example: show your working", "<p><strong>Exam-style question (3 marks):</strong> A is 1, B is 1 and C is 0. Work out X for this circuit. Show your working.</p>"
          "<ol><li><strong>Do gate 1.</strong> 1 NAND 1 is 0. Write P = 0. (1 mark)</li><li><strong>Do gate 2.</strong> NOT 0 is 1. Write Q = 1. (1 mark)</li><li><strong>Do the last gate.</strong> 0 XOR 1 is 1. Write X = 1. (1 mark)</li></ol>"
          "<p><strong>Answer:</strong> P = 0, Q = 1, X = 1.</p>", circuit=plain("(A NAND B) XOR (NOT C)", work=["A NAND B", "NOT C"])),
    learn("Try the switches", "<p>Leave <strong>A</strong> and <strong>B</strong> off. Tap <strong>C</strong>. The lamp follows C.</p><p>Now turn on A and B, and tap C again. The lamp does the opposite of C.</p>", circuit=live("(A NAND B) XOR (NOT C)", work=["A NAND B", "NOT C"])),
    quiz("A circuit has three gates. The last gate gives X. How many working columns do you need?", ["2", "1", "3", "8"], 1, "Each gate before X gets a working column. Three gates, less the last one, is 2: P and Q."),
    quiz("A is 0, B is 1 and C is 1. What is X?", ["1", "0", "2", "011"], 2, "P = 0 NAND 1, so P is 1. Q = NOT 1, so Q is 0. X = 1 XOR 0, so X is 1.", title="Predict, then switch on", circuit=predict("(A NAND B) XOR (NOT C)", A=0, B=1, C=1)),
    learn("Worked example: from circuit to expression", "<p>Start with the first gates. They are joined only to inputs.</p>"
          "<ol><li><strong>Write gate 1 in brackets:</strong> (A NAND B).</li><li><strong>Write gate 2 in brackets:</strong> (NOT C).</li><li><strong>Join them with gate 3.</strong> The extra curved line means XOR. Write XOR between the brackets.</li><li><strong>Write the output:</strong><br><code>X = (A NAND B) XOR (NOT C)</code></li></ol>",
          image=img("threes-to-expression-nand-xor-not", "s3-expr-1")),
    write_expr("Write the expression for this circuit. Put gate 1 and gate 2 in brackets.", "(D OR E) NAND (NOT F)", "D and E go into an OR gate: (D OR E). F goes into a NOT gate: (NOT F). NAND joins them. So X = (D OR E) NAND (NOT F).", circuit=plain("(D OR E) NAND (NOT F)", unnamed=True)),
    table("Fill in P, Q and X for this circuit. P comes from the OR gate, and Q comes from the NOT gate.", "(A OR B) XOR (NOT C)", "P is 1 when A or B is 1. Q is the opposite of C. X is 1 when P and Q are different.", work=["A OR B", "NOT C"], circuit=plain("(A OR B) XOR (NOT C)")),
    learn("Worked example: from expression to circuit", "<p>Build the circuit for this expression:<br><code>X = (A NAND B) XOR (NOT C)</code></p>"
          "<ol><li><strong>Count the gate words.</strong> NAND, XOR and NOT are three gates.</li><li><strong>Do the brackets first.</strong> Add a NAND gate for A and B. Add a NOT gate for C.</li><li><strong>Add the last gate.</strong> It is XOR. Join the NAND gate and the NOT gate to it.</li><li><strong>Join the XOR gate to X.</strong></li></ol>",
          image=img("threes-to-circuit-nand-xor-not", "s3-circuit-1")),
    fill("Tap the words to finish each line.", ["X = (A NAND B) XOR (NOT C)", "P = A [[NAND]] B", "Q = [[NOT]] C", "X = P [[XOR]] Q", "Fill in column [[X]] last."], ["OR", "P", "Q"], "The two brackets are P and Q. The last gate, XOR, joins them and gives X."),
    build("Build it: three gates", "<p>Build the circuit for this expression:<br><code>X = (A OR B) NAND (NOT C)</code></p><ol><li>Build the first brackets. Then build the second brackets.</li><li>Add the last gate. Join the first two gates to it.</li><li>Join the last gate to X.</li></ol>",
          "(A OR B) NAND (NOT C)", "The brackets hold OR and NOT. NAND is between the brackets, so it is the last gate.", given=True),
    build("Find the mistake: a small gate", glitch("NOT is such a small gate. Nobody will miss it.") + "<p>This circuit must do <strong>X = (A NAND B) XOR (NOT C)</strong>. But all eight rows are wrong.</p>"
          "<ol><li>Count the gate words in the expression. Count the gates on the board.</li><li>Add the missing gate.</li><li>Join it in the right place.</li></ol>",
          "(A NAND B) XOR (NOT C)", "C must go through a NOT gate before it gets to the XOR gate.", start="(A NAND B) XOR C",
          steps=["1. Tap NOT to add a NOT gate.", "2. Join C to the NOT gate.", "3. Join the NOT gate to the bottom dot of the XOR gate. The old wire goes away."]),
    build("Your turn: the robot chef", "<p>A robot chef makes pancakes. His alarm rings when one of these is true:</p><ul><li>the eggs and the milk are <strong>not both</strong> in the bowl, <strong>or</strong></li><li>the stove is <strong>not</strong> on.</li></ul>" + CHEF
          + "<p>Find the gates:</p><ul><li>\u201cNot both\u201d is NAND.</li><li>\u201cNot on\u201d is NOT.</li><li>\u201cOr\u201d joins the two parts. It is the last gate.</li></ul><p>Build the circuit. Then make a pancake!</p>",
          "(E NAND M) OR (NOT S)", "Join E and M to a NAND gate. Join S to a NOT gate. Then join both gates to an OR gate.", scene="chef"),
    remember(31, "You can read a circuit with three gates. Pancakes are ready.")]},

 {"id": "table-from-an-expression", "title": "Truth Table from an Expression", "summary": "Take an expression with two brackets, put P and Q in their place, and work out column X.", "steps": [
    learn("Make a long expression short", "<p>This expression looks long:<br><code>X = (A NOR B) XOR (NOT C)</code></p><p>But it is only two brackets and one last gate. Call the first brackets P and the second brackets Q.</p><!--term-->"
          "<p>Now it is short: <code>X = P XOR Q</code></p>", terms=[T2["Substitute"]], image=img("threes-substitute", "substitute"), cheat=[{"code": "X = P XOR Q", "say": "P and Q take the place of the brackets"}]),
    learn("The parts of the expression", "<ul><li><strong>Gate 1:</strong> A NOR B. Its output is P.</li><li><strong>Gate 2:</strong> NOT C. Its output is Q.</li><li><strong>Last gate:</strong> XOR. It uses P and Q.</li></ul>"
          "<p>Say: \u201cX is, open bracket, A NOR B, close bracket, XOR, open bracket, NOT C, close bracket.\u201d</p>"
          "<p>The brackets are important. Move them, and try A = 1, B = 0 and C = 0:</p>"
          "<ul><li><code>(A NOR B) XOR (NOT C)</code><br>P is 0 and Q is 1. 0 XOR 1 is <strong>1</strong>.</li><li><code>A NOR (B XOR (NOT C))</code><br>0 XOR 1 is 1. 1 NOR 1 is <strong>0</strong>.</li></ul>",
          image=img("threes-parts-nor-xor-not", "s3-parts-2")),
    learn("One bracket at a time", "<p>Write the headings: A, B, C, P, Q, X. Write the eight input rows. Then:</p>"
          "<ol><li><strong>Column P.</strong> P is 1 only when A and B are both 0. That is the first two rows.</li><li><strong>Column Q.</strong> Q is the opposite of C: 1, 0, 1, 0, to the end.</li><li><strong>Column X.</strong> Cover A, B and C with your hand. Look at P and Q only. Write 1 when they are different.</li></ol>"
          "<p>Read row 1: \u201cWhen A, B and C are all 0, P is 1, Q is 1 and X is 0.\u201d</p>", image=img("threes-table-nor-xor-not", "s3-table-2")),
    learn("Worked example: one row, three marks", "<p><strong>Exam-style question (3 marks):</strong> X = (A NOR B) XOR (NOT C). A is 0, B is 0 and C is 1. Work out X. Show your working.</p>"
          "<ol><li><strong>Put in the numbers:</strong> (0 NOR 0) XOR (NOT 1).</li><li><strong>First brackets:</strong> 0 NOR 0 is 1, so P = 1. (1 mark)</li><li><strong>Second brackets:</strong> NOT 1 is 0, so Q = 0. (1 mark)</li><li><strong>Last gate:</strong> 1 XOR 0 is 1, so X = 1. (1 mark)</li></ol>"
          "<p>Take care: a common mistake is to use C, not Q, in the last step.</p>"),
    learn("Try the switches", "<p>Leave <strong>A</strong> and <strong>B</strong> off, and tap <strong>C</strong>. Watch Q change. P does not change.</p><p>Now turn on A. P becomes 0. What does the lamp do when you tap C?</p>", circuit=live("(A NOR B) XOR (NOT C)", work=["A NOR B", "NOT C"])),
    quiz("X = (A NOR B) XOR (NOT C). Which columns do you look at to fill in X?", ["P and Q", "A, B and C", "P and C", "A and Q"], 0, "The last gate is XOR. Its inputs are the two brackets, which are P and Q."),
    quiz("A is 1, B is 1 and C is 1. What is X?", ["0", "1", "2", "111"], 3, "P = 1 NOR 1, so P is 0. Q = NOT 1, so Q is 0. X = 0 XOR 0, so X is 0.", title="Predict, then switch on", circuit=predict("(A NOR B) XOR (NOT C)", A=1, B=1, C=1)),
    table("Fill in P, Q and X for X = (A XOR B) NOR (NOT C). The first two rows are done for you.", "(A XOR B) NOR (NOT C)", "NOR gives 1 only when P and Q are both 0. That is in rows 001 and 111.", work=["A XOR B", "NOT C"], given=2),
    learn("Worked example: from circuit to expression", "<p>Look at the symbols. Name each gate, and write the first gates in brackets.</p>"
          "<ol><li><strong>Gate 1:</strong> a curved back and a small circle. It is NOR: (A NOR B).</li><li><strong>Gate 2:</strong> a triangle and a small circle. It is NOT: (NOT C).</li><li><strong>Gate 3:</strong> an extra line at the back. It is XOR. It goes between the brackets.</li><li><strong>Write the output:</strong><br><code>X = (A NOR B) XOR (NOT C)</code></li></ol>",
          image=img("threes-to-expression-nor-xor-not", "s3-expr-2")),
    write_expr("Write the expression for this circuit. Name each gate from its symbol.", "(D XOR E) OR (NOT F)", "Gate 1 has an extra line, so it is XOR: (D XOR E). Gate 2 is (NOT F). OR joins them. So X = (D XOR E) OR (NOT F).", circuit=plain("(D XOR E) OR (NOT F)", unnamed=True)),
    learn("Worked example: from expression to circuit", "<p>Build the circuit for this expression:<br><code>X = (A NOR B) XOR (NOT C)</code></p>"
          "<ol><li><strong>First brackets.</strong> Add a NOR gate. Join A and B to it.</li><li><strong>Second brackets.</strong> Add a NOT gate. Join C to it.</li><li><strong>Last gate.</strong> Add an XOR gate. Join the NOR gate and the NOT gate to it. Then join it to X.</li></ol>"
          "<p>Check one row. When all three inputs are 0, P is 1 and Q is 1. Then 1 XOR 1 is 0.</p>", image=img("threes-to-circuit-nor-xor-not", "s3-circuit-2")),
    fill("Tap the words to finish each line.", ["X = (A NOR B) XOR (NOT C)", "P = [[A NOR B]]", "Q = [[NOT C]]", "X = [[P XOR Q]]"], ["B XOR C", "P NOR Q", "A NOT C"], "P and Q take the place of the brackets. Only the last gate, XOR, is left."),
    build("Build it: two brackets", "<p>Build the circuit for this expression:<br><code>X = (A NAND B) AND (NOT C)</code></p><ol><li>Build each set of brackets.</li><li>Find the gate word between the brackets. Add that gate last.</li><li>Join it to X.</li></ol>",
          "(A NAND B) AND (NOT C)", "NAND and NOT are in the brackets. AND joins them.", given=True),
    build("Find the mistake: row 000", glitch("I checked seven rows. Seven is nearly eight!") + "<p>This circuit must do <strong>X = (A NOR B) XOR (NOT C)</strong>. Only one row is wrong: 000.</p>"
          "<ol><li>Leave all the switches off. X should be 0.</li><li>In this row P is 1 and Q is 1. Which gate gives 0 for 1 and 1?</li><li>Change the last gate.</li></ol>",
          "(A NOR B) XOR (NOT C)", "OR and XOR are different only when both inputs are 1. The expression says XOR.", start="(A NOR B) OR (NOT C)",
          steps=["1. Tap the OR gate, then tap Delete.", "2. Tap XOR to add an XOR gate.", "3. Join the NOR gate and the NOT gate to the XOR gate.", "4. Join the XOR gate to X."]),
    build("Your turn: the bat cave", "<p>The bats stay asleep when one of these is true:</p><ul><li>the cave door is <strong>not</strong> open, <strong>or</strong></li><li>there is <strong>neither</strong> light <strong>nor</strong> noise.</li></ul>" + BATS
          + "<p>Find the gates:</p><ul><li>\u201cNot open\u201d is NOT D.</li><li>\u201cNeither light nor noise\u201d is L NOR N.</li><li>\u201cOr\u201d joins the two parts. It is the last gate.</li></ul><p>Build the circuit. Can you wake the bats?</p>",
          "(NOT D) OR (L NOR N)", "Join D to a NOT gate. Join L and N to a NOR gate. Then join both gates to an OR gate.", scene="bats"),
    remember(32, "You can turn an expression into a truth table. Sleep well, bats.")]},

 {"id": "circuit-from-an-expression", "title": "Circuit from an Expression", "summary": "Draw a circuit exactly as the expression says, with every gate in its place, as the exam asks.", "steps": [
    learn("Draw what you see", "<p>In the exam you may have to draw a circuit from an expression. The examiner looks for each gate in the expression.</p><!--term-->"
          "<p>Look at the two circuits. Both give the right output. But only the first one is as given.</p><p>The second one uses AND and then NOT. The expression says NAND, so draw NAND.</p>",
          terms=[T2["As given"]], image=img("threes-as-given", "as-given"), cheat=[{"code": "As given", "say": "Draw every gate in the expression. Do not simplify"}]),
    learn("The parts of the expression", "<p>Read the expression before you draw:<br><code>X = (A XOR B) NAND (NOT C)</code></p>"
          "<ul><li><strong>Gate 1:</strong> A XOR B, in the first brackets.</li><li><strong>Gate 2:</strong> NOT C, in the second brackets.</li><li><strong>Last gate:</strong> NAND, between the brackets.</li></ul>"
          "<p>If you move the brackets, you must draw a different circuit. Try A = 1, B = 0 and C = 1:</p>"
          "<ul><li><code>(A XOR B) NAND (NOT C)</code><br>P is 1 and Q is 0. 1 NAND 0 is <strong>1</strong>.</li><li><code>A XOR (B NAND (NOT C))</code><br>0 NAND 0 is 1. 1 XOR 1 is <strong>0</strong>.</li></ul>",
          image=img("threes-parts-xor-nand-not", "s3-parts-3")),
    learn("Worked example: from expression to circuit", "<p>Work from the inputs to the output.</p>"
          "<ol><li><strong>Count the gate words.</strong> XOR, NAND and NOT are three gates.</li><li><strong>Write the letters</strong> A, B and C on the left.</li><li><strong>Draw the brackets.</strong> XOR takes A and B. NOT takes C.</li><li><strong>Draw the last gate.</strong> NAND takes the outputs of XOR and NOT.</li><li><strong>Write X</strong> at the end of the last wire.</li></ol>",
          image=img("threes-to-circuit-xor-nand-not", "s3-circuit-3")),
    learn("Worked example: where the marks are", "<p><strong>Exam-style question (3 marks):</strong> Draw the logic circuit for X = (A XOR B) NAND (NOT C). Do not simplify it.</p>"
          "<ul><li>The XOR gate is there, with inputs A and B. (1 mark)</li><li>The NOT gate is there, with input C. (1 mark)</li><li>The NAND gate is there. Its inputs come from XOR and NOT, and its output goes to X. (1 mark)</li></ul>"
          "<p>Each gate is worth a mark. So a wrong symbol, or a missing small circle, loses a mark.</p>", circuit=plain("(A XOR B) NAND (NOT C)")),
    learn("Check your drawing with a table", "<p>A truth table helps you to check your circuit.</p>"
          "<ol><li><strong>Column P</strong> is A XOR B. Write 1 when A and B are different.</li><li><strong>Column Q</strong> is NOT C. Write the opposite of C.</li><li><strong>Column X</strong> is P NAND Q. Write 0 only when P and Q are both 1.</li></ol>"
          "<p>Read row 3: \u201cWhen A is 0, B is 1 and C is 0, P is 1, Q is 1 and X is 0.\u201d</p>", image=img("threes-table-xor-nand-not", "s3-table-3")),
    learn("Try the switches", "<p>Find the two rows that turn the lamp <strong>off</strong>.</p><p>Here is a clue: P and Q must both be 1.</p>", circuit=live("(A XOR B) NAND (NOT C)", work=["A XOR B", "NOT C"])),
    quiz("An expression has three gate words. Sam draws two gates, and the output is right. The question says \u201cdo not simplify\u201d. What is wrong?", ["He did not draw it as given", "Nothing is wrong", "His truth table has too many rows", "He needs four gates"], 2, "The circuit must have every gate in the expression. Sam made it simpler, so he can lose marks."),
    quiz("A is 1, B is 0 and C is 0. What is X?", ["0", "1", "2", "100"], 1, "P = 1 XOR 0, so P is 1. Q = NOT 0, so Q is 1. X = 1 NAND 1, so X is 0.", title="Predict, then switch on", circuit=predict("(A XOR B) NAND (NOT C)", A=1, B=0, C=0)),
    learn("Worked example: from circuit to expression", "<p>Read your own drawing back. If you get the same expression, the drawing is as given.</p>"
          "<ol><li><strong>Gate 1:</strong> (A XOR B).</li><li><strong>Gate 2:</strong> (NOT C).</li><li><strong>Gate 3</strong> has a flat back and a small circle. It is NAND. It joins the brackets.</li><li><strong>Write the output:</strong><br><code>X = (A XOR B) NAND (NOT C)</code></li></ol>",
          image=img("threes-to-expression-xor-nand-not", "s3-expr-3")),
    write_expr("Write the expression for this circuit, exactly as it is drawn.", "(D NOR E) AND (NOT F)", "Gate 1 is (D NOR E). Gate 2 is (NOT F). The last gate has a flat back and no circle, so it is AND.", circuit=plain("(D NOR E) AND (NOT F)", unnamed=True)),
    table("Fill in P, Q and X for X = (A AND B) NOR (NOT C).", "(A AND B) NOR (NOT C)", "NOR gives 1 only when P and Q are both 0. That is in rows 001, 011 and 101.", work=["A AND B", "NOT C"]),
    fill("Tap the words to finish each line.", ["Draw the gates in the [[brackets]] first.", "The [[last]] gate joins to X.", "Three gate words: [[3]] gates.", "Do not [[simplify]] the circuit."], ["label", "2", "first"], "Draw every gate that you read, from the inputs to the output."),
    build("Build it: as given", "<p>Build this circuit <strong>exactly as given</strong>:<br><code>X = (A AND B) XOR (NOT C)</code></p><ol><li>Count the gate words.</li><li>Build the brackets. Then add the last gate.</li><li>Before you submit, read your circuit back as an expression.</li></ol>",
          "(A AND B) XOR (NOT C)", "AND takes A and B. NOT takes C. XOR joins the two gates.", given=True),
    build("Find the mistake: is it as given?", glitch("Every row is right. Why are you still looking at me?") + "<p>The expression is <strong>X = (A XOR B) NAND (NOT C)</strong>. Glitch\u2019s circuit gives the right output in every row. But it is not as given.</p>"
          "<ol><li>Count the gate words in the expression. Count the gates on the board.</li><li>Which two gates do the job of one NAND gate?</li><li>Delete them, and add the NAND gate.</li></ol>",
          "(A XOR B) NAND (NOT C)", "AND, then NOT, does the job of NAND. Put one NAND gate in their place.", start="NOT ((A XOR B) AND (NOT C))", given=True,
          steps=["1. Tap the AND gate, then tap Delete.", "2. Tap the NOT gate next to X, then tap Delete.", "3. Tap NAND to add a NAND gate.", "4. Join the XOR gate and the other NOT gate to the NAND gate.", "5. Join the NAND gate to X."]),
    build("Your turn: the tightrope", "<p>A walker carries two buckets. She stays on the rope <strong>unless</strong> only one bucket is full <strong>and</strong> she has <strong>no</strong> stick.</p>" + ROPE
          + "<p>Here is the expression. Build it as given:<br><code>X = (L XOR R) NAND (NOT S)</code></p><p>Then try to make her fall into the custard!</p>",
          "(L XOR R) NAND (NOT S)", "XOR finds \u201conly one bucket\u201d. NOT S means \u201cno stick\u201d. NAND joins them.", scene="tightrope", given=True),
    remember(33, "You can draw a circuit as given. The custard is safe.")]},

 {"id": "expression-from-a-circuit", "title": "Expression from a Circuit", "summary": "Follow every wire, find the junctions, and write the expression for a circuit with three gates.", "steps": [
    learn("One input, two gates", "<p>One input can go to two gates. Its wire splits at a dot.</p><!--term--><p>In this circuit, A goes to the NOR gate and to the XOR gate. So you write A <strong>twice</strong> in the expression.</p>"
          "<p>If two wires cross and there is no dot, they are not joined.</p>", terms=[T2["Junction"]], image=img("threes-junction", "junction"), cheat=[{"code": "Dot on a wire", "say": "A junction: the signal goes both ways"}]),
    learn("The parts of the expression", "<p>This expression has the letter A in both brackets:<br><code>X = (A NOR B) NAND (A XOR C)</code></p>"
          "<ul><li><strong>Gate 1:</strong> A NOR B. Its output is P.</li><li><strong>Gate 2:</strong> A XOR C. Its output is Q.</li><li><strong>Last gate:</strong> NAND. It uses P and Q.</li></ul>"
          "<p>Without the right brackets, the answer changes. Try A = 0, B = 0 and C = 0:</p>"
          "<ul><li><code>(A NOR B) NAND (A XOR C)</code><br>P is 1 and Q is 0. 1 NAND 0 is <strong>1</strong>.</li><li><code>A NOR (B NAND (A XOR C))</code><br>0 NAND 0 is 1. 0 NOR 1 is <strong>0</strong>.</li></ul>",
          image=img("threes-parts-nor-nand-xor", "s3-parts-4")),
    learn("Worked example: from circuit to expression", "<p>For each gate, put your finger on an input. Follow the wire back to its letter.</p>"
          "<ol><li><strong>Gate 1:</strong> its wires come from A and B. It is NOR: (A NOR B).</li><li><strong>Gate 2:</strong> its top wire goes back to a junction on A. The other wire comes from C. It is XOR: (A XOR C).</li><li><strong>Gate 3:</strong> it is NAND. It joins the brackets.</li><li><strong>Write the output:</strong><br><code>X = (A NOR B) NAND (A XOR C)</code></li></ol>",
          image=img("threes-to-expression-nor-nand-xor", "s3-expr-4"), cheat=[{"code": "Circuit to expression", "say": "Follow each wire back to its letter"}]),
    learn("Worked example: where the marks are", "<p><strong>Exam-style question (3 marks):</strong> Write the logic expression for this circuit.</p>"
          "<ul><li>(A NAND B) is right, with its brackets. (1 mark)</li><li>(B OR C) is right, with its brackets. (1 mark)</li><li>XOR is between the two brackets. (1 mark)</li></ul>"
          "<p><strong>Answer:</strong><br><code>X = (A NAND B) XOR (B OR C)</code></p><p>Here the junction is on B, so B is in both brackets.</p>", circuit=plain("(A NAND B) XOR (B OR C)")),
    learn("Check it with a truth table", "<ol><li><strong>Column P</strong> is A NOR B. Write 1 only when A and B are both 0.</li><li><strong>Column Q</strong> is A XOR C. Look at A and C. Do not look at B.</li><li><strong>Column X</strong> is P NAND Q. Write 0 only when P and Q are both 1.</li></ol>"
          "<p>Read row 2: \u201cWhen A is 0, B is 0 and C is 1, P is 1, Q is 1 and X is 0.\u201d It is the only 0 in column X.</p>", image=img("threes-table-nor-nand-xor", "s3-table-4")),
    learn("Try the switches", "<p>Tap <strong>A</strong>. It changes two gates at the same time.</p><p>Now find the only row that turns the lamp <strong>off</strong>.</p>", circuit=live("(A NOR B) NAND (A XOR C)", work=["A NOR B", "A XOR C"])),
    quiz("What does a dot on a wire mean in a circuit?", ["The signal goes both ways", "The signal is inverted", "The wire stops there", "The signal is always 1"], 3, "The dot is a junction. The same signal goes to two gates. A small circle on a gate is the one that inverts."),
    quiz("A is 1, B is 0 and C is 0. What is X?", ["1", "0", "2", "100"], 0, "P = 1 NOR 0, so P is 0. Q = 1 XOR 0, so Q is 1. X = 0 NAND 1, so X is 1.", title="Predict, then switch on", circuit=predict("(A NOR B) NAND (A XOR C)", A=1, B=0, C=0)),
    write_expr("Write the expression for this circuit. Which input goes to two gates?", "(A NAND B) OR (B XOR C)", "The junction is on B. Gate 1 is (A NAND B). Gate 2 is (B XOR C). OR joins them.", circuit=plain("(A NAND B) OR (B XOR C)", unnamed=True)),
    write_expr("One more. Follow every wire back to its letter.", "(D XOR E) NOR (D AND F)", "The junction is on D. Gate 1 is (D XOR E). Gate 2 is (D AND F). NOR joins them.", circuit=plain("(D XOR E) NOR (D AND F)", unnamed=True)),
    table("Fill in P, Q and X for this circuit. P is A AND B. Q is A XOR C.", "(A AND B) OR (A XOR C)", "X is 0 only when P and Q are both 0. That is in rows 000, 010 and 101.", work=["A AND B", "A XOR C"], circuit=plain("(A AND B) OR (A XOR C)")),
    learn("Worked example: from expression to circuit", "<p>Build the circuit for this expression:<br><code>X = (A NOR B) NAND (A XOR C)</code></p>"
          "<ol><li><strong>First brackets.</strong> Add a NOR gate. Join A and B to it.</li><li><strong>Second brackets.</strong> Add an XOR gate. Join A to it <strong>again</strong>, and join C. The board draws the dot for you.</li><li><strong>Last gate.</strong> Add a NAND gate. Join NOR and XOR to it. Then join it to X.</li></ol>",
          image=img("threes-to-circuit-nor-nand-xor", "s3-circuit-4")),
    fill("Tap the words to finish each line.", ["A dot on a wire is a [[junction]].", "A is in both brackets,", "so A goes to [[two]] gates.", "Put [[brackets]] around each gate,", "before you join it to the next."], ["output", "three", "letters"], "Follow each wire back to its letter. A junction means that you write the letter twice."),
    build("Build it: use A twice", "<p>Build this circuit as given:<br><code>X = (A OR B) NAND (A XOR C)</code></p><ol><li>Build each set of brackets. A goes to both gates.</li><li>Add the last gate and join it to X.</li></ol>",
          "(A OR B) NAND (A XOR C)", "Join A to the OR gate. Then join A to the XOR gate too.", given=True),
    build("Find the mistake: follow the wire", glitch("A, B... they both go to the NOR gate anyway.") + "<p>The expression is <strong>X = (A NOR B) NAND (A XOR C)</strong>. Glitch\u2019s circuit has the right gates, and every row is right. But one wire starts at the wrong letter.</p>"
          "<ol><li>Read the second brackets. Which letters go into the XOR gate?</li><li>Follow the two wires of the XOR gate on the board.</li><li>Join the right letter to it.</li></ol>",
          "(A NOR B) NAND (A XOR C)", "The XOR gate needs A and C. Its top wire comes from B.", start="(A NOR B) NAND (B XOR C)", given=True,
          steps=["1. Tap the dot of A.", "2. Tap the top dot of the XOR gate. The wire from B goes away."]),
    build("Your turn: the pizza machine", "<p>A pizza machine bakes when both of these are true:</p><ul><li>there is cheese <strong>or</strong> ham, <strong>and</strong></li><li>ham and tuna are <strong>not both</strong> on the pizza.</li></ul>" + PIZZA
          + "<p>Find the gates:</p><ul><li>\u201cCheese or ham\u201d is C OR H.</li><li>\u201cHam and tuna, not both\u201d is H NAND T.</li><li>\u201cAnd\u201d joins the two parts. It is the last gate.</li></ul><p>H goes to two gates. Build the circuit, and bake a pizza!</p>",
          "(C OR H) AND (H NAND T)", "Join H to the OR gate and to the NAND gate. Then join both gates to an AND gate.", scene="pizza"),
    remember(34, "You can follow every wire. Enjoy your pizza.")]},
]

if __name__ == "__main__":
    save2(3, LESSONS)
