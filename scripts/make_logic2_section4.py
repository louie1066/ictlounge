"""Builds content/logic-course-2/section-4.json (Logic Gates Advanced, Section 4 Bigger Circuits). Run: python3 scripts/make_logic2_section4.py
Helpers and the lists T2, REM2 and ALT2 come from make_logic2_section1.py; this file adds to the lists (Remember boxes 41 to 44).
Diagrams: section_4a() in scripts/make_logic2_diagrams.py. Cards, stories and Glitch were approved by Mark (claude/logic-gates-advanced-section4-proposal.md).
Lessons 1 to 4 are PR 9a. Lessons 5 and 6 (two outputs), the notes and the worksheet are PR 9b.
RULE for circuits with two or more gates (Mark, 24 Dec 2026): before the task, show the parts of the expression and what the brackets do, a worked
example of circuit to expression, a worked example of expression to circuit, and the truth table column by column.
Lessons 1 and 2 are exam content, so tasks ask for the circuit "as given". Lessons 3 and 4 are extra: any circuit of NAND gates with the right output passes.
A phone fits about 30 characters in a code box, so a long expression has a line break before its last gate."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_logic2_section1 as first   # noqa: E402
import make_logic2_section3 as threes   # noqa: E402,F401   (its lines are in ALT2 too)
from make_logic2_section1 import ALT2, REM2, T2, fill, glitch, img, key, learn, live, only_table, plain, predict, quiz, remember, rows_table, save2, table, values   # noqa: E402,F401
from make_logic2_section3 import build, write_expr   # noqa: E402

T2.update({
    "Middle gate": {"word": "Middle gate", "say": "Our own name, not an exam word, for a gate between a first gate and the last gate.", "eg": "NAND in ((A XOR B) NAND C) XOR (NOT B)"},
    "Trace": {"word": "Trace", "say": "To follow the signals through a circuit, one gate at a time.", "eg": "Check P, then Q, then R, then X"},
    "Universal gate": {"word": "Universal gate", "say": "A gate that can make all the other gates. NAND is one.", "eg": "A NAND A = NOT A"},
    "Shared gate": {"word": "Shared gate", "say": "Our own name, not an exam word, for a gate whose output goes to two gates. Draw it once.", "eg": "A NAND B in the XOR circuit"},
})
REM2.update({
    41: ["Start with the brackets inside the brackets.", "Four gates need three working columns: P, Q and R.", "Fill in X last."],
    42: ["Test every row, not only the first one.", "In a wrong row, check P, then Q, then R.", "The first wrong column shows you where to look."],
    43: ["Join both inputs of a NAND gate to the same signal, and you get NOT.", "NAND can make every other gate."],
    44: ["XOR needs four NAND gates.", "A shared gate is written twice, but drawn once."],
})

FOUR1 = "((A XOR B) NAND C) XOR (NOT B)"
FOUR2 = "((A XOR B) OR C) NAND (NOT A)"
OR_NAND = "(A NAND A) NAND (B NAND B)"
AND_NAND = "(A NAND B) NAND (A NAND B)"
XOR_NAND = "(A NAND (A NAND B)) NAND (B NAND (A NAND B))"
WORK1 = ["A XOR B", "(A XOR B) NAND C", "NOT B"]
WORK2 = ["A XOR B", "(A XOR B) OR C", "NOT A"]
WORK4 = ["A NAND B", "A NAND (A NAND B)", "B NAND (A NAND B)"]


def four_alts(n, expr, gates):
    """The alt text of the four diagrams of a circuit in this section. gates: [(name of the column, expression, short form)], X last. The columns are worked out here."""
    col = lambda e: ", ".join(str(first.basic.run(first.basic.tree(e), v)) for v, _ in values(expr))
    each = " ".join(f"Gate {k} is {c} = {short}." for k, (c, _, short) in enumerate(gates, 1))
    ALT2.update({
        f"s4-parts-{n}": f"The expression X = {expr} on two lines, with a line under each pair of brackets. {each} The last gate gives X.",
        f"s4-table-{n}": f"The truth table for X = {expr}, one colour for each column. " + " ".join(f"Column {c}, {short}: {col(e)}." for c, e, short in gates),
        f"s4-expr-{n}": f"A circuit with {len(gates)} gates, numbered 1 to {len(gates)}. Below, one step for each gate. " + " ".join(f"Gate {k} is ({e})." for k, (_, e, _) in enumerate(gates[:-1], 1)) + f" The last gate joins the parts, so X = {expr}.",
        f"s4-circuit-{n}": f"The circuit for X = {expr}, drawn in {2 if len(gates) == 3 else 3} steps. The first gates come first, then the gates that use them, and the last gate joins to X.",
    })


four_alts(1, FOUR1, [("P", "A XOR B", "A XOR B"), ("Q", "(A XOR B) NAND C", "P NAND C"), ("R", "NOT B", "NOT B"), ("X", FOUR1, "Q XOR R")])
four_alts(2, FOUR2, [("P", "A XOR B", "A XOR B"), ("Q", "(A XOR B) OR C", "P OR C"), ("R", "NOT A", "NOT A"), ("X", FOUR2, "Q NAND R")])
four_alts(3, OR_NAND, [("P", "A NAND A", "A NAND A"), ("Q", "B NAND B", "B NAND B"), ("X", OR_NAND, "P NAND Q")])
four_alts(4, XOR_NAND, [("P", "A NAND B", "A NAND B"), ("Q", "A NAND (A NAND B)", "A NAND P"), ("R", "B NAND (A NAND B)", "B NAND P"), ("X", XOR_NAND, "Q NAND R")])
ALT2.update({
    "s4-middle": f"The circuit for X = {FOUR1}. The XOR gate on the left and the NOT gate are first gates: their inputs come only from the letters. The NAND gate has a yellow box. It is the middle gate: its inputs come from the first XOR gate and from C. The last XOR gate gives X.",
    "s4-trace": "Glitch\u2019s circuit with four numbered gates, and a small table for the row where A, B and C are all 0. P must be 0, but Glitch has 1. Q must be 0, but Glitch has 1. R is 1 in both. X must be 1, but Glitch has 0. P is the first wrong column, so the mistake is in gate 1.",
    "s4-not": "One NAND gate with both inputs joined to A. In the truth table for NAND, the rows 0, 1 and 1, 0 are crossed out, because both inputs are always the same. The rows that are left say that 0 gives 1, and 1 gives 0. So the output is NOT A.",
    "s4-three": "Three circuits made only of NAND gates. NOT uses one gate, with both inputs joined to A. AND uses two gates: the first takes A and B, and its output goes to both inputs of the second. OR uses three gates: one for A, one for B, and one that joins them.",
    "s4-shared": "The XOR circuit made of four NAND gates. The first gate, A NAND B, is purple. A red ring shows the dot where its output splits and goes to two gates. Below, the expression has A NAND B in it twice. Both are the same gate.",
})

BROOM = "<p>What each letter means:</p>" + key("C = 1 when the cat is on the broom.", "R = 1 when it is raining.", "W = 1 when the witch is on the broom.", "X = 1 when the broom flies.")
KRAKEN = "<p>What each letter means:</p>" + key("D = 1 when the drum plays.", "F = 1 when the flute plays.", "S = 1 when a ship comes.", "X = 1 when the kraken stays asleep.")
DOG = "<p>What each letter means:</p>" + key("C = 1 when you call the dog.", "P = 1 when you pat the dog.", "X = 1 when he wags his tail.")
SEESAW = "<p>What each letter means:</p>" + key("L = 1 when the left panda sits on the see-saw.", "R = 1 when the right panda sits on the see-saw.", "X = 1 when the see-saw tips.")
NAND_ONLY = ("NAND",)
EXTRA = "<p><strong>This lesson is extra.</strong> It goes further than the Cambridge IGCSE exam (0478).</p>"

LESSONS = [
 {"id": "four-gates", "title": "Four Gates, Step by Step", "summary": "Work with brackets inside brackets. Read, write and build a circuit with four gates, one gate at a time.", "steps": [
    learn("A gate in the middle", "<p>This circuit has four gates. Do not worry. You still work on only one gate at a time.</p><!--term-->"
          "<p>Here the NAND gate must wait. It needs the output of the first XOR gate.</p><p>So the order is always: first gates, middle gate, last gate.</p>",
          terms=[T2["Middle gate"]], image=img("bigger-middle-gate", "s4-middle"), cheat=[{"code": "First, middle, last", "say": "The order to work out the gates"}]),
    learn("The parts of the expression", "<p>This expression has <strong>brackets inside brackets</strong>:<br><code>X = ((A XOR B) NAND C)</code><br><code>XOR (NOT B)</code></p>"
          "<ul><li><strong>Gate 1, column P:</strong> A XOR B. It is in the inside brackets, so do it first.</li><li><strong>Gate 2, column Q:</strong> P NAND C.</li><li><strong>Gate 3, column R:</strong> NOT B.</li><li><strong>Last gate, column X:</strong> Q XOR R.</li></ul>"
          "<p>If you move the brackets, the answer changes. Try A = 0, B = 0 and C = 0:</p>"
          "<ul><li><code>((A XOR B) NAND C)</code><br><code>XOR (NOT B)</code><br>P is 0, Q is 1 and R is 1. 1 XOR 1 is <strong>0</strong>.</li><li><code>(A XOR B)</code><br><code>NAND (C XOR (NOT B))</code><br>0 XOR 1 is 1. 0 NAND 1 is <strong>1</strong>.</li></ul>",
          image=img("bigger-parts-xor-nand-xor-not", "s4-parts-1"), cheat=[{"code": "((A XOR B) NAND C)", "say": "Do the inside brackets first"}]),
    learn("One column at a time", "<p>Write the headings: A, B, C, P, Q, R, X. Write the inputs, from 000 to 111. Then:</p>"
          "<ol><li><strong>Column P.</strong> Look at A and B. Write 1 when they are different.</li><li><strong>Column Q.</strong> Look at P and C. Write 0 only when both are 1.</li><li><strong>Column R.</strong> Write the opposite of B.</li><li><strong>Column X.</strong> Look at Q and R only. Write 1 when they are different.</li></ol>"
          "<p>Read row 3: \u201cWhen A is 0, B is 1 and C is 0, P is 1, Q is 1, R is 0 and X is 1.\u201d</p>", image=img("bigger-table-xor-nand-xor-not", "s4-table-1")),
    learn("Worked example: show your working", "<p><strong>Exam-style question (4 marks):</strong><br><code>X = ((A XOR B) NAND C)</code><br><code>XOR (NOT B)</code><br>A is 1, B is 0 and C is 1. Work out X. Show your working.</p>"
          "<ol><li><strong>Inside brackets:</strong> 1 XOR 0 is 1. Write P = 1. (1 mark)</li><li><strong>Middle gate:</strong> 1 NAND 1 is 0. Write Q = 0. (1 mark)</li><li><strong>NOT gate:</strong> NOT 0 is 1. Write R = 1. (1 mark)</li><li><strong>Last gate:</strong> 0 XOR 1 is 1. Write X = 1. (1 mark)</li></ol>"
          "<p>If one step goes wrong, you can still get marks for the others. So write every step.</p>"),
    learn("Try the switches", "<p>Leave <strong>A</strong> and <strong>B</strong> off. Tap <strong>C</strong>. The lamp stays off.</p><p>Now turn on <strong>B</strong>, and tap C again. The lamp does the opposite of C.</p>", circuit=live(FOUR1, work=WORK1)),
    quiz("A circuit has four gates. The last gate gives X. How many working columns do you need?", ["3", "2", "4", "8"], 1, "Each gate before X gets a working column. Four gates, less the last one, is 3: P, Q and R."),
    quiz("A is 1, B is 1 and C is 0. What is X?", ["1", "0", "2", "110"], 3, "P = 1 XOR 1, so P is 0. Q = 0 NAND 0, so Q is 1. R = NOT 1, so R is 0. X = 1 XOR 0, so X is 1.", title="Predict, then switch on", circuit=predict(FOUR1, A=1, B=1, C=0)),
    learn("Worked example: from circuit to expression", "<p>Write one gate at a time. Put brackets around each gate before you use it again.</p>"
          "<ol><li><strong>Gate 1</strong> takes A and B. It is XOR: (A XOR B).</li><li><strong>Gate 2</strong> takes gate 1 and C. It is NAND. Keep the brackets, and add new ones: ((A XOR B) NAND C).</li><li><strong>Gate 3</strong> takes B. It is NOT: (NOT B).</li>"
          "<li><strong>Gate 4</strong> is XOR. It joins gates 2 and 3:<br><code>X = ((A XOR B) NAND C)</code><br><code>XOR (NOT B)</code></li></ol>",
          image=img("bigger-to-expression-xor-nand-xor-not", "s4-expr-1"), cheat=[{"code": "Brackets", "say": "Put them around each gate before you use it again"}]),
    write_expr("Write the expression for this circuit. Start with the gate that takes D and E.", "((D OR E) NAND F) AND (NOT D)", "Gate 1 is (D OR E). Gate 2 takes gate 1 and F, so it is ((D OR E) NAND F). Gate 3 is (NOT D). The last gate is AND.", circuit=plain("((D OR E) NAND F) AND (NOT D)", unnamed=True)),
    table("Fill in P, Q, R and X for X = ((A NOR B) OR C) XOR (NOT A). The first two rows are done for you.", "((A NOR B) OR C) XOR (NOT A)", "Q is 1 when P or C is 1. R is the opposite of A. X is 1 when Q and R are different: rows 010, 101 and 111.", work=["A NOR B", "(A NOR B) OR C", "NOT A"], given=2),
    learn("Worked example: from expression to circuit", "<p>Build the circuit for this expression:<br><code>X = ((A XOR B) NAND C)</code><br><code>XOR (NOT B)</code></p>"
          "<ol><li><strong>Count the gate words.</strong> XOR, NAND, XOR and NOT are four gates.</li><li><strong>First gates.</strong> Add XOR for A and B. Add NOT for B. So B goes to two gates.</li><li><strong>Middle gate.</strong> Add NAND. Join the first XOR gate and C to it.</li><li><strong>Last gate.</strong> Add the second XOR gate. Join NAND and NOT to it. Then join it to X.</li></ol>",
          image=img("bigger-to-circuit-xor-nand-xor-not", "s4-circuit-1")),
    fill("Tap the words to finish each line.", ["X = ((A XOR B) NAND C) XOR (NOT B)", "P = [[A XOR B]]", "Q = [[P NAND C]]", "R = [[NOT B]]", "X = [[Q XOR R]]"], ["B NAND C", "P XOR Q", "NOT C"], "The inside brackets are P. The middle gate uses P. The last gate uses Q and R."),
    build("Build it: four gates", "<p>Build this circuit as given:<br><code>X = ((A AND B) NOR C)</code><br><code>OR (NOT A)</code></p><ol><li>Start with the inside brackets.</li><li>Join that gate and C to the middle gate.</li><li>Add the NOT gate.</li><li>Join the last two parts, and join the last gate to X.</li></ol>",
          "((A AND B) NOR C) OR (NOT A)", "AND is in the inside brackets. NOR is the middle gate. OR is the last gate.", given=True, most=4),
    build("Find the mistake: the middle gate", glitch("It is in the middle. Nobody looks in the middle!") + "<p>This circuit must do<br><strong>X = ((A XOR B) NAND C) XOR (NOT B)</strong>.<br>But four rows are wrong.</p>"
          "<ol><li>Read the expression. Which gate is in the middle?</li><li>Find the middle gate on the board. What is its name?</li><li>Change it to the right gate.</li></ol>",
          FOUR1, "The gate that takes the first XOR gate and C must be NAND.", start="((A XOR B) NOR C) XOR (NOT B)", given=True, most=4,
          steps=["1. Tap the NOR gate, then tap Delete.", "2. Tap NAND to add a NAND gate.", "3. Join XOR gate 1 and C to the NAND gate.", "4. Join the NAND gate to the last XOR gate."]),
    build("Your turn: the magic broom", "<p>A magic broom flies when <strong>both</strong> of these are true:</p><ul><li><strong>only one</strong> rider is on it, <strong>and</strong></li><li>it is <strong>not</strong> raining, <strong>or</strong> the witch is on it.</li></ul><p>The witch has an umbrella. The cat does not!</p>" + BROOM
          + "<p>Find the gates:</p><ul><li>\u201cOnly one rider\u201d is C XOR W.</li><li>\u201cNot raining\u201d is NOT R. Then join it to W with OR.</li><li>\u201cBoth\u201d means AND. It is the last gate.</li></ul><p>Build the circuit. Can the cat fly alone?</p>",
          "(C XOR W) AND ((NOT R) OR W)", "Join C and W to XOR. Join R to NOT. Join NOT and W to OR. Then join XOR and OR to AND.", scene="broom", most=4),
    remember(41, "You can work with four gates. Hold on to your hat!")]},

 {"id": "find-the-mistake", "title": "Find the Mistake in a Big Circuit", "summary": "Use a wrong row to find which gate, bracket or wire is wrong in a circuit with four gates.", "steps": [
    learn("Do not guess. Trace!", "<p>A big circuit has one small mistake. How do you find it?</p><p>Do not change gates and hope. Use a wrong row, and follow the signals.</p><!--term-->"
          "<p>In the picture, Glitch changed one gate. Column P is the first column that is wrong. So the mistake is in gate 1.</p>",
          terms=[T2["Trace"]], image=img("bigger-trace-a-row", "s4-trace"), cheat=[{"code": "Trace", "say": "Check P, then Q, then R, then X"}]),
    learn("The parts of the expression", "<p>To find a mistake, you must know what is right. This is the right expression:<br><code>X = ((A XOR B) OR C)</code><br><code>NAND (NOT A)</code></p>"
          "<ul><li><strong>Gate 1, column P:</strong> A XOR B, in the inside brackets.</li><li><strong>Gate 2, column Q:</strong> P OR C.</li><li><strong>Gate 3, column R:</strong> NOT A.</li><li><strong>Last gate, column X:</strong> Q NAND R.</li></ul>"
          "<p>One bracket in the wrong place makes a different circuit. Try A = 0, B = 1 and C = 0:</p>"
          "<ul><li><code>((A XOR B) OR C)</code><br><code>NAND (NOT A)</code><br>P is 1, Q is 1 and R is 1. 1 NAND 1 is <strong>0</strong>.</li><li><code>(A XOR B)</code><br><code>OR (C NAND (NOT A))</code><br>0 NAND 1 is 1. 1 OR 1 is <strong>1</strong>.</li></ul>",
          image=img("bigger-parts-xor-or-nand-not", "s4-parts-2")),
    learn("The right table", "<p>Write the truth table for the expression first. It shows what every column <strong>must</strong> be.</p>"
          "<ol><li><strong>Column P.</strong> Write 1 when A and B are different.</li><li><strong>Column Q.</strong> Write 1 when P or C is 1.</li><li><strong>Column R.</strong> Write the opposite of A.</li><li><strong>Column X.</strong> Write 0 only when Q and R are both 1.</li></ol>"
          "<p>Read row 5: \u201cWhen A is 1, B is 0 and C is 0, P is 1, Q is 1, R is 0 and X is 1.\u201d</p>", image=img("bigger-table-xor-or-nand-not", "s4-table-2")),
    learn("Worked example: from circuit to expression", "<p>Read the circuit back as an expression. Then compare it with the right one, gate by gate.</p>"
          "<ol><li><strong>Gate 1:</strong> (A XOR B).</li><li><strong>Gate 2</strong> takes gate 1 and C: ((A XOR B) OR C).</li><li><strong>Gate 3:</strong> (NOT A).</li><li><strong>Gate 4</strong> has a flat back and a small circle. It is NAND:<br><code>X = ((A XOR B) OR C)</code><br><code>NAND (NOT A)</code></li></ol>",
          image=img("bigger-to-expression-xor-or-nand-not", "s4-expr-2")),
    learn("Four steps to find a mistake", "<ol><li><strong>Count</strong> the gate words in the expression. Count the gates in the circuit.</li><li><strong>Compare</strong> each gate and each wire with the expression.</li><li><strong>Test</strong> every row. Write down a row where X is wrong.</li><li><strong>Trace</strong> that row. Check P, then Q, then R. The first wrong column shows where the mistake is.</li></ol>"
          "<p>If P, Q and R are all right, then the mistake is in the last gate.</p>", cheat=[{"code": "Count, compare, test, trace", "say": "Four steps to find a mistake"}]),
    learn("Three kinds of mistake", "<p>Most mistakes in big circuits are one of these three.</p>"
          + rows_table(("Mistake", "What you see"), ("Wrong gate", "The wires are right, but one gate has the wrong name"), ("Lost bracket", "The gates are right, but they are joined in the wrong order"), ("Swapped wire", "The gates are right, but one wire starts at the wrong letter"))),
    learn("Worked example: trace one row", "<p><strong>Exam-style question (3 marks):</strong> This circuit must do<br><code>X = ((A XOR B) OR C)</code><br><code>NAND (NOT A)</code><br>It gives the wrong output when A, B and C are all 0. Find the mistake.</p>"
          "<ol><li><strong>Work out what must be there.</strong> 0 XOR 0 is 0, so P must be 0. (1 mark)</li><li><strong>Look at the circuit.</strong> 0 NOR 0 is 1, so its P is 1. (1 mark)</li><li><strong>Name the mistake.</strong> Gate 1 is NOR. It must be XOR. (1 mark)</li></ol>",
          circuit=plain("((A NOR B) OR C) NAND (NOT A)", work=["A NOR B", "(A NOR B) OR C", "NOT A"])),
    learn("Try the switches", "<p>This is the right circuit. The lamp is off in only three rows. Can you find them?</p><p>Here is a clue: leave <strong>A</strong> off.</p>", circuit=live(FOUR2, work=WORK2)),
    quiz("You trace a wrong row. P is right, but Q is wrong. Q is P OR C. Where is the mistake?", ["In the gate that gives Q", "In the gate that gives P", "In the last gate", "In the truth table"], 2, "Q is the first wrong column. So look at the gate that gives Q, and at its wires."),
    quiz("A is 0, B is 0 and C is 1. What is X in the right circuit?", ["0", "1", "2", "001"], 0, "P = 0 XOR 0, so P is 0. Q = 0 OR 1, so Q is 1. R = NOT 0, so R is 1. X = 1 NAND 1, so X is 0.", title="Predict, then switch on", circuit=predict(FOUR2, A=0, B=0, C=1)),
    write_expr("Write the expression for this circuit. Name each gate from its symbol.", "((D NAND E) XOR F) OR (NOT D)", "Gate 1 is (D NAND E). Gate 2 takes gate 1 and F, so it is ((D NAND E) XOR F). Gate 3 is (NOT D). The last gate is OR.", circuit=plain("((D NAND E) XOR F) OR (NOT D)", unnamed=True)),
    table("Fill in P, Q, R and X for X = ((A OR B) AND C) XOR (NOT B). The first two rows are done for you.", "((A OR B) AND C) XOR (NOT B)", "Q is 1 only when P and C are both 1. R is the opposite of B. X is 1 when Q and R are different.", work=["A OR B", "(A OR B) AND C", "NOT B"], given=2),
    learn("Worked example: from expression to circuit", "<p>To mend a circuit, you must know how to build the right one:<br><code>X = ((A XOR B) OR C)</code><br><code>NAND (NOT A)</code></p>"
          "<ol><li><strong>First gates.</strong> XOR takes A and B. NOT takes A.</li><li><strong>Middle gate.</strong> OR takes the XOR gate and C.</li><li><strong>Last gate.</strong> NAND takes the OR gate and the NOT gate. Join it to X.</li></ol>",
          image=img("bigger-to-circuit-xor-or-nand-not", "s4-circuit-2")),
    fill("Tap the words to finish each line.", ["Find a row where X is [[wrong]].", "Check column [[P]] first.", "The [[first]] wrong column", "shows where the mistake is.", "P, Q and R are all right?", "Then look at the [[last]] gate."], ["right", "X", "biggest"], "Trace from the inputs to the output. Stop at the first wrong column."),
    build("Mistake 1 of 3: a wrong gate", glitch("Three mistakes today! This one is my favourite.") + "<p>All three circuits must do<br><strong>X = ((A XOR B) OR C) NAND (NOT A)</strong>.</p><p>In this one, rows 000 and 010 are wrong.</p>"
          "<ol><li>Trace row 000. What must P be?</li><li>Which gate gives P?</li><li>Change that gate.</li></ol>",
          FOUR2, "P must be A XOR B. Look at the gate that takes A and B.", start="((A NOR B) OR C) NAND (NOT A)", given=True, most=4,
          steps=["1. Tap the NOR gate, then tap Delete.", "2. Tap XOR to add an XOR gate.", "3. Join A and B to the XOR gate.", "4. Join the XOR gate to the OR gate."]),
    build("Mistake 2 of 3: a lost bracket", glitch("I found a bracket on the floor. I put it back... somewhere.") + "<p>This circuit has the right four gates. But it must do<br><strong>X = ((A XOR B) OR C) NAND (NOT A)</strong>.<br>Rows 010 and 011 are wrong.</p>"
          "<ol><li>Read the circuit as an expression. Which gate is last?</li><li>Which gate <strong>must</strong> be last?</li><li>Join the OR gate and the NAND gate in the right order.</li></ol>",
          FOUR2, "OR takes the XOR gate and C. NAND is the last gate, so it takes the OR gate and the NOT gate.", start="(A XOR B) OR (C NAND (NOT A))", given=True, most=4,
          steps=["1. Tap the OR gate, then tap Delete. Do the same with the NAND gate.", "2. Tap OR to add an OR gate. Join the XOR gate and C to it.", "3. Tap NAND to add a NAND gate. Join the OR gate and the NOT gate to it.", "4. Join the NAND gate to X."]),
    build("Mistake 3 of 3: a swapped wire", glitch("A and B looked bored. So they changed places.") + "<p>The gates are right, and they are in the right order. But one wire starts at the wrong letter. The circuit must do<br><strong>X = ((A XOR B) OR C) NAND (NOT A)</strong>.</p>"
          "<ol><li>Four rows are wrong: 010, 011, 100 and 101.</li><li>Trace row 010. P and Q are right. Is R right?</li><li>Move the wire to the right letter.</li></ol>",
          FOUR2, "R must be NOT A. Follow the wire of the NOT gate back to its letter.", start="((A XOR B) OR C) NAND (NOT B)", given=True, most=4,
          steps=["1. Tap the dot of A.", "2. Tap the dot on the left of the NOT gate. The wire from B goes away."]),
    build("Your turn: the kraken", glitch("Shhh! I only moved one tiny wire.") + "<p>A kraken sleeps in the bay. He stays asleep when <strong>neither</strong> of these is true:</p><ul><li>the drum <strong>and</strong> the flute play together (a party!), <strong>nor</strong></li><li>a ship comes <strong>and</strong> the flute does <strong>not</strong> play. The flute is his lullaby.</li></ul>" + KRAKEN
          + "<p>The circuit must do<br><code>X = (D AND F)</code><br><code>NOR ((NOT F) AND S)</code></p><p>What to do:</p><ol><li>Rows 011 and 101 are wrong. Trace row 011.</li><li>Find the wire that starts at the wrong letter.</li><li>Mend it. Then play the kraken a lullaby!</li></ol>",
          "(D AND F) NOR ((NOT F) AND S)", "Read the expression again. Which letter goes to the NOT gate?", start="(D AND F) NOR ((NOT D) AND S)", scene="kraken", given=True, most=4,
          steps=["1. Tap the dot of F.", "2. Tap the dot on the left of the NOT gate. The wire from D goes away."]),
    remember(42, "You can find any mistake that Glitch makes. Shhh, the kraken is asleep.")]},

 {"id": "nand-makes-every-gate", "title": "Extra: NAND Makes NOT, AND and OR", "summary": "Use only NAND gates to make NOT, AND and OR, and find out why NAND is called a universal gate.", "steps": [
    learn("A box of NAND gates", EXTRA + "<p>Glitch ate every gate in the workshop, except one box. The box has only NAND gates in it.</p><p>Is that a problem? No! NAND gates can do every job.</p><!--term-->",
          terms=[T2["Universal gate"]], image=img("bigger-three-from-nand", "s4-three"), cheat=[{"code": "NAND", "say": "A universal gate: it can make all the others"}]),
    learn("NOT from one NAND gate", "<p>Join <strong>both</strong> inputs of a NAND gate to A:<br><code>X = A NAND A</code></p>"
          "<p>Now the two inputs are always the same. So only two rows of the NAND table can happen: 0, 0 and 1, 1.</p><ul><li>A is 0: 0 NAND 0 is <strong>1</strong>.</li><li>A is 1: 1 NAND 1 is <strong>0</strong>.</li></ul><p>The output is the opposite of A. That is NOT.</p>",
          image=img("bigger-not-from-nand", "s4-not"), cheat=[{"code": "A NAND A", "say": "The same as NOT A"}]),
    learn("Try the switch", "<p>Tap <strong>A</strong>. The wire splits at a dot, so both inputs of the gate change together.</p><p>The lamp always does the opposite of A.</p>", circuit=live("A NAND A")),
    quiz("Both inputs of a NAND gate are joined to B. Which gate does it act like?", ["NOT", "AND", "OR", "XOR"], 2, "B NAND B gives 1 when B is 0, and 0 when B is 1. So it gives the opposite of B."),
    learn("AND from two NAND gates", "<p>NAND is AND, then NOT. Add another NOT, and you get AND again. The second NOT is also a NAND gate:<br><code>X = (A NAND B)</code><br><code>NAND (A NAND B)</code></p>"
          "<ul><li><strong>Gate 1, column P:</strong> A NAND B.</li><li><strong>Gate 2, column X:</strong> P NAND P. That is NOT P.</li></ul><p>A NAND B is in the expression twice. But it is only <strong>one</strong> gate in the circuit. Its output goes to both inputs of gate 2.</p>"
          "<p>Read the last row: \u201cWhen A is 1 and B is 1, P is 0 and X is 1.\u201d</p>", circuit=plain(AND_NAND, table=True, work=["A NAND B"]), cheat=[{"code": "P NAND P", "say": "The same as NOT P"}]),
    learn("OR from three NAND gates: the parts", "<p>For OR you need three gates:<br><code>X = (A NAND A)</code><br><code>NAND (B NAND B)</code></p>"
          "<ul><li><strong>Gate 1, column P:</strong> A NAND A. That is NOT A.</li><li><strong>Gate 2, column Q:</strong> B NAND B. That is NOT B.</li><li><strong>Last gate, column X:</strong> P NAND Q.</li></ul>"
          "<p>The brackets are important here too. Move them, and try A = 0 and B = 0:</p>"
          "<ul><li><code>(A NAND A)</code><br><code>NAND (B NAND B)</code><br>P is 1 and Q is 1. 1 NAND 1 is <strong>0</strong>.</li><li><code>A NAND</code><br><code>(A NAND (B NAND B))</code><br>0 NAND 1 is 1. Then 0 NAND 1 is <strong>1</strong>.</li></ul>",
          image=img("bigger-parts-or-from-nand", "s4-parts-3")),
    learn("One column at a time", "<ol><li><strong>Column P.</strong> Write the opposite of A.</li><li><strong>Column Q.</strong> Write the opposite of B.</li><li><strong>Column X.</strong> Look at P and Q. Write 0 only when both are 1.</li></ol>"
          "<p>Column X is 0, 1, 1, 1. That is OR!</p><p>Read row 2: \u201cWhen A is 0 and B is 1, P is 1, Q is 0 and X is 1.\u201d</p>", image=img("bigger-table-or-from-nand", "s4-table-3")),
    learn("Try the switches", "<p>Leave both switches off. P and Q are both 1, so the lamp is off.</p><p>Now tap <strong>A</strong> or <strong>B</strong>. One switch is enough to turn the lamp on.</p>", circuit=live(OR_NAND, work=["A NAND A", "B NAND B"])),
    quiz("A is 1 and B is 0. What is X?", ["1", "0", "2", "10"], 3, "P = 1 NAND 1, so P is 0. Q = 0 NAND 0, so Q is 1. X = 0 NAND 1, so X is 1.", title="Predict, then switch on", circuit=predict(OR_NAND, A=1, B=0)),
    learn("Worked example: from circuit to expression", "<p>All the gates have the same name. So use the numbers to tell them apart.</p>"
          "<ol><li><strong>Gate 1:</strong> both wires come from A. Write (A NAND A).</li><li><strong>Gate 2:</strong> both wires come from B. Write (B NAND B).</li><li><strong>Gate 3</strong> joins gates 1 and 2:<br><code>X = (A NAND A)</code><br><code>NAND (B NAND B)</code></li></ol>",
          image=img("bigger-to-expression-or-from-nand", "s4-expr-3")),
    write_expr("Write the expression for this circuit. Both gates are NAND gates.", "(D NAND D) NAND E", "Both inputs of gate 1 come from D: (D NAND D). Gate 2 takes gate 1 and E. So X = (D NAND D) NAND E.", circuit=plain("(D NAND D) NAND E", unnamed=True)),
    table("Fill in P and X for X = (A NAND B) NAND (A NAND B). P is A NAND B. X is P NAND P.", AND_NAND, "P is 1, 1, 1, 0. X is the opposite of P: 0, 0, 0, 1. That is AND.", work=["A NAND B"]),
    learn("Worked example: from expression to circuit", "<p>Build the circuit for this expression:<br><code>X = (A NAND A)</code><br><code>NAND (B NAND B)</code></p>"
          "<ol><li><strong>Gate 1.</strong> Add a NAND gate. Join A to its top dot. Then join A to its bottom dot too.</li><li><strong>Gate 2.</strong> Add another NAND gate. Join B to both of its dots.</li><li><strong>Last gate.</strong> Add a third NAND gate. Join gates 1 and 2 to it. Then join it to X.</li></ol>",
          image=img("bigger-to-circuit-or-from-nand", "s4-circuit-3")),
    fill("Tap the words to finish each line.", ["NOT needs [[1]] NAND gate.", "AND needs [[2]] NAND gates.", "OR needs [[3]] NAND gates.", "NAND is a [[universal]] gate."], ["8", "last", "6"], "One gate for NOT, two for AND and three for OR. A universal gate can make all the others."),
    build("Build it: AND from NAND", "<p>You have only NAND gates. Make a circuit that works like <strong>A AND B</strong>:<br><code>X = (A NAND B)</code><br><code>NAND (A NAND B)</code></p><ol><li>Add a NAND gate. Join A and B to it.</li><li>Add a second NAND gate.</li><li>Join the first gate to <strong>both</strong> dots of the second gate.</li><li>Join the second gate to X.</li></ol>",
          AND_NAND, "The second NAND gate must work like NOT. So both of its inputs come from the first gate.", gates=NAND_ONLY, most=2,
          steps=["1. Tap NAND to add a NAND gate.", "2. Join A and B to NAND gate 1.", "3. Tap NAND to add another NAND gate.", "4. Join NAND gate 1 to the top dot of NAND gate 2. Then join it to the bottom dot too.", "5. Join NAND gate 2 to X."]),
    build("Find the mistake: a missing gate", glitch("One gate followed me home. Can I keep it?") + "<p>This circuit must work like OR:<br><strong>X = (A NAND A) NAND (B NAND B)</strong>.<br>But rows 00 and 01 are wrong.</p>"
          "<ol><li>Count the gates in the expression. Count the gates on the board.</li><li>Which letter goes straight to the last gate?</li><li>Add the missing gate.</li></ol>",
          OR_NAND, "B needs its own NAND gate. Join B to both of its dots.", gates=NAND_ONLY, start="(A NAND A) NAND B", most=3,
          steps=["1. Tap NAND to add a NAND gate.", "2. Join B to the top dot of the new gate. Then join B to its bottom dot too.", "3. Join the new gate to the bottom dot of the last gate. The old wire goes away."]),
    build("Your turn: the robot dog", "<p>The robot dog is broken, and you have only NAND gates. Mend him! He wags his tail when you call him <strong>or</strong> pat him.</p>" + DOG
          + "<p>What to do:</p><ol><li>Make an OR circuit from three NAND gates.</li><li>Use C and P in place of A and B.</li><li>Submit it. Then call your dog!</li></ol>",
          "(C NAND C) NAND (P NAND P)", "One NAND gate has both inputs on C. One has both inputs on P. The third gate joins them.", gates=NAND_ONLY, most=3, scene="robotdog",
          steps=["1. Tap NAND three times to add three NAND gates.", "2. Join C to both dots of one gate.", "3. Join P to both dots of another gate.", "4. Join these two gates to the third gate.", "5. Join the third gate to X."]),
    remember(43, "You can make every gate from one box. Good dog!")]},

 {"id": "xor-from-nand", "title": "Extra: XOR from Four NAND Gates", "summary": "Make an XOR gate from four NAND gates, and learn to draw a gate that is written twice in the expression.", "steps": [
    learn("One gate, two jobs", EXTRA + "<p>XOR is harder to make than OR. You need four NAND gates. But one of them does two jobs.</p><!--term-->"
          "<p>Look at A NAND B. The expression has it <strong>twice</strong>. The drawing has it <strong>once</strong>, and its output splits at a dot.</p>",
          terms=[T2["Shared gate"]], image=img("bigger-shared-gate", "s4-shared"), cheat=[{"code": "Shared gate", "say": "Written twice, drawn once"}]),
    learn("The parts of the expression", "<p>This expression has brackets inside brackets:<br><code>X = (A NAND (A NAND B))</code><br><code>NAND (B NAND (A NAND B))</code></p>"
          "<ul><li><strong>Gate 1, column P:</strong> A NAND B. It is in the inside brackets, two times.</li><li><strong>Gate 2, column Q:</strong> A NAND P.</li><li><strong>Gate 3, column R:</strong> B NAND P.</li><li><strong>Last gate, column X:</strong> Q NAND R.</li></ul>"
          "<p>Move one pair of inside brackets, and try A = 1 and B = 0:</p>"
          "<ul><li><code>(A NAND (A NAND B))</code><br><code>NAND (B NAND (A NAND B))</code><br>Q is 0 and R is 1. 0 NAND 1 is <strong>1</strong>.</li><li><code>((A NAND A) NAND B)</code><br><code>NAND (B NAND (A NAND B))</code><br>Now Q is 1 and R is 1. 1 NAND 1 is <strong>0</strong>.</li></ul>",
          image=img("bigger-parts-xor-from-nand", "s4-parts-4")),
    learn("One column at a time", "<p>Remember the rule: NAND gives 0 only when both inputs are 1.</p>"
          "<ol><li><strong>Column P.</strong> Look at A and B.</li><li><strong>Column Q.</strong> Look at A and P.</li><li><strong>Column R.</strong> Look at B and P.</li><li><strong>Column X.</strong> Look at Q and R.</li></ol>"
          "<p>Read row 3: \u201cWhen A is 1 and B is 0, P is 1, Q is 0, R is 1 and X is 1.\u201d</p>", image=img("bigger-table-xor-from-nand", "s4-table-4")),
    learn("Why does it work?", "<p>Look at the table again. Each middle gate finds one row.</p>"
          "<ul><li><strong>Q is 0</strong> only in row 1, 0. There, only A is 1.</li><li><strong>R is 0</strong> only in row 0, 1. There, only B is 1.</li></ul>"
          "<p>The last gate gives 1 when Q or R is 0. So X is 1 when only one input is 1. That is XOR: 0, 1, 1, 0.</p>"),
    learn("Worked example: show your working", "<p><strong>Question:</strong> In this circuit, A is 1 and B is 1. Work out P, Q, R and X.</p>"
          "<ol><li><strong>Gate 1:</strong> 1 NAND 1 is 0. Write P = 0.</li><li><strong>Gate 2:</strong> A is 1 and P is 0. 1 NAND 0 is 1. Write Q = 1.</li><li><strong>Gate 3:</strong> B is 1 and P is 0. 1 NAND 0 is 1. Write R = 1.</li><li><strong>Last gate:</strong> 1 NAND 1 is 0. Write X = 0.</li></ol>"
          "<p>Both inputs are the same, so XOR gives 0. The answer is right.</p>", circuit=plain(XOR_NAND, work=WORK4)),
    learn("Try the switches", "<p>Turn on <strong>A</strong>. The lamp is on. Now turn on <strong>B</strong> too. The lamp goes off.</p><p>Watch the dot after the first gate. One signal goes to two gates.</p>", circuit=live(XOR_NAND, work=WORK4)),
    quiz("An expression has A NAND B in it two times. How many gates do you draw for A NAND B?", ["1", "2", "3", "4"], 2, "It is a shared gate. Draw it once, and split its output with a dot."),
    quiz("A is 0 and B is 1. What is X?", ["1", "0", "2", "01"], 1, "P = 0 NAND 1, so P is 1. Q = 0 NAND 1, so Q is 1. R = 1 NAND 1, so R is 0. X = 1 NAND 0, so X is 1.", title="Predict, then switch on", circuit=predict(XOR_NAND, A=0, B=1)),
    learn("Worked example: from circuit to expression", "<p>Write gate 1 first. You will need it two times.</p>"
          "<ol><li><strong>Gate 1</strong> takes A and B: (A NAND B).</li><li><strong>Gate 2</strong> takes A and gate 1: (A NAND (A NAND B)).</li><li><strong>Gate 3</strong> takes B and gate 1. Write gate 1 again: (B NAND (A NAND B)).</li><li><strong>Gate 4</strong> joins gates 2 and 3:<br><code>X = (A NAND (A NAND B))</code><br><code>NAND (B NAND (A NAND B))</code></li></ol>",
          image=img("bigger-to-expression-xor-from-nand", "s4-expr-4")),
    write_expr("Write the expression for this circuit. The first gate is shared, so write it two times.", "(D NAND (D NAND E)) NAND (E NAND (D NAND E))", "Gate 1 is (D NAND E). Gate 2 is (D NAND (D NAND E)). Gate 3 is (E NAND (D NAND E)). The last NAND gate joins gates 2 and 3.", circuit=plain("(D NAND (D NAND E)) NAND (E NAND (D NAND E))", unnamed=True)),
    table("Fill in P, Q, R and X. All four gates are NAND gates.", XOR_NAND, "P is 0 only in row 1, 1. Q is 0 only in row 1, 0. R is 0 only in row 0, 1. X is 0, 1, 1, 0, the same as XOR.", work=WORK4),
    learn("Worked example: from expression to circuit", "<p>Build the circuit for this expression:<br><code>X = (A NAND (A NAND B))</code><br><code>NAND (B NAND (A NAND B))</code></p>"
          "<ol><li><strong>Shared gate.</strong> Add gate 1. Join A and B to it. Add it only once.</li><li><strong>Middle gates.</strong> Add gate 2. Join A and gate 1 to it. Add gate 3. Join B and gate 1 to it.</li><li><strong>Last gate.</strong> Add gate 4. Join gates 2 and 3 to it. Then join it to X.</li></ol>",
          image=img("bigger-to-circuit-xor-from-nand", "s4-circuit-4")),
    fill("Tap the words to finish each line.", ["P = [[A NAND B]]", "Q = [[A NAND P]]", "R = [[B NAND P]]", "X = [[Q NAND R]]"], ["A NAND A", "P NAND P", "B NAND Q"], "P is the shared gate. Q and R both use P. The last gate uses Q and R."),
    build("Build it: XOR from NAND", "<p>You have only NAND gates. Make a circuit that works like <strong>A XOR B</strong>:<br><code>X = (A NAND (A NAND B))</code><br><code>NAND (B NAND (A NAND B))</code></p><ol><li>Build the shared gate, A NAND B.</li><li>Join it to two new gates. One also takes A. The other also takes B.</li><li>Join these two gates to the last gate. Join the last gate to X.</li></ol>",
          XOR_NAND, "The first gate goes to both middle gates. A goes to the top one, and B goes to the bottom one.", gates=NAND_ONLY, most=4,
          steps=["1. Tap NAND to add NAND gate 1. Join A and B to it.", "2. Tap NAND to add NAND gate 2. Join A and NAND gate 1 to it.", "3. Tap NAND to add NAND gate 3. Join B and NAND gate 1 to it.", "4. Tap NAND to add NAND gate 4. Join NAND gates 2 and 3 to it.", "5. Join NAND gate 4 to X."]),
    build("Find the mistake: the long wire", glitch("That long wire was in my way.") + "<p>This circuit must work like XOR. But row 11 is wrong. X should be 0 there.</p>"
          "<ol><li>The shared gate must go to <strong>two</strong> gates. How many does it go to now?</li><li>One gate has both inputs on B. Which input is wrong?</li><li>Join the shared gate to that input.</li></ol>",
          XOR_NAND, "The gate that takes B must also take the output of the first gate, A NAND B.", gates=NAND_ONLY, start="(A NAND (A NAND B)) NAND (B NAND B)", most=4,
          steps=["1. Tap the dot on the right of the gate that takes A and B.", "2. Tap the bottom dot of the gate that has both inputs on B. The old wire goes away."]),
    build("Your turn: the panda see-saw", "<p>Two pandas have a see-saw. It tips when <strong>only one</strong> panda sits on it. With two pandas, or none, it stays level.</p>" + SEESAW
          + "<p>\u201cOnly one\u201d is XOR. But the box has only NAND gates!</p><p>What to do:</p><ol><li>Make an XOR circuit from four NAND gates.</li><li>Use L and R in place of A and B.</li><li>Submit it. Then tip the pandas!</li></ol>",
          "(L NAND (L NAND R)) NAND (R NAND (L NAND R))", "Build the shared gate first: L NAND R. Then join it to two middle gates.", gates=NAND_ONLY, most=4, scene="seesaw",
          steps=["1. Tap NAND to add NAND gate 1. Join L and R to it.", "2. Tap NAND to add NAND gate 2. Join L and NAND gate 1 to it.", "3. Tap NAND to add NAND gate 3. Join R and NAND gate 1 to it.", "4. Tap NAND to add NAND gate 4. Join NAND gates 2 and 3 to it.", "5. Join NAND gate 4 to X."]),
    remember(44, "You made XOR from one kind of gate. The pandas say thank you!")]},
]

if __name__ == "__main__":
    save2(4, LESSONS)
