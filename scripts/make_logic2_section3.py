"""Builds content/logic-course-2/section-3.json (Logic Gates Advanced, Section 3 Threes: the Exam Skills). Run: python3 scripts/make_logic2_section3.py
Helpers and the lists T2, REM2 and ALT2 come from make_logic2_section1.py; this file adds to the lists (Remember boxes 31 to 38).
Diagrams: section_3a() and section_3b() in scripts/make_logic2_diagrams.py. Notes: scripts/make_logic2_notes3.py. Cards, stories and the project were approved by Mark
(claude/logic-gates-advanced-section3-proposal.md). Lessons 1 to 4 were PR 8a. Lessons 5 to 8, the notes and the worksheet were PR 8b.
RULE for circuits with two or more gates (Mark, 24 Dec 2026): before the task, show the parts of the expression and what the brackets do, a worked
example of circuit to expression, a worked example of expression to circuit, and the truth table column by column.
"As given": build(..., given=True) and write_expr(..., given=True) also ask for the same gates in the same places, as in the exam."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_logic2_section1 as first   # noqa: E402
import make_logic2_section2 as pairs   # noqa: E402,F401   (its lines are in ALT2 too)
from make_logic2_section1 import ALT2, REM2, T2, fill, glitch, img, key, learn, live, only_table, plain, predict, quiz, remember, rows_table, save2, table, true_false, values   # noqa: E402,F401

T2.update({
    "First gates": {"word": "First gates", "say": "Gates that are joined only to inputs. Work them out first.", "eg": "NAND and NOT in (A NAND B) XOR (NOT C)"},
    "Substitute": {"word": "Substitute", "say": "To put one thing in place of another. Here, P and Q take the place of the brackets.", "eg": "X = P XOR Q"},
    "As given": {"word": "As given", "say": "Draw every gate in the expression, in the same place. Do not make the circuit simpler.", "eg": "3 gates in the expression, 3 gates in the drawing"},
    "Junction": {"word": "Junction", "say": "A dot where one wire splits, so one signal goes to two gates.", "eg": "A goes to NOR and to XOR"},
    "Row expression": {"word": "Row expression", "say": "Our own name, not an exam word, for an AND expression that gives 1 in only one row.", "eg": "Row 0, 1: (NOT A) AND B"},
    "Problem statement": {"word": "Problem statement", "say": "A description in words of when the output is 1.", "eg": "\u201cThe alarm sounds when...\u201d"},
    "Signal word": {"word": "Signal word", "say": "Our own name, not an exam word, for a word that tells you which gate to use.", "eg": "\u201cneither\u201d means NOR"},
})
REM2.update({
    31: ["Give each gate before X its own column.", "Fill in P, then Q, then X."],
    32: ["Work out the brackets first.", "X uses columns P and Q, not the letters inside the brackets."],
    33: ["Draw the circuit as given. Do not simplify it.", "Count the gates in the expression, then in your drawing."],
    34: ["Start with the gates that are joined only to inputs.", "Put brackets around each gate before you join it to the next."],
    35: ["Write one AND for each row that gives 1.", "Put NOT on each input that is 0.", "Join the ANDs with OR."],
    36: ["Write what 1 and 0 mean before you write the expression.", "If the story needs a 0, use NOT."],
    37: ["\u201cNeither\u201d is NOR. \u201cNot both\u201d is NAND. \u201cOnly one\u201d of two is XOR.", "Check your table against the story."],
    38: ["Do the story in this order: letters, expression, table, circuit.", "Test every row before you submit."],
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
four_alts(6, "NOT F", "OR", "L AND T")
four_alts(7, "C NOR D", "OR", "NOT H")
four_alts(8, "A XOR B", "AND", "NOT S")
ROWS = "((NOT A) AND B) OR (A AND (NOT B))"   # the main circuit of lesson 5, with five gates
ALT2.update({
    "s3-rows-5": "From a truth table to an expression. Column X is 0, 1, 1, 0. The two rows with a 1 are marked. Row 0, 1 becomes (NOT A) AND B. Row 1, 0 becomes A AND (NOT B). OR joins them, so X = ((NOT A) AND B) OR (A AND (NOT B)).",
    "s3-rows-three": "The same method with three inputs. Column X is 0, 1, 0, 0, 0, 0, 0, 1. Row 0, 0, 1 becomes ((NOT A) AND (NOT B)) AND C. Row 1, 1, 1 becomes (A AND B) AND C. Then join the two parts with OR.",
    "s3-parts-5": f"The expression X = {ROWS} with a label for each part. The first big brackets are column P and give 1 in row 0, 1. The second big brackets are column Q and give 1 in row 1, 0. OR, the last gate, is between them. Below: X = P OR Q.",
    "s3-table-5": f"The truth table for X = {ROWS}, written one column at a time. First column P, (NOT A) AND B: 0, 1, 0, 0. Then column Q, A AND (NOT B): 0, 0, 1, 0. Last, column X, P OR Q: 0, 1, 1, 0.",
    "s3-expr-5": f"A circuit with five gates, numbered 1 to 5. Below, three steps. Gates 1 and 2 are the NOT gates: (NOT A) and (NOT B). Gates 3 and 4 are the AND gates: ((NOT A) AND B) and (A AND (NOT B)). Gate 5 is OR and joins them, so X = {ROWS}.",
    "s3-circuit-5": f"Three steps to draw the circuit for X = {ROWS}. Step 1: draw the two NOT gates. Step 2: draw the two AND gates. A and B each go to two gates. Step 3: join both AND gates to an OR gate, and join OR to X.",
    "story-letters": "The fish tank story turned into an expression in three steps. Step 1: write the letters. F is 1 when the filter is on, L is 1 when the lid is closed, T is 1 when the water is too warm. Step 2: change each part. The filter is not on is NOT F. The lid is closed and the water is too warm is L AND T. Step 3: join the parts with OR, so X = (NOT F) OR (L AND T).",
    "signal-words": "Six signal words and their gates. Both, or and: AND. One or the other, or both: OR. Not: NOT. Not both: NAND. Neither, nor: NOR. Only one of the two: XOR. Each line shows the symbol of the gate.",
    "two-key-safe": "A bank safe with two keys, A and B, and a safety switch, S. A red warning light is on top of the safe. Glitch the gremlin wears a mask and holds one of the keys.",
})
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
SAFE = key("A = 1 when key A is turned.", "B = 1 when key B is turned.", "S = 1 when the safety switch is on.", "X = 1 when the light gives a warning.")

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

 {"id": "expression-from-a-truth-table", "title": "Expression from a Truth Table", "summary": "Find the rows that give 1, write an AND for each one, and join them with OR. Then build the circuit.", "steps": [
    learn("Start with the table", "<p>Sometimes you get only a truth table. You must find an expression that gives the same outputs.</p><p>Look at the rows where X is <strong>1</strong>. You can forget the other rows. Each row that gives 1 becomes one small expression.</p><!--term-->",
          terms=[T2["Row expression"]], image=img("threes-rows-to-expression", "s3-rows-5"), cheat=[{"code": "Row expression", "say": "An AND that gives 1 in only one row"}]),
    learn("Write a row expression", "<p>Read the inputs in the row. Then follow two rules:</p><ul><li>The input is <strong>1</strong>: write the letter.</li><li>The input is <strong>0</strong>: write NOT and the letter, in brackets.</li></ul><p>Join the two parts with AND.</p>"
          + rows_table(("Row A, B", "Row expression"), ("0, 0", "(NOT A) AND (NOT B)"), ("0, 1", "(NOT A) AND B"), ("1, 0", "A AND (NOT B)"), ("1, 1", "A AND B"))
          + "<p>Why does it work? AND gives 1 only when both parts are 1. That happens in only one row.</p>", cheat=[{"code": "Input is 0", "say": "Put NOT on it"}]),
    learn("Worked example: from table to expression", "<p><strong>Exam-style question (3 marks):</strong> Write a logic expression for this truth table.</p><!--circuit-->"
          "<ol><li><strong>Mark each row where X is 1.</strong> They are rows 0, 1 and 1, 0.</li><li><strong>Write the first row expression.</strong> A is 0, so A gets NOT: ((NOT A) AND B). (1 mark)</li><li><strong>Write the second one.</strong> B is 0, so B gets NOT: (A AND (NOT B)). (1 mark)</li>"
          "<li><strong>Join them with OR:</strong><br><code>X = ((NOT A) AND B)</code><br><code>OR (A AND (NOT B))</code> (1 mark)</li></ol>"
          "<p>Do you know this column X? It is 0, 1, 1, 0. That is XOR! So <code>X = A XOR B</code> is also right, and it is shorter.</p>", circuit=only_table("A XOR B")),
    learn("The parts of the expression", "<p>This expression is long, but it has only two big brackets and a last gate.</p>"
          "<ul><li><strong>First big brackets:</strong> (NOT A) AND B. Call this P.</li><li><strong>Second big brackets:</strong> A AND (NOT B). Call this Q.</li><li><strong>Last gate:</strong> OR. So X = P OR Q.</li></ul>"
          "<p>The small brackets show what NOT works on. Move them, and try A = 0 and B = 0:</p>"
          "<ul><li><code>((NOT A) AND B)</code><br><code>OR (A AND (NOT B))</code><br>P is 0 and Q is 0. 0 OR 0 is <strong>0</strong>.</li><li><code>(NOT (A AND B))</code><br><code>OR (A AND (NOT B))</code><br>P is now NOT 0, which is 1. 1 OR 0 is <strong>1</strong>.</li></ul>",
          image=img("threes-parts-rows", "s3-parts-5")),
    learn("Test it with a truth table", "<p>Always test your expression. Its column X must be the same as the table in the question.</p>"
          "<ol><li><strong>Column P</strong> is (NOT A) AND B. It is 1 only in row 0, 1.</li><li><strong>Column Q</strong> is A AND (NOT B). It is 1 only in row 1, 0.</li><li><strong>Column X</strong> is P OR Q. Write 1 when P or Q is 1.</li></ol>"
          "<p>Read row 2: \u201cWhen A is 0 and B is 1, P is 1, Q is 0 and X is 1.\u201d</p>", image=img("threes-table-rows", "s3-table-5")),
    learn("Try the switches", "<p>Tap <strong>A</strong>, then tap <strong>B</strong>. Watch P and Q. They are never both 1.</p><p>Which rows turn the lamp on?</p>", circuit=live(ROWS, work=["(NOT A) AND B", "A AND (NOT B)"])),
    quiz("X is 1 in the row A = 1, B = 0. What is the row expression?", ["A AND (NOT B)", "(NOT A) AND B", "A OR (NOT B)", "NOT (A AND B)"], 2, "A is 1, so write A. B is 0, so write (NOT B). AND joins them."),
    quiz("A is 1 and B is 1. What is X?", ["0", "1", "2", "11"], 1, "P = 0 AND 1, so P is 0. Q = 1 AND 0, so Q is 0. X = 0 OR 0, so X is 0.", title="Predict, then switch on", circuit=predict(ROWS, A=1, B=1)),
    write_expr("Only one row gives 1. Write an expression for this truth table.", "(NOT A) AND (NOT B)", "X is 1 in row 0, 0. Both inputs are 0, so both get NOT. A NOR B is also right.", given=False, circuit=only_table("(NOT A) AND (NOT B)")),
    learn("Worked example: from circuit to expression", "<p>This circuit has five gates. Work from the inputs to the output.</p>"
          "<ol><li><strong>Gates 1 and 2</strong> are joined only to inputs: (NOT A) and (NOT B).</li><li><strong>Gate 3</strong> joins (NOT A) and B. Write ((NOT A) AND B).</li><li><strong>Gate 4</strong> joins A and (NOT B). Write (A AND (NOT B)).</li><li><strong>Gate 5</strong> is OR. It joins the two big brackets:<br><code>X = ((NOT A) AND B)</code><br><code>OR (A AND (NOT B))</code></li></ol>",
          image=img("threes-to-expression-rows", "s3-expr-5")),
    table("Fill in P, Q and X for X = ((NOT A) AND (NOT B)) OR (A AND B). P is the first big brackets. Q is A AND B.", "((NOT A) AND (NOT B)) OR (A AND B)", "P is 1 only in row 0, 0. Q is 1 only in row 1, 1. X is 1 in both of these rows.", work=["(NOT A) AND (NOT B)", "A AND B"]),
    learn("Worked example: from expression to circuit", "<p>Build the circuit for this expression:<br><code>X = ((NOT A) AND B)</code><br><code>OR (A AND (NOT B))</code></p>"
          "<ol><li><strong>Small brackets first.</strong> Add two NOT gates. Join A to one, and B to the other.</li><li><strong>Big brackets.</strong> Add two AND gates. The first one takes (NOT A) and B. The second one takes A and (NOT B).</li><li><strong>Last gate.</strong> Join both AND gates to an OR gate. Join the OR gate to X.</li></ol><p>A and B each go to two gates, so each wire has a junction.</p>",
          image=img("threes-to-circuit-rows", "s3-circuit-5")),
    fill("Tap the words to finish each line.", ["Look at the rows where X is [[1]].", "Write one [[AND]] for each row.", "An input that is 0 gets [[NOT]].", "Join the parts with [[OR]]."], ["0", "XOR", "NAND"], "One AND for each row that gives 1. NOT on each 0. OR joins them."),
    learn("Three inputs: the same method", "<p>With three inputs, each row expression has three parts. An AND gate has two inputs, so you need two ANDs for each row.</p>"
          "<ol><li>Join the first two parts: (NOT A) AND (NOT B).</li><li>Put them in brackets, and add the last part:<br><code>((NOT A) AND (NOT B)) AND C</code></li><li>Do the same for the other row. Then join the rows with OR.</li></ol>", image=img("threes-rows-three-inputs", "s3-rows-three")),
    write_expr("Two rows give 1. Write an expression for this truth table. Write one row at a time.", "(((NOT A) AND B) AND C) OR ((A AND B) AND (NOT C))", "Row 0, 1, 1 is ((NOT A) AND B) AND C. Row 1, 1, 0 is (A AND B) AND (NOT C). OR joins them.", given=False,
               circuit=only_table("(((NOT A) AND B) AND C) OR ((A AND B) AND (NOT C))")),
    build("Build it: two rows", "<p>In a truth table, X is 1 in rows 0, 0 and 1, 1. This is its expression. Build the circuit as given:<br><code>X = ((NOT A) AND (NOT B))</code><br><code>OR (A AND B)</code></p><ol><li>Add the two NOT gates.</li><li>Add an AND gate for each row.</li><li>Join both AND gates to an OR gate.</li></ol>",
          "((NOT A) AND (NOT B)) OR (A AND B)", "One AND gate takes the two NOT gates. The other AND gate takes A and B.", given=True, most=5),
    build("Find the mistake: always 0", glitch("It is very safe. It never does anything!") + "<p>This circuit must do <strong>X = ((NOT A) AND B) OR (A AND (NOT B))</strong>. But X is 0 in every row.</p>"
          "<ol><li>P and Q can never be 1 at the same time. Which gate needs both to be 1?</li><li>Look at the last gate on the board.</li><li>Change it to the gate that joins row expressions.</li></ol>",
          ROWS, "Row expressions are joined with OR, because one of them is enough.", start="((NOT A) AND B) AND (A AND (NOT B))", most=5,
          steps=["1. Tap the AND gate next to X, then tap Delete.", "2. Tap OR to add an OR gate.", "3. Join the two AND gates to the OR gate.", "4. Join the OR gate to X."]),
    build("Your turn: the wizard\u2019s door", "<p>A wizard has a magic door with three stones. He gives you only this truth table. X = 1 when the door opens.</p>"
          + key("A = 1 when stone A is pressed.", "B = 1 when stone B is pressed.", "C = 1 when stone C is pressed.")
          + "<p>What to do:</p><ol><li>Find the only row that gives 1.</li><li>Write its row expression on paper.</li><li>Build the circuit, and open the door!</li></ol>",
          "(A AND (NOT B)) AND C", "The row is 1, 0, 1. So B gets a NOT gate. Join A and NOT B with AND. Then add C with another AND.", circuit=only_table("(A AND (NOT B)) AND C"), scene="wizard"),
    remember(35, "You can turn a table into a circuit. Enjoy the cake.")]},

 {"id": "expression-from-a-problem-statement", "title": "Expression from a Problem Statement", "summary": "Say what 1 and 0 mean for each letter, change each part of the story, and write the expression.", "steps": [
    learn("Words in, expression out", "<p>In the exam, a question can be a short story. It tells you when the output is 1.</p><!--term--><p>Here is one: \u201cThe alarm sounds when the filter is not on, or when the lid is closed and the water is too warm.\u201d</p>"
          "<p>You will turn it into an expression in three steps: letters, parts, join.</p>", terms=[T2["Problem statement"]], image=img("threes-story-to-expression", "story-letters"), cheat=[{"code": "Letters, parts, join", "say": "Three steps from a story to an expression"}]),
    learn("Step 1: what do 1 and 0 mean?", "<p>The question gives you a letter for each input. Write a small table before you do anything else.</p>"
          + rows_table(("Letter", "1 means", "0 means"), ("F", "The filter is on", "The filter is not on"), ("L", "The lid is closed", "The lid is open"), ("T", "The water is too warm", "The water is not too warm"), ("X", "The alarm sounds", "The alarm is quiet"))
          + "<p>Now read the story again. It says \u201cthe filter is <strong>not</strong> on\u201d. In the table, that is F = <strong>0</strong>. So you must write <strong>NOT F</strong>.</p>", cheat=[{"code": "The story needs a 0", "say": "Put NOT in front of the letter"}]),
    learn("Steps 2 and 3: the parts, then join", "<ul><li><strong>Gate 1:</strong> \u201cthe filter is not on\u201d is NOT F. Call it P.</li><li><strong>Gate 2:</strong> \u201cthe lid is closed and the water is too warm\u201d is L AND T. Call it Q.</li><li><strong>Last gate:</strong> \u201cor\u201d joins the two parts.</li></ul><p><code>X = (NOT F) OR (L AND T)</code></p>"
          "<p>The brackets keep each part together. Move them, and try F = 0, L = 0 and T = 0:</p>"
          "<ul><li><code>(NOT F) OR (L AND T)</code><br>P is 1 and Q is 0. 1 OR 0 is <strong>1</strong>. The alarm sounds.</li><li><code>((NOT F) OR L) AND T</code><br>1 OR 0 is 1. 1 AND 0 is <strong>0</strong>. The alarm is quiet, and the fish are in danger!</li></ul>",
          image=img("threes-parts-not-or-and", "s3-parts-6")),
    learn("Worked example: where the marks are", "<p><strong>Exam-style question (3 marks):</strong> Write a logic expression for the fish tank alarm.</p>"
          "<ul><li>NOT F is right. (1 mark)</li><li>L AND T is right. (1 mark)</li><li>OR joins the two parts. (1 mark)</li></ul><p><strong>Answer:</strong><br><code>X = (NOT F) OR (L AND T)</code></p>"
          "<p>Take care: use the letters in the question. Do not choose your own.</p>"),
    learn("Check it against the story", "<ol><li><strong>Column P</strong> is NOT F. The first four rows are 1.</li><li><strong>Column Q</strong> is L AND T. Write 1 only when both are 1.</li><li><strong>Column X</strong> is P OR Q.</li></ol>"
          "<p>Now read a row as a story. Row 5: \u201cThe filter is on, the lid is open and the water is not too warm. P is 0, Q is 0 and X is 0.\u201d The alarm is quiet. That is right.</p>", image=img("threes-table-not-or-and", "s3-table-6")),
    learn("Try the switches", "<p>The lamp is the alarm. At the start the filter is off, so the alarm sounds.</p><p>Turn on <strong>F</strong>. Now find the only way to make the alarm sound again.</p>", circuit=live("(NOT F) OR (L AND T)", work=["NOT F", "L AND T"])),
    quiz("G = 1 when the gate is open. A story says \u201cthe gate is not open\u201d. What do you write?", ["NOT G", "G", "G = 1", "G NOT"], 3, "Not open is G = 0. The story needs a 0, so write NOT G."),
    quiz("The filter is on, the lid is closed and the water is not too warm. What is X?", ["0", "1", "2", "110"], 0, "P = NOT 1, so P is 0. Q = 1 AND 0, so Q is 0. X = 0 OR 0, so X is 0. The alarm is quiet.", title="Predict, then switch on", circuit=predict("(NOT F) OR (L AND T)", F=1, L=1, T=0)),
    learn("Worked example: from circuit to expression", "<p>You can read the alarm circuit back, and compare it with your answer.</p>"
          "<ol><li><strong>Gate 1</strong> is a triangle with a small circle: (NOT F).</li><li><strong>Gate 2</strong> has a flat back and no circle: (L AND T).</li><li><strong>Gate 3</strong> has a curved back. It is OR, and it joins the brackets.</li><li><strong>Write the output:</strong><br><code>X = (NOT F) OR (L AND T)</code></li></ol>",
          image=img("threes-to-expression-not-or-and", "s3-expr-6")),
    write_expr("Write the expression for this circuit, exactly as it is drawn.", "(NOT D) OR (E XOR F)", "Gate 1 is (NOT D). Gate 2 has an extra line, so it is (E XOR F). OR joins them.", circuit=plain("(NOT D) OR (E XOR F)", unnamed=True)),
    write_expr("A parrot talks when it is not hungry, and Mia or another bird is there. B = 1 when another bird is there. H = 1 when the parrot is hungry. M = 1 when Mia is there. X = 1 when the parrot talks. Write the expression.", "(NOT H) AND (B OR M)",
               "\u201cNot hungry\u201d is NOT H. \u201cMia or another bird\u201d is B OR M. \u201cAnd\u201d joins the two parts.", given=False),
    table("Fill in P, Q and X for X = (NOT A) OR (B NOR C).", "(NOT A) OR (B NOR C)", "P is 1 in the first four rows. Q is 1 only when B and C are both 0. X is 0 only when P and Q are both 0.", work=["NOT A", "B NOR C"]),
    learn("Worked example: from expression to circuit", "<p>Build the alarm:<br><code>X = (NOT F) OR (L AND T)</code></p>"
          "<ol><li><strong>First brackets.</strong> Add a NOT gate. Join F to it.</li><li><strong>Second brackets.</strong> Add an AND gate. Join L and T to it.</li><li><strong>Last gate.</strong> Add an OR gate. Join NOT and AND to it. Then join it to X.</li></ol>", image=img("threes-to-circuit-not-or-and", "s3-circuit-6")),
    fill("Tap the words to finish each line.", ["First, write what [[1 and 0]] mean.", "D = 1 when the door is closed.", "\u201cThe door is not closed\u201d is [[NOT D]].", "\u201cOr\u201d joins two parts with [[OR]]."], ["the marks", "D", "AND"], "Letters first. If the story needs a 0, use NOT."),
    build("Build it: as given", "<p>Build this circuit as given:<br><code>X = (NOT A) AND (B NAND C)</code></p><ol><li>Build each set of brackets.</li><li>Add the last gate. It is between the brackets.</li><li>Join it to X.</li></ol>",
          "(NOT A) AND (B NAND C)", "A goes to a NOT gate. B and C go to a NAND gate. AND joins the two gates.", given=True),
    build("Find the mistake: a good filter", glitch("The filter is on, so I rang the alarm. Well done, filter!") + "<p>This circuit must do <strong>X = (NOT F) OR (L AND T)</strong>. Six of the eight rows are wrong.</p>"
          "<ol><li>Turn on F only. The filter works. Should the alarm sound?</li><li>The story needs F = 0. Which gate is missing?</li><li>Add it between F and the OR gate.</li></ol>",
          "(NOT F) OR (L AND T)", "\u201cNot on\u201d is F = 0, so F must go through a NOT gate.", start="F OR (L AND T)",
          steps=["1. Tap NOT to add a NOT gate.", "2. Join F to the NOT gate.", "3. Join the NOT gate to the top dot of the OR gate. The old wire goes away."]),
    write_expr("Your turn: the dragon egg. Mother dragon gets a warning in two cases. The nest door is not closed and the egg is in the nest, or the nest is too hot. D = 1 when the door is closed. H = 1 when the nest is too hot. N = 1 when the egg is in the nest. X = 1 is the warning. Write the expression.", "((NOT D) AND N) OR H",
               "\u201cNot closed\u201d is NOT D. AND joins it with N. Put that part in brackets. Then \u201cor\u201d joins it with H.", given=False, title="Your turn: the dragon egg, part 1"),
    build("Your turn: the dragon egg, part 2", "<p>Now build the warning. It is on when one of these is true:</p><ul><li>the door is <strong>not</strong> closed <strong>and</strong> the egg is in the nest, <strong>or</strong></li><li>the nest is too hot.</li></ul>"
          "<p>What each letter means:</p>" + key("D = 1 when the nest door is closed.", "H = 1 when the nest is too hot.", "N = 1 when the egg is in the nest.", "X = 1 when mother dragon gets a warning.") + "<p>Here H goes straight to the last gate. Build it, and keep the egg safe!</p>",
          "((NOT D) AND N) OR H", "Join D to a NOT gate. Join the NOT gate and N to an AND gate. Then join the AND gate and H to an OR gate.", scene="egg"),
    remember(36, "You can turn a story into an expression. The egg is safe.")]},

 {"id": "circuit-from-a-problem-statement", "title": "Circuit from a Problem Statement", "summary": "Find the signal words in a story, build the circuit with the right gates, and fill in its truth table.", "steps": [
    learn("Words that name a gate", "<p>A story does not say \u201cNOR\u201d or \u201cNAND\u201d. But small words tell you which gate to use.</p><!--term--><p>Underline these words first. Take care with \u201cneither\u201d and \u201cnot both\u201d. They are different:</p>"
          "<ul><li><strong>Neither A nor B:</strong> A is 0 and B is 0. This is NOR.</li><li><strong>Not both A and B:</strong> one of them can be 1. This is NAND.</li></ul>",
          terms=[T2["Signal word"]], image=img("threes-signal-words", "signal-words"), cheat=[{"code": "neither", "say": "NOR"}, {"code": "not both", "say": "NAND"}, {"code": "only one of the two", "say": "XOR"}]),
    learn("Read the story: the robot vacuum", "<p>\u201cA robot vacuum cleans when <strong>neither</strong> the cat <strong>nor</strong> the dog is asleep, <strong>or</strong> when nobody is home.\u201d</p>"
          + rows_table(("Letter", "1 means", "0 means"), ("C", "The cat is asleep", "The cat is awake"), ("D", "The dog is asleep", "The dog is awake"), ("H", "Someone is home", "Nobody is home"), ("X", "The vacuum cleans", "The vacuum waits"))
          + "<p>\u201cNobody is home\u201d has no \u201cnot\u201d in it. But look at the table: it is H = 0. So it is <strong>NOT H</strong>.</p>"),
    learn("The parts of the expression", "<ul><li><strong>Gate 1:</strong> \u201cneither the cat nor the dog\u201d is C NOR D. Its output is P.</li><li><strong>Gate 2:</strong> \u201cnobody is home\u201d is NOT H. Its output is Q.</li><li><strong>Last gate:</strong> \u201cor\u201d is OR.</li></ul><p><code>X = (C NOR D) OR (NOT H)</code></p>"
          "<p>Move the brackets, and try C = 1, D = 0 and H = 0:</p>"
          "<ul><li><code>(C NOR D) OR (NOT H)</code><br>P is 0 and Q is 1. 0 OR 1 is <strong>1</strong>.</li><li><code>C NOR (D OR (NOT H))</code><br>0 OR 1 is 1. 1 NOR 1 is <strong>0</strong>.</li></ul>", image=img("threes-parts-nor-or-not", "s3-parts-7")),
    learn("Worked example: from expression to circuit", "<ol><li><strong>First brackets.</strong> Draw a NOR gate. Join C and D to it.</li><li><strong>Second brackets.</strong> Draw a NOT gate. Join H to it.</li><li><strong>Last gate.</strong> Draw an OR gate. Join NOR and NOT to it. Then join it to X.</li></ol>"
          "<p><strong>In the exam (3 marks):</strong> you get 1 mark for each gate with the right inputs.</p>", image=img("threes-to-circuit-nor-or-not", "s3-circuit-7")),
    learn("Worked example: the truth table", "<ol><li><strong>Column P</strong> is C NOR D. It is 1 only when both animals are awake.</li><li><strong>Column Q</strong> is NOT H. It is 1 when nobody is home.</li><li><strong>Column X</strong> is P OR Q.</li></ol>"
          "<p>Check one row against the story. Row 4 says: \u201cThe cat is awake, the dog is asleep and someone is home. P is 0, Q is 0 and X is 0.\u201d The vacuum waits. That is right: the dog can sleep.</p>", image=img("threes-table-nor-or-not", "s3-table-7")),
    learn("Try the switches", "<p>All the switches are off. The pets are awake and nobody is home, so the vacuum cleans.</p><p>Turn on <strong>H</strong>. It still cleans. Now let the cat sleep. What happens?</p>", circuit=live("(C NOR D) OR (NOT H)", work=["C NOR D", "NOT H"])),
    quiz("A story says \u201conly one of the two lamps is on\u201d. Which gate is this?", ["XOR", "OR", "NAND", "AND"], 3, "Only one of the two means that they are different. That is XOR. OR also gives 1 when both are on."),
    quiz("The cat is asleep, the dog is awake and someone is home. What is X?", ["0", "1", "2", "101"], 2, "P = 1 NOR 0, so P is 0. Q = NOT 1, so Q is 0. X = 0 OR 0, so X is 0. The vacuum waits.", title="Predict, then switch on", circuit=predict("(C NOR D) OR (NOT H)", C=1, D=0, H=1)),
    learn("Worked example: from circuit to expression", "<p>Read your circuit back. Do you get the words of the story again?</p>"
          "<ol><li><strong>Gate 1:</strong> (C NOR D). Neither the cat nor the dog.</li><li><strong>Gate 2:</strong> (NOT H). Nobody is home.</li><li><strong>Gate 3:</strong> OR. One of these is enough.</li><li><strong>Write the output:</strong><br><code>X = (C NOR D) OR (NOT H)</code></li></ol>", image=img("threes-to-expression-nor-or-not", "s3-expr-7")),
    write_expr("Write the expression for this circuit, exactly as it is drawn.", "(E NAND F) AND (NOT G)", "Gate 1 has a flat back and a small circle: (E NAND F). Gate 2 is (NOT G). AND joins them.", circuit=plain("(E NAND F) AND (NOT G)", unnamed=True)),
    table("A game round ends in two cases. Only one of the two players has a hand up, or there is no time left. J = 1 when Jo has a hand up. K = 1 when Kai has a hand up. T = 1 when there is time left. P is \u201conly one player\u201d. Q is \u201cno time left\u201d. Fill in P, Q and X.", "(J XOR K) OR (NOT T)",
          "P is J XOR K. Q is NOT T. X is 0 only when P and Q are both 0. That is in rows 001 and 111.", work=["J XOR K", "NOT T"]),
    fill("Match the words with the gates.", ["\u201cNeither of them\u201d: [[NOR]]", "\u201cNot both\u201d: [[NAND]]", "\u201cOnly one of the two\u201d: [[XOR]]", "\u201cBoth of them\u201d: [[AND]]"], ["OR", "NOT"], "Neither is NOR. Not both is NAND. Only one of the two is XOR."),
    build("Build it: as given", "<p>Build this circuit as given:<br><code>X = (A OR B) NOR (NOT C)</code></p><ol><li>Build each set of brackets.</li><li>Find the gate word between the brackets. Add it last.</li><li>Join it to X.</li></ol>",
          "(A OR B) NOR (NOT C)", "OR takes A and B. NOT takes C. NOR joins the two gates.", given=True),
    build("Find the mistake: let the dog sleep", glitch("Neither, either... it is only one letter!") + "<p>This circuit must do <strong>X = (C NOR D) OR (NOT H)</strong>. Four of the eight rows are wrong. The vacuum cleans next to a sleeping dog!</p>"
          "<ol><li>Which gate means \u201cneither\u201d?</li><li>Look at the gate that takes C and D. It has no small circle.</li><li>Change it.</li></ol>",
          "(C NOR D) OR (NOT H)", "The first gate must be NOR, not OR.", start="(C OR D) OR (NOT H)",
          steps=["1. Tap the OR gate that takes C and D, then tap Delete.", "2. Tap NOR to add a NOR gate.", "3. Join C and D to the NOR gate.", "4. Join the NOR gate to the last gate."]),
    table("Your turn: the time machine. It starts when the tank is not empty, and neither the hatch nor the window is open. E = 1 when the tank is empty. H = 1 when the hatch is open. W = 1 when the window is open. P is \u201cthe tank is not empty\u201d. Q is \u201cneither is open\u201d. Fill in P, Q and X.", "(NOT E) AND (H NOR W)",
          "P is NOT E. Q is H NOR W. X is P AND Q, so it is 1 in only one row: 000.", work=["NOT E", "H NOR W"], title="Your turn: the time machine, part 1"),
    build("Your turn: the time machine, part 2", "<p>Now build the time machine. It starts when both of these are true:</p><ul><li>the tank is <strong>not</strong> empty, <strong>and</strong></li><li><strong>neither</strong> the hatch <strong>nor</strong> the window is open.</li></ul>"
          "<p>What each letter means:</p>" + key("E = 1 when the tank is empty.", "H = 1 when the hatch is open.", "W = 1 when the window is open.", "X = 1 when the time machine starts.") + "<p>Build the circuit. Where will it take you?</p>",
          "(NOT E) AND (H NOR W)", "Join E to a NOT gate. Join H and W to a NOR gate. Then join both gates to an AND gate.", scene="timemachine"),
    remember(37, "You can turn a story into a circuit. Watch out for the dinosaur.")]},

 {"id": "two-key-safe", "title": "Quiz and Project: Two-Key Safe", "summary": "Answer ten questions, then plan, test and build the warning light of a bank safe and stop Glitch.", "steps": [
    quiz("X = (A NOR B) XOR (NOT C). What do P and Q take the place of?", ["The two brackets", "The inputs A and B", "The output X", "The two NOT gates"], 1, "P is A NOR B, and Q is NOT C. So X = P XOR Q.", title="Question 1 of 10"),
    quiz("Which expression matches this circuit?", ["(A XOR B) NAND (NOT C)", "(A XOR B) AND (NOT C)", "(A OR B) NAND (NOT C)", "A XOR (B NAND (NOT C))"], 2, "Gate 1 has an extra line, so it is XOR. The last gate has a flat back and a small circle, so it is NAND.", title="Question 2 of 10", circuit=plain("(A XOR B) NAND (NOT C)", unnamed=True)),
    true_false("A question says \u201cdo not simplify\u201d. You can still leave out a gate if the output stays the same.", False, "Draw the circuit as given, with every gate in the expression.", title="Question 3 of 10"),
    quiz("X = (A NOR B) NAND (A XOR C). A is 0, B is 0 and C is 1. What is X?", ["0", "1", "10", "2"], 3, "P = 0 NOR 0, so P is 1. Q = 0 XOR 1, so Q is 1. X = 1 NAND 1, so X is 0.", title="Question 4 of 10"),
    quiz("X is 1 in row 1, 0, 0. What is its row expression?", ["(A AND (NOT B)) AND (NOT C)", "((NOT A) AND B) AND C", "(A OR (NOT B)) OR (NOT C)", "(A AND B) AND (NOT C)"], 0, "A is 1, so write A. B and C are 0, so both get NOT.", title="Question 5 of 10"),
    quiz("Which expression has this truth table?", ["(NOT A) AND (NOT B)", "(NOT A) OR (NOT B)", "(NOT A) AND B", "A AND B"], 2, "X is 1 in only one row, 0, 0. So A and B both get NOT, and AND joins them.", title="Question 6 of 10", circuit=only_table("(NOT A) AND (NOT B)")),
    quiz("A sprinkler runs when the soil and the air are not both wet. Which gate is this?", ["NAND", "NOR", "XOR", "AND"], 1, "\u201cNot both\u201d is NAND. The sprinkler stops only when both are wet.", title="Question 7 of 10"),
    true_false("\u201cNeither A nor B\u201d gives 1 only when A and B are both 0.", True, "\u201cNeither\u201d is NOR. NOR gives 1 in only one row: 00.", title="Question 8 of 10"),
    {**fill("X = (A NAND B) OR (NOT C). Tap the words to finish the working for A = 1, B = 1 and C = 1.", ["P = 1 [[NAND]] 1, so P = 0", "Q = NOT 1, so Q = [[0]]", "X = 0 [[OR]] 0", "X = [[0]]"], ["NOR", "1"], "1 NAND 1 is 0, and NOT 1 is 0. Then 0 OR 0 is 0."), "title": "Question 9 of 10: fill in the blanks"},
    {**fill("How do you turn a truth table into an expression? Tap the words.", ["One [[AND]] for each row that gives 1.", "Put [[NOT]] on each input that is 0.", "Join the parts with [[OR]]."], ["NOR", "XOR"], "One AND for each row, NOT on each 0, and OR to join them."), "title": "Question 10 of 10: fill in the blanks"},
    learn("The two-key safe", "<p>A bank safe has <strong>two</strong> keys. Two people hold them, so nobody can open the safe alone.</p><p>But Glitch has stolen one key! Build a warning light for the safe.</p>"
          "<p>The light must warn when <strong>only one</strong> key is turned <strong>and</strong> the safety switch is <strong>off</strong>. You have five jobs.</p>", image=img("two-key-safe", "two-key-safe")),
    {**fill("What do 1 and 0 mean? Tap the words.", ["A = 1: key A is [[turned]].", "B = 0: key B is [[not turned]].", "S = 1: the safety switch is [[on]].", "S = 0: the safety switch is [[off]].", "X = 1: the light gives a [[warning]]."], ["stolen", "closed"], "Letters first! Now you know what each 1 and each 0 means."), "title": "Job 1 of 5: make a plan, part 1", "project": True},
    {**fill("The light warns when only one key is turned and the safety switch is off. Choose a gate for each part.", ["\u201cOnly one key\u201d: A [[XOR]] B", "\u201cThe switch is off\u201d: [[NOT]] S", "\u201cAnd\u201d joins the parts: [[AND]]"], ["OR", "NAND", "NOR"], "Only one of the two is XOR. Off is S = 0, so S gets NOT. AND is the last gate."), "title": "Job 1 of 5: make a plan, part 2", "project": True},
    write_expr("Write the expression for the warning light. Use A, B and S. Put each part in brackets.", "(A XOR B) AND (NOT S)", "The first part is (A XOR B). The second part is (NOT S). AND joins them.", given=False, title="Job 2 of 5: write the expression", project=True),
    learn("Look at your plan", "<p><code>X = (A XOR B) AND (NOT S)</code></p><ul><li><strong>Gate 1:</strong> A XOR B asks: is only one key turned? Its output is P.</li><li><strong>Gate 2:</strong> NOT S asks: is the switch off? Its output is Q.</li><li><strong>Last gate:</strong> AND needs two yes answers.</li></ul>"
          "<p>Check one row. When A is 1, B is 0 and S is 0, P is 1 and Q is 1. So X is 1, and the light warns.</p>", image=img("threes-parts-xor-and-not", "s3-parts-8"), cheat=[{"code": "(A XOR B) AND (NOT S)", "say": "Only one key, and the switch is off"}]),
    table("Fill in P, then Q, then X. Read each row as a story.", "(A XOR B) AND (NOT S)", "P is 1 when only one key is turned. Q is 1 when the switch is off. X is 1 in rows 010 and 100.", work=["A XOR B", "NOT S"], title="Job 3 of 5: test the plan on paper", project=True),
    build("Job 4 of 5: build the warning light", "<p>Build your circuit as given:<br><code>X = (A XOR B) AND (NOT S)</code></p><p>What each letter means:</p>" + SAFE + "<p>When it works, turn only one key. What happens to Glitch?</p>",
          "(A XOR B) AND (NOT S)", "Join A and B to an XOR gate. Join S to a NOT gate. Then join both gates to an AND gate.", scene="safe", project=True, given=True),
    quiz("Glitch has changed one gate! Now the circuit does (A OR B) AND (NOT S). Test it. Which is the only wrong row?", ["110", "010", "100", "011"], 0, "In row 110, both keys are turned. There should be no warning, but 1 OR 1 is 1. XOR gives 0 there.", title="Job 5 of 5: stop Glitch, part 1", circuit=live("(A OR B) AND (NOT S)", work=["A OR B", "NOT S"]), project=True),
    build("Job 5 of 5: stop Glitch, part 2", "<p>Here is Glitch\u2019s circuit. It must do <strong>X = (A XOR B) AND (NOT S)</strong> again.</p><ol><li>Find the gate that Glitch changed.</li><li>Delete it, and add the right gate.</li><li>Join the wires again.</li></ol>",
          "(A XOR B) AND (NOT S)", "\u201cOnly one key\u201d is XOR. Glitch put OR there.", start="(A OR B) AND (NOT S)", scene="safe", project=True, given=True,
          steps=["1. Tap the OR gate, then tap Delete.", "2. Tap XOR to add an XOR gate.", "3. Join A and B to the XOR gate.", "4. Join the XOR gate to the AND gate."]),
    build("Bonus: open the safe", "<p>The warning light works. Now build the lock! The door opens when <strong>both</strong> keys are turned <strong>and</strong> the safety switch is <strong>off</strong>.</p><p>What each letter means:</p>" + key("A = 1 when key A is turned.", "B = 1 when key B is turned.", "S = 1 when the safety switch is on.", "X = 1 when the door opens.")
          + "<p>Only one gate is different from the warning light. What is in the safe?</p>",
          "(A AND B) AND (NOT S)", "\u201cBoth keys\u201d is A AND B. Join it to another AND gate with NOT S.", scene="safedoor", optional=True),
    remember(38, "The safe is safe! You have used every exam skill in this section.")]},
]

if __name__ == "__main__":
    save2(3, LESSONS)
