"""Builds content/logic-course-2/section-2.json (Logic Gates Advanced, Section 2 Pairs). Run: python3 scripts/make_logic2_section2.py
Helpers and the lists T2, REM2 and ALT2 come from make_logic2_section1.py; this file adds to the lists (Remember boxes 21 to 27).
Diagrams: section_2() in scripts/make_logic2_diagrams.py. Notes: scripts/make_logic2_notes2.py. Cards, stories and the project were approved by
Mark (claude/logic-gates-advanced-section2-proposal.md).
RULE for circuits with two or more gates (Mark, 24 Dec 2026): before the task, show the parts of the expression and what the brackets do, a worked
example of circuit to expression, a worked example of expression to circuit, and the truth table column by column. Do not rely on Logic Gates Basic."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_logic_section2 import ALT as BASIC_ALT   # noqa: E402
from make_logic2_section1 import ALT2, REM2, T2, build, fill, glitch, img, key, learn, live, only_table, plain, predict, quiz, remember, rows_table, save2, table, true_false, write_expr   # noqa: E402,F401

T2.update({
    "Working column": {"word": "Working column", "say": "An extra column in a truth table. It holds the output of a gate inside the circuit.", "eg": "P = A NAND B"},
    "Brackets": {"word": "Brackets", "say": "They show which part to work out first.", "eg": "(NOT A) NAND B: do NOT A first"},
    "Three inputs": {"word": "Three inputs", "say": "Three inputs make 8 rows, from 000 to 111.", "eg": "2 \u00d7 2 \u00d7 2 = 8"},
    "Flip switch": {"word": "Flip switch", "say": "Our own name for an input of an XOR gate that keeps or inverts the other input. 0 keeps it. 1 inverts it.", "eg": "1 XOR 1 = 0"},
    "Last gate": {"word": "Last gate", "say": "The gate that gives the output X. Its name is outside the brackets.", "eg": "NAND in (A OR B) NAND C"},
    "Equivalent": {"word": "Equivalent", "say": "Two circuits are equivalent when they give the same output in every row.", "eg": "(A AND B) AND C and A AND (B AND C)"},
})
REM2.update({
    21: ["NOT after NAND gives AND.", "NOT after NOR gives OR."],
    22: ["Work out the brackets first.", "NOT before a gate changes one input. NOT after a gate changes the output."],
    23: ["Three inputs make 8 rows.", "Fill in column P first, then use P to find X."],
    24: ["XOR with 0 keeps a signal.", "XOR with 1 inverts it."],
    25: ["The last gate is outside the brackets.", "Read the story for the last gate: \u201cunless both\u201d is NAND, \u201cneither\u201d is NOR."],
    26: ["With NAND or NOR, moving the brackets can change the output.", "With only AND, or only OR, it does not."],
    27: ["NOT (A XOR B) gives 1 when the inputs are the same.", "Test every row before you say that two circuits are equivalent."],
})


def parts_alt(expr, first, rest, foot):
    return f"The expression X = {expr} with a label for each part. The brackets hold the first gate, {first}. The last gate is {rest}. Below: {foot}"


def to_expr_alt(expr, lines):
    return f"A circuit with two gates. Gate 1 and gate 2 have a number. Below, three steps: {lines} So X = {expr}."


def to_circuit_alt(expr, a, b):
    return f"Three steps to draw the circuit for X = {expr}. Step 1: do the brackets first. {a} Step 2: draw the last gate. {b} Step 3: join the last gate to X."


def table_alt(expr, p, pcol, xcol):
    return f"How to write the truth table for X = {expr} in steps. Write the inputs. Then fill in column P, which is {p}: {', '.join(pcol)}. Last, fill in column X: {', '.join(xcol)}."


ALT2.update({
    "full-sign": "The car park sign, drawn twice. On the left, NAND joins to a sign that says SPACE. On the right, a NOT gate comes after NAND, and the sign says FULL. When both spaces are full, SPACE is off and FULL is on.",
    "s2-parts-1": parts_alt("NOT (A NAND B)", "A NAND B", "NOT", "brackets first, P = A NAND B. Then invert P, X = NOT P."),
    "s2-table-1": table_alt("NOT (A NAND B)", "A NAND B", "1110", "0001"),
    "s2-expr-1": to_expr_alt("NOT (A NAND B)", "1, write gate 1, A NAND B. 2, put it in brackets. 3, write NOT in front."),
    "s2-circuit-1": to_circuit_alt("NOT (A NOR B)", "Draw a NOR gate and join A and B to it.", "It is NOT. Join the NOR gate to it."),
    "not-places": "Two circuits with one NOT gate and one NAND gate each. In the first, NOT comes after NAND, and column X is 0, 0, 0, 1. In the second, NOT is on input A, before NAND, and column X is 1, 0, 1, 1.",
    "s2-parts-2": parts_alt("(NOT A) NAND B", "NOT A", "NAND", "brackets first, P = NOT A. Then X = P NAND B."),
    "s2-table-2": table_alt("(NOT A) NAND B", "NOT A", "1100", "1011"),
    "s2-expr-2": to_expr_alt("(NOT A) NAND B", "1, write gate 1, NOT A. 2, put it in brackets. 3, write NAND B after it."),
    "s2-circuit-2": to_circuit_alt("(NOT A) NOR B", "Draw a NOT gate and join A to it.", "It is NOR. Join the NOT gate and B to it."),
    "eight": BASIC_ALT["write-eight"],
    "s2-parts-3": parts_alt("(A NAND B) XOR C", "A NAND B", "XOR", "brackets first, P = A NAND B. Then X = P XOR C."),
    "s2-table-3": table_alt("(A NAND B) XOR C", "A NAND B", "11111100", "10101001"),
    "s2-expr-3": to_expr_alt("(A NAND B) XOR C", "1, write gate 1, A NAND B. 2, put it in brackets. 3, write XOR C after it."),
    "s2-circuit-3": to_circuit_alt("(A XOR B) NAND C", "Draw an XOR gate and join A and B to it.", "It is NAND. Join the XOR gate and C to it."),
    "flip": "An XOR gate with a signal and a flip switch, drawn twice. When the flip switch is 0, the signal stays the same: 0 gives 0 and 1 gives 1. When the flip switch is 1, the signal is inverted: 0 gives 1 and 1 gives 0.",
    "s2-parts-4": parts_alt("(A NOR B) XOR C", "A NOR B", "XOR", "brackets first, P = A NOR B. Then X = P XOR C."),
    "s2-table-4": table_alt("(A NOR B) XOR C", "A NOR B", "11000000", "10010101"),
    "s2-expr-4": to_expr_alt("(A NOR B) XOR C", "1, write gate 1, A NOR B. 2, put it in brackets. 3, write XOR C after it."),
    "s2-circuit-4": to_circuit_alt("(A XOR B) NOR C", "Draw an XOR gate and join A and B to it.", "It is NOR. Join the XOR gate and C to it."),
    "ninja": "A ninja looks at a plate of biscuits. D is a dog, G is a guard and L is a light. Below, a table of three cases. Only the light is on: safe. The dog is there in the dark: safe. The dog is there and the light is on: not safe.",
    "s2-parts-5": parts_alt("(A OR B) NAND C", "A OR B", "NAND", "brackets first, P = A OR B. Then X = P NAND C."),
    "s2-table-5": table_alt("(A OR B) NAND C", "A OR B", "00111111", "11101010"),
    "s2-expr-5": to_expr_alt("(A OR B) NAND C", "1, write gate 1, A OR B. 2, put it in brackets. 3, write NAND C after it."),
    "s2-circuit-5": to_circuit_alt("(A AND B) NOR C", "Draw an AND gate and join A and B to it.", "It is NOR. Join the AND gate and C to it."),
    "two-nands": "The truth tables for (A NAND B) NAND C and A NAND (B NAND C) side by side. The first gives 1, 0, 1, 0, 1, 0, 1, 1. The second gives 1, 1, 1, 1, 0, 0, 0, 1. Four rows are marked because they are different: 001, 011, 100 and 110.",
    "s2-parts-6": "The expression X = A NAND (B NAND C) with a label for each part. The brackets hold the first gate, B NAND C. The last gate is the NAND outside the brackets. Below: brackets first, P = B NAND C. Then X = A NAND P.",
    "s2-table-6": table_alt("A NAND (B NAND C)", "B NAND C", "11101110", "11110001"),
    "s2-expr-6": to_expr_alt("A NAND (B NAND C)", "1, write gate 1, B NAND C. 2, put it in brackets. 3, write A NAND in front."),
    "s2-circuit-6": to_circuit_alt("(A NAND B) NAND C", "Draw a NAND gate and join A and B to it.", "It is another NAND gate. Join the first NAND gate and C to it."),
    "socks": "The odd sock factory. Two striped socks and two plain socks match, so X is 1. One striped sock and one plain sock do not match, so X is 0. Glitch the gremlin sits on a hill of mixed socks.",
    "s2-parts-7": parts_alt("NOT (A XOR B)", "A XOR B", "NOT", "brackets first, P = A XOR B, are they different? Then invert P, X = NOT P, are they the same?"),
})

TWO = ("NAND", "NOR", "NOT")
BELL = key("L = 1 when there is light.", "N = 1 when there is noise.", "X = 1 when the bell rings.")
WAITER = key("L = 1 when the tray is level.", "S = 1 when there is soup on the tray.", "X = 1 when the robot walks.")
CANOE = key("L = 1 when the person on the left paddles.", "R = 1 when the person on the right paddles.", "W = 1 when the water is wild.", "X = 1 when everyone stays dry.")
YETI = key("L = 1 when someone is on the left path.", "R = 1 when someone is on the right path.", "S = 1 when the spell is on.", "X = 1 when the yeti comes out.")
NINJA = key("D = 1 when the dog is there.", "G = 1 when the guard is there.", "L = 1 when the light is on.", "X = 1 when it is safe to take a biscuit.")
GOATS = key("B = 1 when the big goat is on the bridge.", "L = 1 when the little goat is on the bridge.", "S = 1 when there is a storm.", "X = 1 when the bridge is safe.")
ASTRO = key("A = 1 when the airlock is open.", "G = 1 when the gloves are on.", "H = 1 when the helmet is on.", "X = 1 when the \u201call clear\u201d light is on.")
SOCKS = key("L = 1 when the left sock is striped. L = 0 when it is plain.", "R = 1 when the right sock is striped. R = 0 when it is plain.", "X = 1 when the socks match.")

LESSONS = [
 {"id": "not-after-a-gate", "title": "NOT After a Gate", "summary": "Join a NOT gate to the output of NAND or NOR, and find out which gate you get back.", "steps": [
    learn("From SPACE to FULL", "<p>A car park has two spaces. Its sign says SPACE unless both are full. That is a NAND gate.</p>"
          "<p>The owner wants a new sign. It must say FULL when both spaces are full.</p><p>FULL is the opposite of SPACE. So we add a NOT gate <strong>after</strong> the NAND gate.</p>", image=img("not-after-nand-sign", "full-sign")),
    learn("The parts of the expression", "<p>The circuit has two gates, so the expression has two gate words:<br><code>X = NOT (A NAND B)</code></p>"
          "<ul><li><strong>First gate:</strong> A NAND B. It is in the brackets, so it works first. We call its output P.</li><li><strong>Second gate:</strong> NOT. It is outside the brackets. It inverts P.</li></ul>"
          "<p>Say: \u201cX is NOT, open bracket, A NAND B, close bracket.\u201d It means: X is the opposite of A NAND B.</p>",
          image=img("pairs-parts-not-nand", "s2-parts-1"), cheat=[{"code": "NOT (A NAND B)", "say": "NAND first, then NOT"}]),
    learn("Write the truth table", "<p>Two gates are hard to do in your head. So write down the middle step.</p><!--term-->"
          "<ol><li><strong>Write the headings:</strong> A, B, P, X.</li><li><strong>Write the inputs:</strong> 00, 01, 10, 11.</li><li><strong>Fill in P.</strong> Look at A and B. Work out A NAND B.</li><li><strong>Fill in X.</strong> Look at P only. Write its opposite.</li></ol>"
          "<p>Read row 4: \u201cWhen A is 1 and B is 1, P is 0 and X is 1.\u201d</p>",
          terms=[T2["Working column"]], image=img("pairs-table-not-nand", "s2-table-1"), cheat=[{"code": "P", "say": "A working column: the output of the first gate"}]),
    learn("Which gate do you get back?", "<p>Look at column X. It is 0, 0, 0, 1. You know this column: it is <strong>AND</strong>.</p>"
          + rows_table(("Circuit", "Column X", "Same as"), ("NOT (A NAND B)", "0, 0, 0, 1", "AND"), ("NOT (A NOR B)", "0, 1, 1, 1", "OR"))
          + "<p>Why? NAND inverts AND. NOT inverts it again. Two inversions take you back to the start.</p>", cheat=[{"code": "NOT after NAND", "say": "Same output as AND"}, {"code": "NOT after NOR", "say": "Same output as OR"}]),
    learn("Worked example: show your working", "<p><strong>Exam-style question (2 marks):</strong> X = NOT (A NOR B). A is 0 and B is 1. Work out X. Show your working.</p>"
          "<ol><li><strong>Do the brackets.</strong> 0 NOR 1 is 0. Write P = 0. (1 mark)</li><li><strong>Do the last gate.</strong> NOT 0 is 1. Write X = 1. (1 mark)</li></ol><p><strong>Answer:</strong> P = 0, X = 1.</p>"),
    learn("Try the switches", "<p>Tap <strong>A</strong> and <strong>B</strong>. Watch P first, then X. They are always opposite.</p><p>Find the only row that turns the lamp on.</p>", circuit=live("NOT (A NAND B)", work=["A NAND B"])),
    quiz("Which gate has the same output as NOT (A NAND B)?", ["AND", "OR", "NOR", "XOR"], 2, "NAND inverts AND. NOT inverts it back. So the output is the same as AND."),
    quiz("A is 0 and B is 0. What is X?", ["0", "1", "2", "00"], 1, "P = 0 NOR 0, so P is 1. X = NOT 1, so X is 0.", title="Predict, then switch on", circuit=predict("NOT (A NOR B)", A=0, B=0)),
    learn("Worked example: from circuit to expression", "<p>Start at the inputs. Write one gate at a time.</p>"
          "<ol><li><strong>Name gate 1.</strong> It has a flat back and a small circle, so it is NAND. Write A NAND B.</li><li><strong>Put it in brackets.</strong> Its output goes into another gate.</li>"
          "<li><strong>Name gate 2.</strong> It is a triangle, so it is NOT. NOT has one input, so write it in front.</li><li><strong>Write the output:</strong><br><code>X = NOT (A NAND B)</code></li></ol>",
          image=img("pairs-to-expression-not-nand", "s2-expr-1"), cheat=[{"code": "Circuit to expression", "say": "Start at the inputs. Put gate 1 in brackets"}]),
    write_expr("Write the expression for this circuit. Name gate 1 from its symbol. Put it in brackets.", "NOT (A NOR B)", "Gate 1 has a curved back and a small circle, so it is NOR: (A NOR B). Gate 2 is NOT. So X = NOT (A NOR B).", circuit=plain("NOT (A NOR B)", unnamed=True)),
    table("Fill in P first, then X, for X = NOT (A NOR B).", "NOT (A NOR B)", "P is A NOR B: 1, 0, 0, 0. X is the opposite of P: 0, 1, 1, 1.", work=["A NOR B"]),
    learn("Worked example: from expression to circuit", "<p>Build the circuit for this expression:<br><code>X = NOT (A NOR B)</code></p>"
          "<ol><li><strong>Count the gate words.</strong> NOT and NOR are two gates.</li><li><strong>Do the brackets first.</strong> Add a NOR gate. Join A and B to it.</li><li><strong>Add the last gate.</strong> It is NOT. Join the NOR gate to it.</li><li><strong>Join the last gate to X.</strong></li></ol>"
          "<p>In an exam, draw the circuit <strong>as it is written</strong>. Do not change it to one OR gate, even if the output is the same.</p>",
          image=img("pairs-to-circuit-not-nor", "s2-circuit-1"), cheat=[{"code": "Expression to circuit", "say": "Brackets first. The last gate joins to X"}]),
    fill("Tap the words to finish each line.", ["NOT after NAND gives [[AND]].", "NOT after NOR gives [[OR]].", "The first gate is in [[brackets]].", "NOT (1 NAND 1) = [[1]]"], ["XOR", "0", "NOR"], "Two inversions take you back. 1 NAND 1 is 0, and NOT 0 is 1."),
    build("Build it: two gates", "<p>Build the circuit for this expression:<br><code>X = NOT (A NAND B)</code></p><ol><li>Which gate is in the brackets? Add it. Join A and B to it.</li><li>Add the other gate. Join the first gate to it.</li><li>Join the last gate to X.</li></ol>",
          "NOT (A NAND B)", "The brackets hold NAND, so NAND is the first gate. NOT is the last gate.", gates=TWO, most=2),
    build("Find the mistake: Glitch was here", glitch("Two opposites? One is enough for anybody!") + "<p>This circuit must do <strong>X = NOT (A NOR B)</strong>. But every row is wrong.</p>"
          "<ol><li>Count the gate words in the expression. Count the gates on the board.</li><li>Add the missing gate.</li><li>Join it between the NOR gate and X.</li></ol>",
          "NOT (A NOR B)", "Every output is the opposite of what it should be. Which gate inverts a signal?", gates=TWO, start="A NOR B", most=2,
          steps=["1. Tap NOT to add a NOT gate.", "2. Join the NOR gate to the NOT gate.", "3. Join the NOT gate to X. The old wire goes away."]),
    build("Your turn: the dragon bell", "<p>A dragon sleeps only when there is no light and no noise. That is L NOR N.</p><p>The village wants a bell. It must ring when the dragon is <strong>not</strong> asleep.</p>" + BELL + "<p>Use two gates. Then wake the dragon!</p>",
          "NOT (L NOR N)", "First make \u201casleep\u201d with a NOR gate. Then invert it.", gates=TWO, most=2, scene="bell"),
    remember(21, "You can put a NOT gate after another gate. The village is safe.")]},

 {"id": "not-before-a-gate", "title": "NOT Before a Gate", "summary": "Move the NOT gate from the output to one input, and see how the brackets and the output change.", "steps": [
    learn("Same gates, new place", "<p>Take one NAND gate and one NOT gate. You can join them in different ways.</p><ul><li><strong>NOT after NAND:</strong> it inverts the output.</li><li><strong>NOT before NAND:</strong> it inverts only one input.</li></ul>"
          "<p>Compare the two X columns. The gates are the same, but the outputs are not.</p>", image=img("not-before-or-after", "not-places")),
    learn("The parts of the expression", "<!--term--><p>Look at this expression:<br><code>X = (NOT A) NAND B</code></p>"
          "<ul><li><strong>First gate:</strong> NOT A, in the brackets. We call its output P. Only A goes through it.</li><li><strong>Last gate:</strong> NAND. Its inputs are P and B.</li></ul>"
          "<p>If you move the brackets, you get a different circuit. Try A = 0 and B = 0:</p>"
          "<ul><li><code>(NOT A) NAND B</code><br>NOT 0 is 1. 1 NAND 0 is <strong>1</strong>.</li><li><code>NOT (A NAND B)</code><br>0 NAND 0 is 1. NOT 1 is <strong>0</strong>.</li></ul>",
          terms=[T2["Brackets"]], image=img("pairs-parts-not-a-nand", "s2-parts-2"), cheat=[{"code": "(NOT A) NAND B", "say": "NOT changes A only, then NAND"}]),
    learn("Write the truth table", "<ol><li><strong>Write the headings and the inputs:</strong> A, B, P, X, then 00, 01, 10, 11.</li><li><strong>Fill in P.</strong> P is NOT A, so look at column A only: 1, 1, 0, 0.</li>"
          "<li><strong>Fill in X.</strong> X is P NAND B, so look at columns P and B. X is 0 only when both are 1.</li></ol><p>Read row 2: \u201cWhen A is 0 and B is 1, P is 1 and X is 0.\u201d</p>",
          image=img("pairs-table-not-a-nand", "s2-table-2")),
    learn("Worked example: show your working", "<p><strong>Exam-style question (2 marks):</strong> X = (NOT A) NAND B. A is 1 and B is 1. Work out X. Show your working.</p>"
          "<ol><li><strong>Do the brackets.</strong> NOT 1 is 0. Write P = 0. (1 mark)</li><li><strong>Do the last gate.</strong> 0 NAND 1 is 1. Write X = 1. (1 mark)</li></ol><p><strong>Answer:</strong> P = 0, X = 1.</p>"
          "<p>Take care: the last gate uses P and B, not A and B.</p>"),
    learn("Try the switches", "<p>Tap <strong>A</strong>. P changes, but B does not.</p><p>Find the only row that turns the lamp off.</p>", circuit=live("(NOT A) NAND B", work=["NOT A"])),
    quiz("X = A NOR (NOT B). Which gate works first?", ["NOT", "NOR", "Both at the same time", "The one on the left"], 0, "NOT B is in the brackets, so NOT works first. NOR is the last gate."),
    quiz("A is 0 and B is 1. What is X?", ["0", "1", "2", "01"], 3, "P = NOT 0, so P is 1. X = 1 NAND 1, so X is 0.", title="Predict, then switch on", circuit=predict("(NOT A) NAND B", A=0, B=1)),
    learn("Worked example: from circuit to expression", "<p>Look at each input. Does it go through a NOT gate first?</p>"
          "<ol><li><strong>Name gate 1.</strong> A goes into a NOT gate. Write NOT A.</li><li><strong>Put it in brackets:</strong> (NOT A).</li><li><strong>Name gate 2.</strong> It is NAND, with two inputs: gate 1 and B. The gate word goes between them.</li>"
          "<li><strong>Write the output:</strong><br><code>X = (NOT A) NAND B</code></li></ol>", image=img("pairs-to-expression-not-a-nand", "s2-expr-2")),
    write_expr("Write the expression for this circuit. Which input goes through the NOT gate?", "A NAND (NOT B)", "B goes through NOT, so write (NOT B). Gate 2 is NAND, between A and the brackets. So X = A NAND (NOT B).", circuit=plain("A NAND (NOT B)", unnamed=True)),
    table("Fill in P first, then X, for X = (NOT A) NAND B.", "(NOT A) NAND B", "P is the opposite of A: 1, 1, 0, 0. X is 0 only when P and B are both 1, in row 01.", work=["NOT A"]),
    learn("Worked example: from expression to circuit", "<p>Build the circuit for this expression:<br><code>X = (NOT A) NOR B</code></p>"
          "<ol><li><strong>Do the brackets first.</strong> Add a NOT gate. Join A to it.</li><li><strong>Add the last gate.</strong> It is NOR. Join the NOT gate to its top input.</li><li><strong>Join B</strong> to the other input of the NOR gate. B does not go through NOT.</li><li><strong>Join the NOR gate to X.</strong></li></ol>"
          "<p>Check one row. When A is 1 and B is 0, NOT 1 is 0. Then 0 NOR 0 is 1, so X is 1.</p>", image=img("pairs-to-circuit-not-a-nor", "s2-circuit-2")),
    fill("Tap the words to finish each line.", ["X = (NOT A) NAND B", "P = [[NOT]] A", "X = P [[NAND]] B", "NOT before a gate changes one [[input]]."], ["output", "NOR"], "The brackets hold NOT A, so that is P. Then P and B go into the NAND gate."),
    build("Build it: NOT on one input", "<p>Build the circuit for this expression:<br><code>X = A NAND (NOT B)</code></p><ol><li>Build the brackets first. Which letter goes into NOT?</li><li>Add the last gate. Join A and the NOT gate to it.</li><li>Join the last gate to X.</li></ol>",
          "A NAND (NOT B)", "Only B goes through the NOT gate. A goes straight to the NAND gate.", gates=TWO, most=2),
    build("Find the mistake: NOT moved", glitch("I only moved the NOT gate a little bit.") + "<p>This circuit must do <strong>X = (NOT A) NAND B</strong>. It has the right gates, but NOT is in the wrong place.</p>"
          "<ol><li>Tap the NOT gate. Tap <strong>Delete</strong>.</li><li>Add a NOT gate again.</li><li>Join it between A and the NAND gate.</li></ol>",
          "(NOT A) NAND B", "The brackets hold NOT A. So NOT goes between A and the NAND gate.", gates=TWO, start="NOT (A NAND B)", most=2,
          steps=["1. Tap the NOT gate, then tap Delete.", "2. Join the NAND gate to X.", "3. Tap NOT to add a NOT gate.", "4. Join A to the NOT gate.", "5. Join the NOT gate to the top dot of the NAND gate."]),
    build("Your turn: the robot waiter", "<p>A robot waiter walks <strong>unless</strong> the tray is <strong>not</strong> level <strong>and</strong> there is soup on it.</p>" + WAITER
          + "<ul><li>\u201cNot level\u201d is NOT L. This part comes first.</li><li>\u201cUnless both\u201d is NAND. This is the last gate.</li></ul><p>Build the circuit. Then test the soup row!</p>",
          "(NOT L) NAND S", "The robot stops in only one row: L = 0 and S = 1. Put a NOT gate on L.", gates=TWO, most=2, scene="waiter"),
    remember(22, "You can read brackets, and you know where the NOT gate goes.")]},

 {"id": "three-inputs-eight-rows", "title": "NAND with XOR: Three Inputs", "summary": "Use three inputs, write all eight rows, and join a NAND gate with an XOR gate.", "steps": [
    learn("Three inputs, eight rows", "<p>Two inputs make 4 rows. Add a third input, C. Now each old row becomes two rows: one with C = 0 and one with C = 1. So there are <strong>8 rows</strong>.</p><!--term-->"
          "<p>Write the inputs one column at a time:</p><ol><li><strong>Column A:</strong> four 0s, then four 1s.</li><li><strong>Column B:</strong> two 0s, two 1s, and again.</li><li><strong>Column C:</strong> 0, 1, 0, 1, to the end.</li></ol>",
          terms=[T2["Three inputs"]], image={**img("x", "eight"), "src": "logic-course/write-eight-rows.svg"}, cheat=[{"code": "A, B, C", "say": "A: four 0s, four 1s. B: two and two. C: 0, 1, 0, 1"}]),
    learn("The parts of the expression", "<p>Each gate has only two inputs. So three inputs need two gates:<br><code>X = (A NAND B) XOR C</code></p>"
          "<ul><li><strong>First gate:</strong> A NAND B, in the brackets. Its output is P.</li><li><strong>Last gate:</strong> XOR. Its inputs are P and C.</li></ul>"
          "<p>If you move the brackets, the order changes. Try A = 0, B = 0 and C = 1:</p>"
          "<ul><li><code>(A NAND B) XOR C</code><br>0 NAND 0 is 1. 1 XOR 1 is <strong>0</strong>.</li><li><code>A NAND (B XOR C)</code><br>0 XOR 1 is 1. 0 NAND 1 is <strong>1</strong>.</li></ul>",
          image=img("pairs-parts-nand-xor", "s2-parts-3"), cheat=[{"code": "(A NAND B) XOR C", "say": "NAND first, then XOR with C"}]),
    learn("Write the truth table", "<p>The inputs are step 1. Now finish one column before you start the next.</p>"
          "<ol start=\"2\"><li><strong>Fill in P.</strong> Look at A and B only. P is 0 only when both are 1. So P is 0 in the last two rows.</li><li><strong>Fill in X.</strong> Look at P and C only. Are they different? Yes: write 1. No: write 0.</li></ol>"
          "<p>Read the last row: \u201cWhen A, B and C are all 1, P is 0 and X is 1.\u201d</p>", image=img("pairs-table-nand-xor", "s2-table-3")),
    learn("Worked example: show your working", "<p><strong>Exam-style question (2 marks):</strong> X = (A XOR B) NAND C. A is 1, B is 0 and C is 1. Work out X. Show your working.</p>"
          "<ol><li><strong>Do the brackets.</strong> 1 XOR 0 is 1. Write P = 1. (1 mark)</li><li><strong>Do the last gate.</strong> 1 NAND 1 is 0. Write X = 0. (1 mark)</li></ol><p><strong>Answer:</strong> P = 1, X = 0.</p>"),
    learn("Try the switches", "<p>Leave <strong>A</strong> and <strong>B</strong> off. Tap <strong>C</strong> a few times. What happens to X?</p><p>Now turn on A and B, and tap C again.</p>", circuit=live("(A NAND B) XOR C", work=["A NAND B"])),
    quiz("How many rows does a truth table with three inputs have?", ["8", "3", "4", "6"], 1, "Each input has 2 values. 2 \u00d7 2 \u00d7 2 is 8, so there are 8 rows."),
    quiz("A is 1, B is 1 and C is 0. What is X?", ["0", "1", "2", "110"], 2, "P = 1 NAND 1, so P is 0. X = 0 XOR 0, so X is 0.", title="Predict, then switch on", circuit=predict("(A NAND B) XOR C", A=1, B=1, C=0)),
    learn("Worked example: from circuit to expression", "<p>Find the gate that has two letters joined to it. That is gate 1.</p>"
          "<ol><li><strong>Write gate 1.</strong> A and B go into a NAND gate. Write A NAND B.</li><li><strong>Put it in brackets:</strong> (A NAND B).</li><li><strong>Write gate 2.</strong> Its inputs are gate 1 and C. The extra curved line means XOR.</li>"
          "<li><strong>Write the output:</strong><br><code>X = (A NAND B) XOR C</code></li></ol>", image=img("pairs-to-expression-nand-xor", "s2-expr-3")),
    write_expr("Write the expression for this circuit. Start with the gate that has two letters.", "(D XOR E) NAND F", "D and E go into gate 1, an XOR gate: (D XOR E). Gate 2 is NAND, and it joins the brackets with F. So X = (D XOR E) NAND F.", circuit=plain("(D XOR E) NAND F", unnamed=True)),
    table("Fill in P and X for X = (A XOR B) NAND C. The first two rows are done for you.", "(A XOR B) NAND C", "P is 1 when A and B are different. X is 0 only when P and C are both 1. That is in rows 011 and 101.", work=["A XOR B"], given=2),
    learn("Worked example: from expression to circuit", "<p>Build the circuit for this expression:<br><code>X = (A XOR B) NAND C</code></p>"
          "<ol><li><strong>Do the brackets first.</strong> Add an XOR gate. Join A and B to it.</li><li><strong>Add the last gate.</strong> It is NAND. Join the XOR gate to one input, and C to the other.</li><li><strong>Join the NAND gate to X.</strong></li></ol>"
          "<p>Check one row. When all three inputs are 1, 1 XOR 1 is 0. Then 0 NAND 1 is 1, so X is 1.</p>", image=img("pairs-to-circuit-xor-nand", "s2-circuit-3")),
    fill("Tap the words to finish each line.", ["Three inputs make [[8]] rows.", "X = (A NAND B) XOR C", "P = A [[NAND]] B", "X = [[P]] XOR C"], ["6", "XOR", "A"], "The brackets are P. The last gate uses P and C."),
    build("Build it: three inputs", "<p>Build the circuit for this expression:<br><code>X = (A NAND B) XOR C</code></p><ol><li>Build the brackets first.</li><li>Add the last gate. Join the first gate and C to it.</li><li>Join the last gate to X.</li></ol>",
          "(A NAND B) XOR C", "NAND is in the brackets, so A and B go into NAND. The last gate is XOR.", most=2),
    build("Find the mistake: the last row", glitch("Only the last row is wrong. Who checks the last row?") + "<p>This circuit must do <strong>X = (A XOR B) NAND C</strong>. Seven rows are right, and one row is wrong.</p>"
          "<ol><li>Turn on all three switches. X should be 1.</li><li>Read the name on gate 1. Is it the gate in the brackets?</li><li>Delete the wrong gate. Add the right gate and join the wires.</li></ol>",
          "(A XOR B) NAND C", "The brackets say XOR. OR and XOR are different only when A and B are both 1.", start="(A OR B) NAND C", most=2,
          steps=["1. Tap the OR gate, then tap Delete.", "2. Tap XOR to add an XOR gate.", "3. Join A and B to the XOR gate.", "4. Join the XOR gate to the top dot of the NAND gate."]),
    build("Your turn: the canoe", "<p>Two people sit in a canoe. Everyone stays dry <strong>unless</strong> only one person paddles <strong>and</strong> the water is wild.</p>" + CANOE
          + "<ul><li>\u201cOnly one person paddles\u201d is L XOR R. This part comes first.</li><li>\u201cUnless both\u201d is NAND. This is the last gate.</li></ul><p>Build the circuit. Then try to stay dry!</p>",
          "(L XOR R) NAND W", "Use XOR for L and R. Then join the XOR gate and W to a NAND gate.", most=2, scene="canoe"),
    remember(23, "You can use three inputs and write all eight rows.")]},

 {"id": "xor-flip-switch", "title": "NOR with XOR: the Flip Switch", "summary": "Use one input of an XOR gate to keep or invert a signal, and join it with a NOR gate.", "steps": [
    learn("A switch that flips a signal", "<p>Look at an XOR gate in a new way. One input is a signal. The other input is a switch.</p><!--term-->"
          + rows_table(("Switch", "Signal 0", "Signal 1", "What it does"), ("0", "0 XOR 0 is 0", "1 XOR 0 is 1", "Keeps the signal"), ("1", "0 XOR 1 is 1", "1 XOR 1 is 0", "Inverts the signal"))
          + "<p>So XOR is like a NOT gate that you can turn on and off.</p><p>\u201cFlip switch\u201d is not an exam word. In an exam, say: \u201cXOR with 1 inverts the signal.\u201d</p>",
          terms=[T2["Flip switch"]], image=img("xor-flip-switch", "flip"), cheat=[{"code": "P XOR 0", "say": "Keeps P"}, {"code": "P XOR 1", "say": "Inverts P"}]),
    learn("The parts of the expression", "<p>Now put a NOR gate in front of the flip switch:<br><code>X = (A NOR B) XOR C</code></p>"
          "<ul><li><strong>First gate:</strong> A NOR B, in the brackets. Its output is P.</li><li><strong>Last gate:</strong> XOR. C is the flip switch for P.</li></ul>"
          "<p>If you move the brackets, C flips something else. Try A = 1, B = 0 and C = 1:</p>"
          "<ul><li><code>(A NOR B) XOR C</code><br>1 NOR 0 is 0. 0 XOR 1 is <strong>1</strong>.</li><li><code>A NOR (B XOR C)</code><br>0 XOR 1 is 1. 1 NOR 1 is <strong>0</strong>.</li></ul>",
          image=img("pairs-parts-nor-xor", "s2-parts-4"), cheat=[{"code": "(A NOR B) XOR C", "say": "NOR first. Then C keeps it or inverts it"}]),
    learn("Write the truth table", "<p>Write the 8 rows of inputs first. That is step 1.</p>"
          "<ol start=\"2\"><li><strong>Fill in P.</strong> P is 1 only when A and B are both 0. So P is 1 in the first two rows.</li><li><strong>Fill in X.</strong> Look at C. When C is 0, copy P. When C is 1, write the opposite of P.</li></ol>"
          "<p>Read row 2: \u201cWhen A is 0, B is 0 and C is 1, P is 1 and X is 0.\u201d</p>", image=img("pairs-table-nor-xor", "s2-table-4")),
    learn("Worked example: explain what C does", "<p><strong>Exam-style question (2 marks):</strong> X = (A NOR B) XOR C. Explain what happens to X when C is 1.</p>"
          "<ol><li><strong>Name the first part.</strong> A NOR B gives P.</li><li><strong>Put 1 in place of C.</strong> X = P XOR 1.</li><li><strong>Say what it does.</strong> XOR with 1 inverts P.</li></ol>"
          "<p><strong>Answer:</strong> X is the opposite of A NOR B (1 mark). So it gives the same output as A OR B (1 mark).</p>"),
    learn("Try the switches", "<p>Leave <strong>C</strong> off. Test A and B. This is NOR.</p><p>Now turn <strong>C</strong> on. Test A and B again. Every output is the opposite!</p>", circuit=live("(A NOR B) XOR C", work=["A NOR B"])),
    quiz("X = P XOR C. C is 1. What is X?", ["The opposite of P", "The same as P", "Always 1", "Always 0"], 0, "XOR with 1 inverts the other input. So X is the opposite of P."),
    quiz("A is 0, B is 1 and C is 1. What is X?", ["1", "0", "2", "011"], 3, "P = 0 NOR 1, so P is 0. C is 1, so it inverts P. X = 0 XOR 1, so X is 1.", title="Predict, then switch on", circuit=predict("(A NOR B) XOR C", A=0, B=1, C=1)),
    learn("Worked example: from circuit to expression", "<ol><li><strong>Write gate 1.</strong> A and B go into it. It has a curved back and a small circle, so it is NOR. Write A NOR B.</li><li><strong>Put it in brackets:</strong> (A NOR B).</li>"
          "<li><strong>Write gate 2.</strong> It has an extra curved line, so it is XOR. Its other input is C.</li><li><strong>Write the output:</strong><br><code>X = (A NOR B) XOR C</code></li></ol>", image=img("pairs-to-expression-nor-xor", "s2-expr-4")),
    write_expr("Write the expression for this circuit. Take care: which two letters go into gate 1?", "A XOR (B NOR C)", "B and C go into gate 1, a NOR gate: (B NOR C). Gate 2 is XOR, between A and the brackets. So X = A XOR (B NOR C).", circuit=plain("A XOR (B NOR C)", unnamed=True)),
    table("Fill in P first, then X, for X = (A NOR B) XOR C.", "(A NOR B) XOR C", "P is 1 only in the first two rows. Where C is 0, X is the same as P. Where C is 1, X is the opposite of P.", work=["A NOR B"]),
    learn("Worked example: from expression to circuit", "<p>Build the circuit for this expression:<br><code>X = (A XOR B) NOR C</code></p>"
          "<ol><li><strong>Do the brackets first.</strong> Here XOR is in the brackets. Add an XOR gate. Join A and B to it.</li><li><strong>Add the last gate.</strong> It is NOR. Join the XOR gate and C to it.</li><li><strong>Join the NOR gate to X.</strong></li></ol>"
          "<p>Check one row. When all three inputs are 0, 0 XOR 0 is 0. Then 0 NOR 0 is 1, so X is 1.</p>", image=img("pairs-to-circuit-xor-nor", "s2-circuit-4")),
    fill("Tap the words to finish each line.", ["XOR with 0 [[keeps]] a signal.", "XOR with 1 [[inverts]] a signal.", "(0 NOR 0) XOR 1 = [[0]]", "(1 NOR 0) XOR 1 = [[1]]"], ["deletes", "2"], "0 NOR 0 is 1, and the 1 flips it to 0. 1 NOR 0 is 0, and the 1 flips it to 1."),
    build("Build it: NOR and a flip switch", "<p>Build the circuit for this expression:<br><code>X = (A NOR B) XOR C</code></p><ol><li>Build the brackets first.</li><li>Add the last gate. Join the first gate and C to it.</li><li>Join the last gate to X.</li></ol>",
          "(A NOR B) XOR C", "A and B go into NOR. Then XOR joins the NOR gate with C.", most=2),
    build("Find the mistake: the extra line", glitch("XOR, OR... I lost the extra line.") + "<p>This circuit must do <strong>X = (A NOR B) XOR C</strong>. Only one row is wrong.</p>"
          "<ol><li>Test A = 0, B = 0 and C = 1. X should be 0.</li><li>Look at the last gate. Is it XOR?</li><li>Delete the wrong gate. Add the right gate and join the wires.</li></ol>",
          "(A NOR B) XOR C", "The last gate must be XOR. An OR gate cannot invert a signal.", start="(A NOR B) OR C", most=2,
          steps=["1. Tap the OR gate, then tap Delete.", "2. Tap XOR to add an XOR gate.", "3. Join the NOR gate to the top dot of the XOR gate.", "4. Join C to the bottom dot of the XOR gate.", "5. Join the XOR gate to X."]),
    build("Your turn: the shy yeti", "<p>There are two paths, left and right. A shy yeti comes out only when <strong>nobody</strong> is on them.</p><p>But there is a magic spell. When it is on, the yeti does the <strong>opposite</strong>.</p>" + YETI
          + "<ul><li>\u201cNobody left and nobody right\u201d is L NOR R. This part comes first.</li><li>\u201cDoes the opposite\u201d is XOR with S. This is the last gate.</li></ul>",
          "(L NOR R) XOR S", "S is the flip switch. Join the NOR gate and S to an XOR gate.", most=2, scene="yeti"),
    remember(24, "You can flip a signal with XOR. The yeti says thank you.")]},

 {"id": "find-the-last-gate", "title": "AND and OR with NAND and NOR", "summary": "Find the last gate in an expression or a story, and choose NAND or NOR for it.", "steps": [
    learn("The ninja and the biscuits", "<p>A ninja wants a biscuit. It is safe <strong>unless</strong> someone can see him.</p><p>Someone can see him when the dog <strong>or</strong> the guard is there, <strong>and</strong> the light is on.</p>"
          "<p>So there are two parts:</p><ul><li><strong>First:</strong> the dog or the guard. This is OR.</li><li><strong>Last:</strong> safe unless that <strong>and</strong> the light. This is NAND.</li></ul>", image=img("ninja-biscuits", "ninja")),
    learn("The parts of the expression", "<p>With the letters A, B and C, the circuit is:<br><code>X = (A OR B) NAND C</code></p><!--term-->"
          "<p>The first gate is OR, in the brackets. Its output is P. The last gate is NAND. Its inputs are P and C.</p>"
          "<p>If you move the brackets, OR becomes the last gate. Try A = 1, B = 0 and C = 1:</p>"
          "<ul><li><code>(A OR B) NAND C</code><br>1 OR 0 is 1. 1 NAND 1 is <strong>0</strong>.</li><li><code>A OR (B NAND C)</code><br>0 NAND 1 is 1. 1 OR 1 is <strong>1</strong>.</li></ul>",
          terms=[T2["Last gate"]], image=img("pairs-parts-or-nand", "s2-parts-5"), cheat=[{"code": "Last gate", "say": "Outside the brackets. It gives X"}]),
    learn("Write the truth table", "<p>Write the 8 rows of inputs first. That is step 1.</p>"
          "<ol start=\"2\"><li><strong>Fill in P.</strong> P is A OR B. It is 0 only in the first two rows.</li><li><strong>Fill in X.</strong> X is P NAND C. It is 0 only when P and C are both 1.</li></ol>"
          "<p>Read row 4: \u201cWhen A is 0, B is 1 and C is 1, P is 1 and X is 0.\u201d</p>", image=img("pairs-table-or-nand", "s2-table-5")),
    learn("Words that tell you the last gate", "<p>Small words in a story tell you which gate comes last.</p>"
          + rows_table(("Words in the story", "Last gate"), ("only when both", "AND"), ("unless both", "NAND"), ("when one or the other, or both", "OR"), ("only when neither of them", "NOR"))
          + "<p>\u201cNeither\u201d means not the first and not the second. NOR gives 1 only then.</p>", cheat=[{"code": "unless both", "say": "NAND"}, {"code": "neither", "say": "NOR"}]),
    learn("Worked example: show your working", "<p><strong>Exam-style question (2 marks):</strong> X = (A AND B) NOR C. A is 1, B is 0 and C is 0. Work out X. Show your working.</p>"
          "<ol><li><strong>Do the brackets.</strong> 1 AND 0 is 0. Write P = 0. (1 mark)</li><li><strong>Do the last gate.</strong> 0 NOR 0 is 1. Write X = 1. (1 mark)</li></ol><p><strong>Answer:</strong> P = 0, X = 1.</p>"),
    learn("Try the switches", "<p>You are the ninja. A is the dog, B is the guard and C is the light. X = 1 means it is safe.</p><p>Turn the light off. Is it always safe? Now turn the light on, and test A and B.</p>", circuit=live("(A OR B) NAND C", work=["A OR B"])),
    quiz("Which gate is the last gate in X = (A AND B) NOR C?", ["NOR", "AND", "Both of them", "There is no last gate"], 2, "NOR is outside the brackets. So it works last, and it gives X."),
    quiz("A is 1, B is 1 and C is 0. What is X?", ["0", "1", "2", "110"], 1, "P = 1 AND 1, so P is 1. X = 1 NOR 0, so X is 0.", title="Predict, then switch on", circuit=predict("(A AND B) NOR C", A=1, B=1, C=0)),
    learn("Worked example: from circuit to expression", "<ol><li><strong>Write gate 1.</strong> A and B go into it. It has a curved back and no circle, so it is OR. Write A OR B.</li><li><strong>Put it in brackets:</strong> (A OR B).</li>"
          "<li><strong>Write gate 2.</strong> It has a flat back and a small circle, so it is NAND. Its other input is C.</li><li><strong>Write the output:</strong><br><code>X = (A OR B) NAND C</code></li></ol>", image=img("pairs-to-expression-or-nand", "s2-expr-5")),
    write_expr("Write the expression for this circuit. Name each gate from its symbol.", "(J AND K) NOR M", "Gate 1 has a flat back and no circle: (J AND K). Gate 2 has a curved back and a circle, so it is NOR. So X = (J AND K) NOR M.", circuit=plain("(J AND K) NOR M", unnamed=True)),
    write_expr("Now write the ninja\u2019s own expression. D is the dog, G is the guard and L is the light. It is safe unless the dog or the guard is there, and the light is on.", "(D OR G) NAND L", "\u201cThe dog or the guard\u201d comes first: (D OR G). \u201cUnless\u201d that and the light is NAND. So X = (D OR G) NAND L."),
    table("Fill in P first, then X, for X = (A AND B) NOR C.", "(A AND B) NOR C", "P is 1 only in the last two rows. X is 1 only when P and C are both 0.", work=["A AND B"]),
    learn("Worked example: from expression to circuit", "<p>Build the circuit for this expression:<br><code>X = (A AND B) NOR C</code></p>"
          "<ol><li><strong>Do the brackets first.</strong> Add an AND gate. Join A and B to it.</li><li><strong>Add the last gate.</strong> It is NOR. Join the AND gate and C to it.</li><li><strong>Join the NOR gate to X.</strong></li></ol>"
          "<p>Check one row. When all three inputs are 1, 1 AND 1 is 1. Then 1 NOR 1 is 0, so X is 0.</p>", image=img("pairs-to-circuit-and-nor", "s2-circuit-5")),
    fill("Tap the words to finish each line.", ["The last gate is [[outside]] the brackets.", "\u201cUnless both\u201d means [[NAND]].", "\u201cNeither\u201d means [[NOR]].", "(0 AND 1) NOR 0 = [[1]]"], ["inside", "0", "XOR"], "0 AND 1 is 0. Then 0 NOR 0 is 1."),
    build("Build it: OR, then NAND", "<p>Build the circuit for this expression:<br><code>X = (A OR B) NAND C</code></p><ol><li>Build the brackets first.</li><li>Add the last gate. Join the first gate and C to it.</li><li>Join the last gate to X.</li></ol>",
          "(A OR B) NAND C", "A and B go into OR. NAND is outside the brackets, so it is the last gate.", most=2),
    build("Find the mistake: the wrong first gate", glitch("I like OR. It says yes more often!") + "<p>This circuit must do <strong>X = (A AND B) NOR C</strong>. Two rows are wrong.</p>"
          "<ol><li>Turn on only A. X should be 1.</li><li>Compare gate 1 with the gate in the brackets.</li><li>Delete the wrong gate. Add the right gate and join the wires.</li></ol>",
          "(A AND B) NOR C", "The brackets say AND. Both A and B must be 1 for P to be 1.", start="(A OR B) NOR C", most=2,
          steps=["1. Tap the OR gate, then tap Delete.", "2. Tap AND to add an AND gate.", "3. Join A and B to the AND gate.", "4. Join the AND gate to the top dot of the NOR gate."]),
    build("Your turn: the goat bridge", "<p>Two goats want to cross a rope bridge. It is weak. It is safe only when <strong>neither</strong> of these is true:</p><ul><li>both goats are on it</li><li>there is a storm</li></ul>" + GOATS
          + "<p>Which part comes first? Which gate means \u201cneither\u201d? Build the circuit.</p>",
          "(B AND L) NOR S", "\u201cBoth goats\u201d is B AND L. \u201cNeither\u201d is NOR. So join the AND gate and S to a NOR gate.", most=2, scene="goats"),
    remember(25, "You can find the last gate in an expression and in a story.")]},

 {"id": "same-gate-twice", "title": "Same Gate Twice: Do Brackets Matter?", "summary": "Use two NAND gates in two different ways, and find out when brackets change the output.", "steps": [
    learn("Move the brackets with AND", "<p>Here are two circuits with two AND gates:</p><ul><li><code>(A AND B) AND C</code></li><li><code>A AND (B AND C)</code></li></ul>"
          "<p>Both give 1 only when all three inputs are 1. So both X columns are 0, 0, 0, 0, 0, 0, 0, 1.</p><!--term--><p>With AND, you can move the brackets and nothing changes. OR works in the same way.</p>",
          terms=[T2["Equivalent"]], cheat=[{"code": "Equivalent", "say": "The same output in every row"}]),
    learn("Move the brackets with NAND", "<p>Now do the same with two NAND gates. Compare the X columns.</p><p>Four rows are different. So these circuits are <strong>not</strong> equivalent.</p><p>With NAND, the brackets matter.</p>",
          image=img("nand-brackets-matter", "two-nands"), cheat=[{"code": "NAND twice", "say": "Moving the brackets changes the output"}]),
    learn("The parts of the expression", "<p>Look at the second circuit:<br><code>X = A NAND (B NAND C)</code></p>"
          "<ul><li><strong>First gate:</strong> B NAND C, in the brackets. Its output is P.</li><li><strong>Last gate:</strong> the NAND <strong>outside</strong> the brackets. Its inputs are A and P.</li></ul>"
          "<p>Move the brackets and compare one row. Try A = 0, B = 0 and C = 1:</p>"
          "<ul><li><code>A NAND (B NAND C)</code><br>0 NAND 1 is 1. 0 NAND 1 is <strong>1</strong>.</li><li><code>(A NAND B) NAND C</code><br>0 NAND 0 is 1. 1 NAND 1 is <strong>0</strong>.</li></ul>",
          image=img("pairs-parts-nand-nand", "s2-parts-6"), cheat=[{"code": "A NAND (B NAND C)", "say": "B NAND C first, then A NAND P"}]),
    learn("Write the truth table", "<p>Write the 8 rows of inputs first. That is step 1.</p>"
          "<ol start=\"2\"><li><strong>Fill in P.</strong> P is B NAND C, so look at columns B and C. Do not look at A.</li><li><strong>Fill in X.</strong> X is A NAND P. When A is 0, X is always 1. When A is 1, X is the opposite of P.</li></ol>"
          "<p>Read row 5: \u201cWhen A is 1, B is 0 and C is 0, P is 1 and X is 0.\u201d</p>", image=img("pairs-table-nand-nand", "s2-table-6")),
    learn("Worked example: are they equivalent?", "<p><strong>Exam-style question (2 marks):</strong> Sam looks at (A NAND B) NAND C and A NAND (B NAND C). He says that they are equivalent. Show that Sam is wrong.</p>"
          "<ol><li><strong>Choose a row where you think they are different.</strong> Take row 100.</li><li><strong>Test the first circuit.</strong> 1 NAND 0 is 1. 1 NAND 0 is 1. So X = 1. (1 mark)</li>"
          "<li><strong>Test the second circuit.</strong> 0 NAND 0 is 1. 1 NAND 1 is 0. So X = 0. (1 mark)</li></ol>"
          "<p>One different row is enough to show that circuits are not equivalent. To show that they <strong>are</strong> equivalent, you must check every row.</p>"),
    learn("Try the switches", "<p>Leave <strong>A</strong> off. Tap B and C. The lamp stays on.</p><p>Now turn <strong>A</strong> on. What must B and C be to turn the lamp on?</p>", circuit=live("A NAND (B NAND C)", work=["B NAND C"])),
    quiz("Which pair of circuits is equivalent?", ["(A AND B) AND C and A AND (B AND C)", "(A NAND B) NAND C and A NAND (B NAND C)", "A AND B and A NAND B", "A OR B and A XOR B"], 3, "With only AND gates, you can move the brackets. The output is the same in every row."),
    quiz("A is 1, B is 1 and C is 1. What is X?", ["1", "0", "2", "111"], 0, "P = 1 NAND 1, so P is 0. X = 1 NAND 0, so X is 1.", title="Predict, then switch on", circuit=predict("A NAND (B NAND C)", A=1, B=1, C=1)),
    learn("Worked example: from circuit to expression", "<p>Both gates are NAND, so the brackets are very important here.</p>"
          "<ol><li><strong>Find gate 1.</strong> It has two letters joined to it: B and C. Write B NAND C.</li><li><strong>Put it in brackets:</strong> (B NAND C).</li><li><strong>Write gate 2.</strong> Its top input is A, so write A NAND in front of the brackets.</li>"
          "<li><strong>Write the output:</strong><br><code>X = A NAND (B NAND C)</code></li></ol>", image=img("pairs-to-expression-nand-nand", "s2-expr-6")),
    write_expr("Write the expression for this circuit. Which two letters go into gate 1?", "(A NAND B) NAND C", "A and B go into gate 1, so (A NAND B) is in brackets. Gate 2 joins it with C. So X = (A NAND B) NAND C.", circuit=plain("(A NAND B) NAND C", unnamed=True)),
    table("Fill in P first, then X, for X = A NAND (B NAND C). P uses B and C.", "A NAND (B NAND C)", "P is 0 only when B and C are both 1. X is 0 only when A and P are both 1.", work=["B NAND C"]),
    learn("Worked example: from expression to circuit", "<p>Build the circuit for this expression:<br><code>X = (A NAND B) NAND C</code></p>"
          "<ol><li><strong>Do the brackets first.</strong> Add a NAND gate. Join A and B to it.</li><li><strong>Add the last gate.</strong> It is another NAND gate. Join the first NAND gate and C to it.</li><li><strong>Join the second NAND gate to X.</strong></li></ol>"
          "<p>Check one row. When all three inputs are 0, 0 NAND 0 is 1. Then 1 NAND 0 is 1, so X is 1.</p>", image=img("pairs-to-circuit-nand-nand", "s2-circuit-6")),
    fill("Tap the words to finish each line.", ["Same output in every row: [[equivalent]]", "With two [[AND]] gates, brackets can move.", "With two [[NAND]] gates, they matter.", "1 NAND (1 NAND 1) = [[1]]"], ["different", "0", "NOT"], "1 NAND 1 is 0. Then 1 NAND 0 is 1."),
    build("Build it: two NAND gates", "<p>Build the circuit for this expression:<br><code>X = (A NAND B) NAND C</code></p><ol><li>Build the brackets first. Which two letters are in them?</li><li>Add another NAND gate. Join the first gate and C to it.</li><li>Join the last gate to X.</li></ol>",
          "(A NAND B) NAND C", "A and B go into the first NAND gate. C goes into the second one.", gates=("AND", "NAND", "NOT"), most=2),
    build("Find the mistake: the brackets moved", glitch("Same gates, same letters. What can go wrong?") + "<p>This circuit must do <strong>X = A NAND (B NAND C)</strong>. The gates are right, but the wires are wrong.</p>"
          "<ol><li>Read the brackets. Which two letters go into gate 1?</li><li>Join B and C to the first NAND gate.</li><li>Join A and the first gate to the last gate.</li></ol>",
          "A NAND (B NAND C)", "B and C must go into the same gate. A goes straight to the last gate.", gates=("AND", "NAND", "NOT"), start="(A NAND B) NAND C", most=2,
          steps=["1. Tap each NAND gate, then tap Delete.", "2. Tap NAND to add a NAND gate. Join B and C to it.", "3. Tap NAND to add another NAND gate.", "4. Join A and the first NAND gate to the second one.", "5. Join the second NAND gate to X."]),
    build("Your turn: the astronaut", "<p>An \u201call clear\u201d light is on <strong>unless</strong> the airlock is open <strong>and</strong> the space suit is not complete.</p>" + ASTRO
          + "<ul><li>The suit is \u201cnot complete\u201d unless the gloves and the helmet are both on. That is G NAND H. This part comes first.</li><li>\u201cUnless both\u201d is NAND again. This is the last gate.</li></ul>",
          "A NAND (G NAND H)", "Join G and H to the first NAND gate. Then join A and that gate to the second NAND gate.", gates=("AND", "NAND", "NOT"), most=2, scene="astronaut"),
    remember(26, "You know when brackets matter. The astronaut can go outside.")]},

 {"id": "match-checker", "title": "Quiz and Project: Match Checker", "summary": "Answer ten questions, then build a machine that finds matching socks, in two different ways.", "steps": [
    quiz("Which gate has the same output as NOT (A NOR B)?", ["OR", "AND", "NAND", "XOR"], 2, "NOR inverts OR. NOT inverts it back, so you get OR.", title="Question 1 of 10"),
    quiz("X = (NOT A) NAND B. What does the NOT gate change?", ["Only input A", "Only input B", "The output X", "Both inputs"], 0, "The brackets hold NOT A. So only A goes through the NOT gate.", title="Question 2 of 10"),
    quiz("Which row comes after 011 in a truth table with three inputs?", ["100", "010", "101", "111"], 3, "The rows count up in binary. 011 is 3, and the next number is 4, which is 100.", title="Question 3 of 10"),
    quiz("Which expression matches this circuit?", ["(A NAND B) XOR C", "A NAND (B XOR C)", "(A XOR B) NAND C", "(A NOR B) XOR C"], 1, "A and B go into a NAND gate first. Then XOR joins it with C.", title="Question 4 of 10", circuit=plain("(A NAND B) XOR C", unnamed=True)),
    true_false("XOR with 1 inverts a signal.", True, "0 XOR 1 is 1, and 1 XOR 1 is 0. The signal becomes its opposite.", title="Question 5 of 10"),
    quiz("X = (A OR B) NAND C. A is 1, B is 0 and C is 1. What is X?", ["0", "1", "10", "2"], 2, "P = 1 OR 0, so P is 1. X = 1 NAND 1, so X is 0.", title="Question 6 of 10"),
    quiz("A path is open only when neither the gate alarm nor the fire alarm is on. Which gate comes last?", ["NOR", "NAND", "AND", "XOR"], 0, "\u201cNeither\u201d means that both must be 0. That is the NOR rule.", title="Question 7 of 10"),
    true_false("(A NAND B) NAND C and A NAND (B NAND C) are equivalent.", False, "Four rows are different. With NAND, the brackets matter.", title="Question 8 of 10"),
    {**fill("X = (A NOR B) XOR C. Tap the words to finish the working for A = 0, B = 0 and C = 1.", ["P = 0 [[NOR]] 0", "P = [[1]]", "X = 1 [[XOR]] 1", "X = [[0]]"], ["NAND", "2"], "0 NOR 0 is 1. Then 1 XOR 1 is 0."), "title": "Question 9 of 10: fill in the blanks"},
    {**fill("Tap the words to finish each line.", ["Do the [[brackets]] first.", "The [[last]] gate gives X.", "Three inputs make [[8]] rows."], ["first", "4", "circles"], "Brackets first, last gate last. Three inputs make 8 rows."), "title": "Question 10 of 10: fill in the blanks"},
    learn("The odd sock factory", "<p>Glitch has mixed up every sock in the sock factory! Some socks are striped, and some are plain.</p><p>Build a machine that looks at two socks. It must say yes when they <strong>match</strong>.</p>" + SOCKS + "<p>You have five jobs.</p>", image=img("odd-sock-factory", "socks")),
    quiz("Which two gates can find a match?", ["XOR, then NOT", "AND, then NOT", "OR, then NOT", "NAND, then NOT"], 1, "XOR gives 1 when the socks are different. NOT inverts it. So you get 1 when they are the same.", title="Job 1 of 5: make a plan", project=True),
    learn("Look at the plan", "<p>The plan has two gates. Read its parts:<br><code>X = NOT (A XOR B)</code></p>"
          "<ul><li><strong>First gate:</strong> A XOR B. It asks: are they different? Its output is P.</li><li><strong>Last gate:</strong> NOT. It inverts P. Now it asks: are they the same?</li></ul>"
          "<p>Check one row. When A is 1 and B is 1, 1 XOR 1 is 0. Then NOT 0 is 1. Two striped socks match!</p>", image=img("pairs-parts-not-xor", "s2-parts-7"), cheat=[{"code": "NOT (A XOR B)", "say": "1 when the inputs are the same"}]),
    table("Fill in P first, then X. P asks: are the socks different? X asks: do they match?", "NOT (L XOR R)", "P is 1 in rows 01 and 10. X is the opposite: 1, 0, 0, 1.", work=["L XOR R"], title="Job 2 of 5: test the plan on paper", project=True),
    write_expr("Write the expression for the match checker. The inputs are L and R. Use XOR and NOT.", "NOT (L XOR R)", "XOR is the first gate, so L XOR R goes in brackets. NOT goes in front. So X = NOT (L XOR R).", title="Job 3 of 5: write the expression", project=True),
    build("Job 4 of 5: build the machine", "<p>Build your circuit:<br><code>X = NOT (L XOR R)</code></p>" + SOCKS + "<p>When it works, try all four pairs of socks.</p>",
          "NOT (L XOR R)", "Join L and R to an XOR gate. Then join the XOR gate to a NOT gate.", gates=("AND", "OR", "NOT", "XOR"), most=2, scene="socks", project=True),
    build("Job 5 of 5: a second machine", "<p>Glitch has eaten the wire after the XOR gate! So the NOT gate cannot go there.</p><p>Put NOT <strong>before</strong> the XOR gate, on input R:<br><code>X = L XOR (NOT R)</code></p>"
          "<ol><li>Build the brackets first.</li><li>Join L and the NOT gate to the XOR gate.</li><li>Join the XOR gate to X.</li></ol><p>Then compare. Is it equivalent to your first machine?</p>",
          "L XOR (NOT R)", "Only R goes through the NOT gate. L goes straight to the XOR gate.", gates=("AND", "OR", "NOT", "XOR"), most=2, scene="socks", project=True),
    quiz("Both machines give 1, 0, 0, 1 in column X. What does this mean?", ["They are equivalent", "One of them is wrong", "They have the same expression", "They need three inputs"], 3, "They give the same output in every row. So they are equivalent, even with NOT in a different place."),
    build("Bonus: Odd Sock Day", "<p>Today is Odd Sock Day! Add a switch, <strong>S</strong>, so that the machine can do two jobs.</p>"
          "<ul><li><strong>S = 1:</strong> a normal day. X = 1 when the socks match.</li><li><strong>S = 0:</strong> Odd Sock Day. X = 1 when the socks are different.</li></ul>"
          "<p>L XOR R finds different socks. When S is 1, you must invert it. Which gate can be a flip switch?</p>",
          "(L XOR R) XOR S", "XOR with 1 inverts a signal. So join L XOR R and S to a second XOR gate.", most=2, scene="oddsocks", optional=True),
    remember(27, "Every sock has a friend again. Computers use this circuit too. It checks if two bits are the same.")]},
]

if __name__ == "__main__":
    for job in LESSONS[-1]["steps"]:   # job 5 must have NOT before the gate, so the circuit has to be the one in the expression
        if job["title" if "title" in job else "type"].startswith("Job 5"):
            job["checks"].append({"type": "given", "label": "Has NOT on input R, before the XOR gate", "fail": "The gates are not in the right place."})
    save2(2, LESSONS)
