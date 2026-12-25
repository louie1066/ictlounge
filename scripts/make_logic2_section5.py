"""Builds content/logic-course-2/section-5.json (Logic Gates Advanced, Section 5 Exam Practice). Run: python3 scripts/make_logic2_section5.py
Helpers and the lists T2, REM2 and ALT2 come from make_logic2_section1.py; this file adds to the lists (Remember boxes 51 to 55).
Diagrams: section_5a() and section_5b() in scripts/make_logic2_diagrams.py. Notes: scripts/make_logic2_notes5.py. Cards, stories, questions and Glitch were approved by Mark (claude/logic-gates-advanced-section5-proposal.md).
Lessons 1 to 3 were PR 10a. Lessons 4 and 5, the notes and the worksheet were PR 10b. The final quiz asks only exam content, so nobody needs the "Extra" lessons for it.
RULE for circuits with two or more gates (Mark, 24 Dec 2026): before the task, show the parts of the expression and what the brackets do, a worked
example of circuit to expression, a worked example of expression to circuit, and the truth table column by column.
Marks: every exam-style question shows its marks, and a mark scheme comes after the set. Learners add up their own marks. The questions are our own.
Lesson 1 is extra. Learners read symbols, but write words: nobody can type a line above a letter. bar() draws that line."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_logic2_section4 as bigger   # noqa: E402,F401   (its lines are in ALT2 too)
from make_logic2_section1 import ALT2, REM2, T2, fill, glitch, img, key, learn, live, only_table, plain, predict, quiz, remember, rows_table, save2, table, true_false, values   # noqa: E402,F401
from make_logic2_section3 import build, write_expr   # noqa: E402
from make_logic2_section4 import four_alts   # noqa: E402

T2.update({
    "Notation": {"word": "Notation", "say": "A way to write something down with signs or words.", "eg": "A + B and A OR B mean the same"},
    "Overbar": {"word": "Overbar", "say": "A line above a letter or a part. It means NOT.", "eg": "A line above A means NOT A"},
    "Mark scheme": {"word": "Mark scheme", "say": "The list of what earns each mark in a question.", "eg": "1 mark for each correct gate"},
    "Working": {"word": "Working", "say": "The steps that you write before the answer.", "eg": "Columns P, Q and R"},
    "Command word": {"word": "Command word", "say": "The word that tells you what to do in a question.", "eg": "Draw, Write, Complete"},
})
REM2.update({
    51: ["In logic, + means OR and a dot means AND.", "A line above a part means NOT.", "One long line is not the same as two short lines."],
    52: ["Say the name of each gate as you draw it.", "Count the gate words, then count your gates.", "Fill in P and Q before X."],
    53: ["Read the question twice and look at the marks.", "Write every step. A wrong last step can still leave you some marks.", "Check that your table has 8 rows."],
    54: ["Use the letters in the question.", "Do not simplify.", "Test your circuit with one row from the story."],
    55: ["You can go from a story to an expression, a circuit and a truth table.", "You know all six gates."],
})

ONE = "(NOT (A XOR B)) AND C"
TWO = "(A XOR B) AND (B OR C)"
THREE = "(A NAND (NOT B)) XOR (B OR C)"
BRIDGE = "(K AND (NOT E)) OR (E NOR N)"
W1 = ["A XOR B", "NOT (A XOR B)"]
W2 = ["A XOR B", "B OR C"]
W3 = ["NOT B", "A NAND (NOT B)", "B OR C"]
W4 = ["NOT E", "K AND (NOT E)", "E NOR N"]

four_alts(1, ONE, [("P", "A XOR B", "A XOR B"), ("Q", "NOT (A XOR B)", "NOT P"), ("X", ONE, "Q AND C")], sec=5, steps=3)
four_alts(2, TWO, [("P", "A XOR B", "A XOR B"), ("Q", "B OR C", "B OR C"), ("X", TWO, "P AND Q")], sec=5)
four_alts(3, THREE, [("P", "NOT B", "NOT B"), ("Q", "A NAND (NOT B)", "A NAND P"), ("R", "B OR C", "B OR C"), ("X", THREE, "Q XOR R")], sec=5)
four_alts(4, BRIDGE, [("P", "NOT E", "NOT E"), ("Q", "K AND (NOT E)", "K AND P"), ("R", "E NOR N", "E NOR N"), ("X", BRIDGE, "Q OR R")], sec=5)
ALT2.update({
    "s5-notation": "Three ways to write the same logic. A AND B is A dot B, or A with a pointed hat sign and B. A OR B is A plus B, or A with a V sign and B. NOT A is A with a line above it, or a small hook sign and A. A XOR B is A, a plus sign in a circle, and B.",
    "s5-bars": "One long line above A dot B means NOT (A AND B), with the outputs 1, 1, 1, 0. Two short lines, one above A and one above B, mean (NOT A) AND (NOT B), with the outputs 1, 0, 0, 0. The rows 01 and 10 are different.",
    "s5-marks": "How marks work. A circuit gets 1 mark for each correct gate with the correct inputs. A truth table with 8 correct outputs gets 4 marks, 6 or 7 get 3 marks, 4 or 5 get 2 marks, and 2 or 3 get 1 mark.",
    "s5-symbols": "Three mistakes in circuits. AND with no small circle is not NAND. OR with no extra curved line is not XOR. A gate with three inputs is wrong, because a gate has two inputs at most.",
    "s5-working": "An exam table with the columns A, B, C, P, Q, R and X. A bracket over P, Q and R says: working, it helps you. An arrow to column X says: the answer, it gets the marks.",
    "s5-commands": "Three command words. Draw means a circuit: the picture shows a NAND gate with two inputs and the output X. Write means an expression: the picture shows X = A NAND B. Complete means a truth table: the picture shows a table with a question mark in the last cell.",
    "s5-story": "The drawbridge story turned into an expression in three steps. Step 1: write the letters. E is 1 when an enemy is near, K is 1 when a knight waits, N is 1 at night. Step 2: change each part. A knight waits and no enemy is near is K AND (NOT E). Neither an enemy nor night is E NOR N. Step 3: join the parts with OR, so X = (K AND (NOT E)) OR (E NOR N).",
})


def bar(inside, says):
    """A line above a part, for NOT. says: the words that a screen reader hears."""
    return f'<span class="lb-not" role="img" aria-label="{says}">{inside}</span>'


BAR_ONE = "X = " + bar("A \u2295 B", "NOT (A XOR B)") + " . C"
TOUCAN = "<p>What each letter means:</p>" + key("B = 1 when a blanket is on the cage.", "C = 1 when a cat is there.", "S = 1 when a sailor is there.", "X = 1 when the toucan sleeps.")
LLAMA = "<p>What each letter means:</p>" + key("A = 1 when Lola gets an apple.", "C = 1 when Lola gets a carrot.", "H = 1 when you wear a silly hat.", "X = 1 when Lola spits.")
VOLCANO = "<p>What each letter means:</p>" + key("G = 1 when the ground shakes.", "L = 1 when the lava is high.", "S = 1 when there is smoke.", "X = 1 when the siren sounds.")
WRONG2 = "(A OR B) AND (B OR C)"
WRONG3 = "(A NAND B) XOR (B OR C)"


def marked(expr, wrong):
    """A table of Glitch's answers: the inputs, and his column X. Learners compare it with the right table."""
    return rows_table(("A, B, C", "Glitch\u2019s X"), *[(", ".join(str(v[n]) for n in "ABC"), str(x)) for v, x in values(wrong)])


def right_rows(expr, wrong):
    return sum(a == b for (_, a), (_, b) in zip(values(expr), values(wrong)))


assert right_rows(TWO, WRONG2) == 6 and right_rows(THREE, WRONG3) == 4   # the marks in the lessons: 3 and 2

SET_A = [   # question, what earns the marks, marks
    ("1", "1 mark for each gate: NAND, NOR, XOR", 3),
    ("2", "8 right outputs in column X get 4 marks. 6 or 7 get 3 marks. 4 or 5 get 2 marks. 2 or 3 get 1 mark", 4),
    ("3", "The same as question 2", 4),
    ("4", "1 mark for each gate with the right inputs: (NOT C), (A NOR (NOT C)), (A XOR B), and OR between the two parts", 4),
    ("5", "1 mark for each row expression, and 1 mark for OR", 3),
    ("6", "1 mark for A OR B = 1, and 1 mark for X = 0", 2),
]
SET_B = [
    ("1", "1 mark for each gate with the right inputs: (NOT A), ((NOT A) AND B), (NOT C), (B XOR (NOT C)), and NOR as the last gate", 5),
    ("2", "1 mark for (NOT T), 1 mark for (D AND (NOT T)), 1 mark for (D AND G), and 1 mark for OR", 4),
    ("3 (a)", "1 mark for each gate with the right inputs: (J XOR K), (K NAND L), and AND as the last gate", 3),
    ("3 (b)", "8 right outputs in column X get 4 marks. 6 or 7 get 3 marks. 4 or 5 get 2 marks. 2 or 3 get 1 mark", 4),
    ("4", "1 mark for (NOT A), 1 mark for (NOT C), and 1 mark for each of the two AND gates", 4),
]
assert sum(m for _, _, m in SET_A) == 20 and sum(m for _, _, m in SET_B) == 20
A2, A3, A4 = "((NOT A) NOR B) OR C", "((A AND B) NOR C) XOR (NOT B)", "(A NOR (NOT C)) OR (A XOR B)"
A5 = "(((NOT A) AND B) AND (NOT C)) OR ((A AND (NOT B)) AND C)"
B1, B2, B3, B4 = "((NOT A) AND B) NOR (B XOR (NOT C))", "(D AND (NOT T)) OR (D AND G)", "(J XOR K) AND (K NAND L)", "((NOT A) AND B) AND (NOT C)"
WRONG4 = "(K AND E) OR (E NOR N)"
CASTLE = rows_table(("Letter", "1 means", "0 means"), ("E", "An enemy is near", "No enemy is near"), ("K", "A knight waits", "No knight waits"), ("N", "It is night", "It is day"), ("X", "The bridge comes down", "The bridge stays up"))
BRIDGE_STORY = "\u201cThe drawbridge comes down when a knight waits <strong>and no</strong> enemy is near, <strong>or</strong> when there is <strong>neither</strong> an enemy <strong>nor</strong> night.\u201d"
MUMMY = "<p>What each letter means:</p>" + key("D = 1 when the tomb door is open.", "G = 1 when someone takes the gold.", "T = 1 when a torch is lit.", "X = 1 when the mummy wakes.")
DISCO = "<p>What each letter means:</p>" + key("J = 1 when DJ Jo plays.", "K = 1 when DJ Kai plays.", "L = 1 when the lamps are on.", "X = 1 when the disco ball spins.")


def or_fewer(task):
    """More than one circuit is right, so the label of the gate check must not ask for one number."""
    task["checks"][2]["label"] += " or fewer"
    return task

LESSONS = [
 {"id": "other-ways-to-write-logic", "title": "Extra: Other Ways to Write Logic", "summary": "Read logic that is written in symbols, such as + and a dot, and change it into words and a circuit.", "steps": [
    learn("Same logic, different signs", "<p><strong>This lesson is extra.</strong> But you may see these signs in books, in videos and in other exams.</p><p>You write <strong>A AND B</strong>. Other people write <strong>A . B</strong>. The gate is the same. Only the way to write it is different.</p><!--term-->",
          terms=[T2["Notation"]], image=img("exam-notation", "s5-notation"), cheat=[{"code": "A . B", "say": "A AND B"}, {"code": "A + B", "say": "A OR B"}, {"code": "A \u2295 B", "say": "A XOR B"}, {"code": "\u00acA", "say": "NOT A"}]),
    learn("Which way for your exam?", "<ul><li><strong>Cambridge IGCSE (0478):</strong> the logic topic does not say which way to use. Write words, as in this course.</li><li><strong>AQA GCSE (8525):</strong> you must know the dot, +, \u2295 and the line above a letter.</li><li><strong>OCR GCSE (J277):</strong> it asks for AND, OR and NOT. You can use other correct ways to write them.</li></ul>"
          "<p>Another exam? Look in its syllabus, or ask your teacher.</p>"),
    learn("The line that means NOT", "<p>A line above a letter means NOT. So " + bar("A", "a line above A") + " is NOT A.</p><!--term--><p>Look at how <strong>long</strong> the line is. It works like brackets:</p>"
          "<ul><li>One long line: " + bar("A . B", "one line above A dot B") + " is NOT (A AND B).</li><li>Two short lines: " + bar("A", "a line above A") + " . " + bar("B", "a line above B") + " is (NOT A) AND (NOT B).</li></ul><p>There is no single sign for NAND or NOR here. Draw one long line above the whole part.</p>",
          terms=[T2["Overbar"]], image=img("exam-long-and-short-lines", "s5-bars"), cheat=[{"code": "One long line", "say": "NOT of the whole part, like brackets"}]),
    learn("Take care with +", "<p>You know + from maths. In logic it is not the same.</p>"
          + rows_table(("Where", "What + means", "1 + 1"), ("Logic", "OR", "1"), ("Binary sums", "Add", "10"))
          + "<p>1 OR 1 is 1. So in logic, 1 + 1 = 1. The question tells you which one it is.</p>"),
    quiz("In a logic expression, what does A + B mean?", ["A OR B", "A AND B", "A XOR B", "Add A and B"], 1, "In logic, + means OR. The dot means AND."),
    learn("The parts of the expression", "<p>Here is one expression in signs and in words:<br><code>" + BAR_ONE + "</code><br><code>X = (NOT (A XOR B)) AND C</code></p>"
          "<ul><li><strong>Gate 1, column P:</strong> A XOR B. It is under the line, so do it first.</li><li><strong>Gate 2, column Q:</strong> NOT P. That is the long line.</li><li><strong>Last gate, column X:</strong> Q AND C. The dot is AND.</li></ul>"
          "<p>The line stops before C. Make it longer, and the answer changes. Try A = 0, B = 0 and C = 0:</p>"
          "<ul><li><code>" + BAR_ONE + "</code><br>P is 0 and Q is 1. 1 AND 0 is <strong>0</strong>.</li><li><code>X = " + bar("(A \u2295 B) . C", "NOT ((A XOR B) AND C)") + "</code><br>0 AND 0 is 0. NOT 0 is <strong>1</strong>.</li></ul>",
          image=img("exam-parts-xor-not-and", "s5-parts-1")),
    learn("One column at a time", "<p>The table is the same for signs and for words. Write the inputs, from 000 to 111. Then:</p>"
          "<ol><li><strong>Column P.</strong> Look at A and B. Write 1 when they are different.</li><li><strong>Column Q.</strong> Write the opposite of P.</li><li><strong>Column X.</strong> Look at Q and C. Write 1 only when both are 1.</li></ol>"
          "<p>Read row 2: \u201cWhen A is 0, B is 0 and C is 1, P is 0, Q is 1 and X is 1.\u201d</p>", image=img("exam-table-xor-not-and", "s5-table-1")),
    learn("Try the switches", "<p>Turn on <strong>C</strong>. Now tap <strong>A</strong>, then <strong>B</strong>.</p><p>The lamp is on only when A and B are the same.</p>", circuit=live(ONE, work=W1)),
    quiz("A is 1, B is 1 and C is 1. What is X?", ["1", "0", "2", "111"], 0, "P = 1 XOR 1, so P is 0. Q = NOT 0, so Q is 1. X = 1 AND 1, so X is 1.", title="Predict, then switch on", circuit=predict(ONE, A=1, B=1, C=1)),
    learn("Worked example: from circuit to expression", "<p>Write one gate at a time. Write the words first, then the signs.</p>"
          "<ol><li><strong>Gate 1</strong> is XOR. It takes A and B: (A XOR B). In signs: <code>A \u2295 B</code></li><li><strong>Gate 2</strong> is NOT. It takes gate 1: (NOT (A XOR B)). In signs, draw a line above all of gate 1: <code>" + bar("A \u2295 B", "NOT (A XOR B)") + "</code></li>"
          "<li><strong>Gate 3</strong> is AND. It takes gate 2 and C:<br><code>X = (NOT (A XOR B)) AND C</code><br><code>" + BAR_ONE + "</code></li></ol>", image=img("exam-to-expression-xor-not-and", "s5-expr-1")),
    write_expr("Change this expression from signs into words.", "(NOT (D AND E)) OR F", "The dot is AND. The line is above all of D . E, so NOT works on the whole part. The + is OR. (D NAND E) OR F is also right.", given=False,
               html="<p><code>X = " + bar("D . E", "one line above D dot E") + " + F</code></p><ol><li>Start under the line. What does the dot mean?</li><li>Put NOT in front, with brackets.</li><li>Then write the last gate and F.</li></ol>"),
    table("Fill in P, Q and X for X = (NOT (A OR B)) XOR C. In signs, there is a line above A + B, then \u2295 C. The first two rows are done for you.", "(NOT (A OR B)) XOR C", "P is 1 when A or B is 1. Q is the opposite of P. X is 1 when Q and C are different: rows 000, 011, 101 and 111.", work=["A OR B", "NOT (A OR B)"], given=2),
    learn("Worked example: from expression to circuit", "<p>Build the circuit for this expression:<br><code>" + BAR_ONE + "</code></p>"
          "<ol><li><strong>Change the signs into words:</strong><br><code>X = (NOT (A XOR B)) AND C</code></li><li><strong>First gate.</strong> Add XOR. Join A and B to it.</li><li><strong>Middle gate.</strong> Add NOT. Join XOR to it.</li><li><strong>Last gate.</strong> Add AND. Join NOT and C to it. Then join it to X.</li></ol>",
          image=img("exam-to-circuit-xor-not-and", "s5-circuit-1")),
    fill("Match the signs with the gates.", ["The dot, as in A . B: [[AND]]", "The plus, as in A + B: [[OR]]", "The plus in a circle: [[XOR]]", "The line above a letter: [[NOT]]"], ["NAND", "ADD"], "Dot is AND, plus is OR, plus in a circle is XOR, and a line above is NOT."),
    build("Build it from signs", "<p>Build the circuit for this expression:<br><code>X = " + bar("A", "a line above A") + " . (B \u2295 C)</code></p><ol><li>Change it into words first.</li><li>Do the line and the brackets.</li><li>Add the last gate, and join it to X.</li></ol>",
          "(NOT A) AND (B XOR C)", "In words, it is (NOT A) AND (B XOR C). The dot is the last gate.", given=True),
    build("Your turn: the pirate\u2019s toucan", glitch("One long line, two short lines... I had only a short ruler!") + "<p>A pirate has a noisy toucan. She wrote down when it sleeps:</p><p><code>X = " + bar("C + S", "one line above C plus S") + " + B</code></p>"
          "<p>So it sleeps when there is <strong>neither</strong> a cat <strong>nor</strong> a sailor, <strong>or</strong> when a blanket is on the cage.</p>" + TOUCAN
          + "<p>Glitch read the long line as two short lines. So the board has <code>" + bar("C", "a line above C") + " + " + bar("S", "a line above S") + " + B</code>. Rows 001 and 010 are wrong.</p><ol><li>Write the note in words: (NOT (C OR S)) OR B.</li><li>Clear the wrong gates, or start again.</li><li>Build it. Then let the toucan sleep!</li></ol>",
          "(NOT (C OR S)) OR B", "Join C and S to an OR gate first. One NOT gate comes after it.", start="((NOT C) OR (NOT S)) OR B", scene="toucan",
          steps=["1. Tap each NOT gate, then tap Delete.", "2. Join C and S to the first OR gate.", "3. Tap NOT to add one NOT gate. Join the first OR gate to it.", "4. Join the NOT gate to the last OR gate. The old wire goes away."]),
    remember(51, "You can read logic in signs and in words. Shhh, the toucan is asleep.")]},

 {"id": "mistakes-that-lose-marks", "title": "Mistakes That Lose Marks", "summary": "See how marks work, learn the mistakes that lose them, and mark an exam paper yourself.", "steps": [
    learn("Where do the marks come from?", "<p>An examiner does not guess. A list says what earns each mark.</p><!--term--><p>So a small mistake costs only a small part of the marks. And every correct gate or output helps you.</p>",
          terms=[T2["Mark scheme"]], image=img("exam-how-marks-work", "s5-marks"), cheat=[{"code": "Circuit", "say": "1 mark for each correct gate with the correct inputs"}, {"code": "Table with 8 rows", "say": "4 marks for 8 right outputs, 3 marks for 6 or 7"}]),
    learn("Mistakes in the circuit", "<ul><li><strong>No small circle.</strong> NAND becomes AND. Say the name of each gate as you draw it.</li><li><strong>No extra curved line.</strong> XOR becomes OR. Check the back of the symbol.</li><li><strong>Three inputs on one gate.</strong> A gate has two inputs at most. NOT has only one.</li><li><strong>A gate is left out.</strong> Count the gate words. Do not simplify.</li></ul>",
          image=img("exam-symbol-mistakes", "s5-symbols")),
    learn("Mistakes in words and tables", rows_table(("Mistake", "How to stay safe"), ("Lost brackets", "Put brackets around every gate"), ("Your own letters", "Use the letters in the question"), ("X from A, B and C", "Fill in P and Q first. X comes from them"), ("A row is missing", "Count from 000 to 111. Three inputs make 8 rows"), ("\u201cNot both\u201d and \u201cneither\u201d mixed up", "Not both is NAND. Neither is NOR")), cheat=[{"code": "Not both, neither", "say": "Not both is NAND. Neither is NOR"}]),
    learn("The parts of the expression", "<p>In this lesson you will mark Glitch\u2019s exam paper. First, learn the right answer. The question was:<br><code>X = (A XOR B) AND (B OR C)</code></p>"
          "<ul><li><strong>Gate 1, column P:</strong> A XOR B, in the first brackets.</li><li><strong>Gate 2, column Q:</strong> B OR C, in the second brackets.</li><li><strong>Last gate, column X:</strong> P AND Q.</li></ul>"
          "<p>Lost brackets lose marks. Move them, and try A = 1, B = 0 and C = 0:</p>"
          "<ul><li><code>(A XOR B) AND (B OR C)</code><br>P is 1 and Q is 0. 1 AND 0 is <strong>0</strong>.</li><li><code>A XOR (B AND (B OR C))</code><br>0 AND 0 is 0. 1 XOR 0 is <strong>1</strong>.</li></ul>", image=img("exam-parts-xor-and-or", "s5-parts-2")),
    learn("The right table", "<ol><li><strong>Column P.</strong> Look at A and B. Write 1 when they are different.</li><li><strong>Column Q.</strong> Look at B and C. Write 1 when one of them is 1, or both.</li><li><strong>Column X.</strong> Look at P and Q only. Write 1 when both are 1.</li></ol>"
          "<p>Read row 5: \u201cWhen A is 1, B is 0 and C is 0, P is 1, Q is 0 and X is 0.\u201d</p>", image=img("exam-table-xor-and-or", "s5-table-2")),
    learn("Worked example: from circuit to expression", "<p><strong>Exam-style question (3 marks):</strong> Write the logic expression for this circuit.</p>"
          "<ol><li><strong>Gate 1</strong> has the extra curved line. It is XOR: (A XOR B). (1 mark)</li><li><strong>Gate 2</strong> takes B and C. It is OR: (B OR C). (1 mark)</li><li><strong>Gate 3</strong> is AND. It joins gates 1 and 2:<br><code>X = (A XOR B) AND (B OR C)</code> (1 mark)</li></ol>", image=img("exam-to-expression-xor-and-or", "s5-expr-2")),
    learn("Worked example: from expression to circuit", "<p><strong>Exam-style question (3 marks):</strong> Draw the logic circuit for<br><code>X = (A XOR B) AND (B OR C)</code></p>"
          "<ol><li><strong>Count the gate words.</strong> XOR, AND and OR: three gates.</li><li><strong>Draw XOR</strong> with its extra line. Join A and B. (1 mark)</li><li><strong>Draw OR.</strong> Join B and C. So B goes to two gates. (1 mark)</li><li><strong>Draw AND.</strong> Join XOR and OR to it, and join it to X. (1 mark)</li></ol>", image=img("exam-to-circuit-xor-and-or", "s5-circuit-2")),
    learn("Try the switches", "<p>Turn on <strong>B</strong>. The lamp goes on.</p><p>Now turn on <strong>A</strong> too. A and B are the same, so the lamp goes off.</p>", circuit=live(TWO, work=W2)),
    quiz("Sam must draw a NAND gate. He forgets the small circle. Which gate does the examiner see?", ["AND", "NOR", "OR", "NOT"], 3, "NAND without its small circle is the symbol for AND. Sam loses the mark for that gate."),
    quiz("A is 1, B is 0 and C is 1. What is X?", ["1", "0", "2", "101"], 1, "P = 1 XOR 0, so P is 1. Q = 0 OR 1, so Q is 1. X = 1 AND 1, so X is 1.", title="Predict, then switch on", circuit=predict(TWO, A=1, B=0, C=1)),
    write_expr("Write the expression for this circuit. Do not lose a mark!", "(D NOR E) OR (E AND F)", "Gate 1 is (D NOR E): look for the small circle. Gate 2 is (E AND F). The last gate is OR.", circuit=plain("(D NOR E) OR (E AND F)", unnamed=True)),
    table("Fill in P, Q and X for X = (A NAND B) XOR (A OR C). The first two rows are done for you.", "(A NAND B) XOR (A OR C)", "P is 0 only when A and B are both 1. Q is 1 when A or C is 1. X is 1 when P and Q are different: rows 000, 010, 110 and 111.", work=["A NAND B", "A OR C"], given=2),
    learn("You are the examiner", glitch("XOR, OR... I saved ink. Do I get extra marks?") + "<p>Glitch took the exam. The question was X = (A XOR B) AND (B OR C). Here is his column X. How many of his 8 outputs are right?</p>" + marked(TWO, WRONG2)
          + "<p>Go back to \u201cThe right table\u201d and compare, or work it out again.</p>"),
    quiz("How many of Glitch\u2019s 8 outputs are right?", ["6", "8", "2", "4"], 2, "Rows 110 and 111 are wrong. There P must be 0, because A and B are the same. The other six are right.", title="Mark his table"),
    quiz("6 of his 8 outputs are right. How many marks does his table get?", ["3", "4", "6", "2"], 1, "8 right outputs get 4 marks. 6 or 7 get 3. So Glitch gets 3 of 4 marks.", title="Give him his marks"),
    build("Mend his circuit", "<p>Glitch\u2019s circuit has the same mistake. It must do<br><strong>X = (A XOR B) AND (B OR C)</strong>.</p><ol><li>Read each gate on the board.</li><li>Find the gate that has the wrong name.</li><li>Change it to the right gate.</li></ol>", TWO, "The gate that takes A and B must be XOR.", start=WRONG2, given=True,
          steps=["1. Tap the OR gate that takes A and B, then tap Delete.", "2. Tap XOR to add an XOR gate.", "3. Join A and B to the XOR gate.", "4. Join the XOR gate to the AND gate."]),
    fill("Tap the words to finish each line.", ["Count the gate [[words]],", "then count your gates.", "A gate has at most [[two]] inputs.", "\u201cNot both\u201d is [[NAND]].", "\u201cNeither\u201d is [[NOR]]."], ["three", "marks", "XOR"], "Count, check the inputs, and read the story words with care."),
    build("Build it: as given", "<p>Build this circuit as given:<br><code>X = (A NOR B) OR (B XOR C)</code></p><ol><li>Say the name of each gate as you add it.</li><li>Join the inputs. B goes to two gates.</li><li>Add the last gate, and join it to X.</li></ol>", "(A NOR B) OR (B XOR C)", "NOR takes A and B. XOR takes B and C. OR is the last gate.", given=True),
    build("Your turn: Lola the llama", "<p>Lola the llama spits when you wear a silly hat, <strong>and</strong> she does <strong>not</strong> get <strong>both</strong> snacks.</p>" + LLAMA
          + "<p>Find the gates:</p><ul><li>\u201cNot both snacks\u201d: which gate takes A and C?</li><li>\u201cAnd\u201d joins that part to the hat, H.</li></ul><p>Build the circuit. How can you wear your hat and stay dry?</p>", "(A NAND C) AND H", "\u201cNot both\u201d is NAND. \u201cNeither\u201d is NOR. Which one is in the story?", most=2, scene="llama"),
    quiz("Glitch used NOR in place of NAND. \u201cNot both, neither... The llama did not mind. Oh. Yes, she did.\u201d Which row is wrong now?", ["A = 0, C = 1, H = 1", "A = 0, C = 0, H = 1", "A = 1, C = 1, H = 1", "A = 0, C = 1, H = 0"], 0, "Lola gets only a carrot, and you wear the hat. She must spit: 0 NAND 1 is 1. But 0 NOR 1 is 0.", title="Stop Glitch"),
    remember(52, "You marked an exam paper. Now you know what examiners look for!")]},

 {"id": "exam-set-a", "title": "Exam-Style Set A: Tables and Expressions", "summary": "Warm up with one worked example, then answer six exam-style questions for 20 marks.", "steps": [
    learn("How set A works", "<p>First, warm up with one circuit. Then answer <strong>six questions</strong>. They have <strong>20 marks</strong> in all.</p><!--term-->"
          "<ul><li>Use paper. Write down the marks you get for your <strong>first</strong> try.</li><li>A mark scheme comes after question 6.</li><li>In an exam you get about 1 and a half minutes for each mark. So this set is about 30 minutes. Here you have no timer.</li></ul>",
          terms=[T2["Working"]], image=img("exam-working-columns", "s5-working"), cheat=[{"code": "Time", "say": "About 1 and a half minutes for each mark"}]),
    learn("Warm up: the parts of the expression", "<p>This expression has four gates:<br><code>X = (A NAND (NOT B))</code><br><code>XOR (B OR C)</code></p>"
          "<ul><li><strong>Gate 1, column P:</strong> NOT B. It is in the inside brackets, so do it first.</li><li><strong>Gate 2, column Q:</strong> A NAND P.</li><li><strong>Gate 3, column R:</strong> B OR C.</li><li><strong>Last gate, column X:</strong> Q XOR R.</li></ul>"
          "<p>If you move a bracket, the answer changes. Try A = 0, B = 0 and C = 1:</p>"
          "<ul><li><code>(A NAND (NOT B))</code><br><code>XOR (B OR C)</code><br>Q is 1 and R is 1. 1 XOR 1 is <strong>0</strong>.</li><li><code>((A NAND (NOT B)) XOR B)</code><br><code>OR C</code><br>1 XOR 0 is 1. 1 OR 1 is <strong>1</strong>.</li></ul>", image=img("exam-parts-nand-not-xor-or", "s5-parts-3")),
    learn("Warm up: one column at a time", "<ol><li><strong>Column P.</strong> Write the opposite of B.</li><li><strong>Column Q.</strong> Look at A and P. Write 0 only when both are 1.</li><li><strong>Column R.</strong> Look at B and C. Write 1 when one of them is 1, or both.</li><li><strong>Column X.</strong> Look at Q and R only. Write 1 when they are different.</li></ol>"
          "<p>Read row 6: \u201cWhen A is 1, B is 0 and C is 1, P is 1, Q is 0, R is 1 and X is 1.\u201d</p>", image=img("exam-table-nand-not-xor-or", "s5-table-3")),
    learn("Warm up: from circuit to expression", "<p>Write one gate at a time. Put brackets around each gate before you use it again.</p>"
          "<ol><li><strong>Gate 1</strong> takes B: (NOT B).</li><li><strong>Gate 2</strong> takes A and gate 1: (A NAND (NOT B)).</li><li><strong>Gate 3</strong> takes B and C: (B OR C).</li><li><strong>Gate 4</strong> is XOR. It joins gates 2 and 3:<br><code>X = (A NAND (NOT B))</code><br><code>XOR (B OR C)</code></li></ol>", image=img("exam-to-expression-nand-not-xor-or", "s5-expr-3")),
    learn("Warm up: from expression to circuit", "<ol><li><strong>First gates.</strong> NOT takes B. OR takes B and C. So B goes to two gates.</li><li><strong>Middle gate.</strong> NAND takes A and the NOT gate.</li><li><strong>Last gate.</strong> XOR takes NAND and OR. Join it to X.</li></ol>", image=img("exam-to-circuit-nand-not-xor-or", "s5-circuit-3")),
    learn("Try the switches", "<p>The lamp is on in only two rows. Can you find them?</p><p>Here is a clue: leave <strong>B</strong> off.</p>", circuit=live(THREE, work=W3)),
    quiz("A is 0, B is 0 and C is 0. What is X?", ["1", "0", "2", "000"], 2, "P = NOT 0, so P is 1. Q = 0 NAND 1, so Q is 1. R = 0 OR 0, so R is 0. X = 1 XOR 0, so X is 1.", title="Predict, then switch on", circuit=predict(THREE, A=0, B=0, C=0)),
    learn("Mark Glitch\u2019s table", glitch("Half of my table is right. So I am half a genius!") + "<p>The question was X = (A NAND (NOT B)) XOR (B OR C). Glitch forgot the NOT gate. Here is his column X:</p>" + marked(THREE, WRONG3) + "<p>Compare it with the right table: 1, 0, 0, 0, 0, 1, 0, 0.</p>"),
    quiz("How many marks does Glitch\u2019s table get?", ["2", "4", "1", "3"], 0, "Rows 000 to 011 are right, and the last four rows are wrong. 4 right outputs get 2 of 4 marks.", title="Give him his marks"),
    fill("Tap the words to finish the plan for four gates.", ["X = (A NAND (NOT B)) XOR (B OR C)", "P = [[NOT B]]", "Q = [[A NAND P]]", "R = [[B OR C]]", "X = [[Q XOR R]]"], ["A NAND B", "P XOR Q"], "Start with the inside brackets. Column X uses Q and R."),
    {**fill("Name each gate. You get 1 mark for each one.", ["The output is 0 only when", "both inputs are 1: [[NAND]]", "The output is 1 only when", "both inputs are 0: [[NOR]]", "The output is 1 only when", "the inputs are different: [[XOR]]"], ["AND", "OR"], "NAND has only one 0, in row 11. NOR has only one 1, in row 00. XOR gives 1 when the inputs are different. Marks: 1 for each gate."), "title": "Question 1 of 6 (3 marks)"},
    table("Complete the truth table for X = ((NOT A) NOR B) OR C. Columns P and Q are your working. Column X gets the marks.", A2, "P is NOT A. Q is P NOR B, so it is 1 only in rows 100 and 101. X is 1 when Q or C is 1. Marks: 8 right outputs in column X get 4 marks, 6 or 7 get 3, 4 or 5 get 2, and 2 or 3 get 1.", work=["NOT A", "(NOT A) NOR B"], title="Question 2 of 6 (4 marks)"),
    table("Complete the truth table for this circuit. Columns P, Q and R are your working. Column X gets the marks.", A3, "P is A AND B. Q is P NOR C. R is NOT B. X is 1 when Q and R are different: rows 001, 010 and 101. Marks: the same as in question 2.", work=["A AND B", "(A AND B) NOR C", "NOT B"], title="Question 3 of 6 (4 marks)",
          circuit=plain(A3, unnamed=True, work=["A AND B", "(A AND B) NOR C", "NOT B"])),
    write_expr("Write the logic expression for this circuit. Do not simplify it.", A4, "Marks: 1 for (NOT C), 1 for (A NOR (NOT C)), 1 for (A XOR B), and 1 for OR between the two parts.", circuit=plain(A4, unnamed=True), title="Question 4 of 6 (4 marks)"),
    write_expr("Write a logic expression for this truth table.", A5, "X is 1 in rows 010 and 101. Row 010 is ((NOT A) AND B) AND (NOT C). Row 101 is (A AND (NOT B)) AND C. OR joins them. Marks: 1 for each row expression, and 1 for OR.", given=False, circuit=only_table(A5), title="Question 5 of 6 (3 marks)"),
    {**fill("X = (A OR B) XOR C. A is 1, B is 0 and C is 1. Work out X. Show your working.", ["1 OR 0 = [[1]]", "1 XOR 1 = [[0]]"], ["10", "11"], "1 OR 0 is 1. Then 1 XOR 1 is 0, because the inputs are the same. So X is 0. Marks: 1 for each line."), "title": "Question 6 of 6 (2 marks)"},
    learn("Mark scheme for set A", "<p>Give yourself marks for your <strong>first</strong> try. Then add them up.</p>" + rows_table(("Question", "What gets the marks", "Marks"), *SET_A, ("Total", "", 20))
          + "<p>In question 5, another correct expression gets the marks too.</p>"),
    learn("Which lesson can help me?", "<p>Did you lose marks in a question? Go back to the lesson that teaches it. Then try the question again.</p>"
          + rows_table(("Question", "Lesson"), ("1", '<a href="name-the-gate.html">Name the Gate</a>'), ("2", '<a href="table-from-an-expression.html">Truth Table from an Expression</a>'), ("3", '<a href="table-from-a-circuit.html">Truth Table from a Circuit</a> and <a href="four-gates.html">Four Gates, Step by Step</a>'),
                       ("4", '<a href="expression-from-a-circuit.html">Expression from a Circuit</a>'), ("5", '<a href="expression-from-a-truth-table.html">Expression from a Truth Table</a>'), ("6", '<a href="table-from-an-expression.html">Truth Table from an Expression</a>'))),
    learn("Bonus: the burned notebook", "<p><strong>This part is a bonus.</strong> You can skip it.</p><p>A volcano has a siren. But hot ash burned the notebook, and only the truth table is left.</p>" + VOLCANO + "<p>One AND for each row needs many gates. Look at the three rows where X is 1. Which letter is <strong>always</strong> 1? What do the other two letters do?</p>", circuit=only_table("L AND (G OR S)")),
    build("Bonus: the volcano siren", "<p>Build the siren from the burned notebook. Use only <strong>two</strong> gates.</p>" + VOLCANO + "<p>X is 1 in rows 011, 110 and 111. The rows go G, L, S.</p>", "L AND (G OR S)", "L is 1 in all three rows. And G or S is 1 too.", most=2, scene="volcano", optional=True, order="GSL"),
    remember(53, "Set A is done. Well done! Glitch got 2 marks. How many did you get?")]},
 {"id": "exam-set-b", "title": "Exam-Style Set B: Circuits and Stories", "summary": "Warm up at a castle drawbridge, then answer four exam-style questions for 20 marks.", "steps": [
    learn("How set B works", "<p>First, warm up with one story. Then answer <strong>four questions</strong>. They have <strong>20 marks</strong> in all.</p><!--term-->"
          "<ul><li>Use paper. Write down the marks you get for your <strong>first</strong> try.</li><li>A mark scheme comes after question 4.</li><li>In an exam, this set takes about 30 minutes. Here you have no timer.</li></ul>",
          terms=[T2["Command word"]], image=img("exam-command-words", "s5-commands"), cheat=[{"code": "Draw, Write, Complete", "say": "Draw a circuit, write an expression, complete a table"}]),
    learn("Warm up: read the story", "<p>" + BRIDGE_STORY + "</p>" + CASTLE + "<p>Now find the words that name a gate:</p><ul><li>\u201cAnd no enemy\u201d is AND with NOT.</li><li>\u201cNeither an enemy nor night\u201d is NOR.</li><li>\u201cOr\u201d joins the two parts.</li></ul>", image=img("exam-story-drawbridge", "s5-story")),
    learn("Warm up: the parts of the expression", "<p>This expression has four gates:<br><code>X = (K AND (NOT E))</code><br><code>OR (E NOR N)</code></p>"
          "<ul><li><strong>Gate 1, column P:</strong> NOT E. It is in the inside brackets, so do it first.</li><li><strong>Gate 2, column Q:</strong> K AND P.</li><li><strong>Gate 3, column R:</strong> E NOR N.</li><li><strong>Last gate, column X:</strong> Q OR R.</li></ul>"
          "<p>If you move a bracket, the answer changes. Try E = 0, K = 0 and N = 0:</p>"
          "<ul><li><code>(K AND (NOT E))</code><br><code>OR (E NOR N)</code><br>Q is 0 and R is 1. 0 OR 1 is <strong>1</strong>.</li><li><code>K AND</code><br><code>((NOT E) OR (E NOR N))</code><br>1 OR 1 is 1. 0 AND 1 is <strong>0</strong>.</li></ul>", image=img("exam-parts-and-not-or-nor", "s5-parts-4")),
    learn("Warm up: one column at a time", "<ol><li><strong>Column P.</strong> Write the opposite of E.</li><li><strong>Column Q.</strong> Look at K and P. Write 1 only when both are 1.</li><li><strong>Column R.</strong> Look at E and N. Write 1 only when both are 0.</li><li><strong>Column X.</strong> Look at Q and R only. Write 1 when one of them is 1, or both.</li></ol>"
          "<p>Read row 4: \u201cWhen E is 0, K is 1 and N is 1, P is 1, Q is 1, R is 0 and X is 1.\u201d In the story: no enemy is near and a knight waits, so the bridge comes down.</p>", image=img("exam-table-and-not-or-nor", "s5-table-4")),
    learn("Warm up: from circuit to expression", "<p>Write one gate at a time. Put brackets around each gate before you use it again.</p>"
          "<ol><li><strong>Gate 1</strong> takes E: (NOT E).</li><li><strong>Gate 2</strong> takes K and gate 1: (K AND (NOT E)).</li><li><strong>Gate 3</strong> takes E and N: (E NOR N).</li><li><strong>Gate 4</strong> is OR. It joins gates 2 and 3:<br><code>X = (K AND (NOT E))</code><br><code>OR (E NOR N)</code></li></ol>", image=img("exam-to-expression-and-not-or-nor", "s5-expr-4")),
    learn("Warm up: from expression to circuit", "<ol><li><strong>First gates.</strong> NOT takes E. NOR takes E and N. So E goes to two gates.</li><li><strong>Middle gate.</strong> AND takes K and the NOT gate.</li><li><strong>Last gate.</strong> OR takes AND and NOR. Join it to X.</li></ol>", image=img("exam-to-circuit-and-not-or-nor", "s5-circuit-4")),
    learn("Check it against the story", "<p>Tap the switches and watch the bridge.</p><p>Turn on <strong>E</strong>, so an enemy is near. Now tap <strong>K</strong> and <strong>N</strong>. The bridge stays up every time. The castle is safe!</p><p>Do this check in an exam too. Choose one row, and ask: does it fit the story?</p>", circuit=live(BRIDGE, work=W4, scene="drawbridge", order=list("KEN"))),
    quiz("E is 0, K is 0 and N is 1. What is X?", ["0", "1", "2", "001"], 1, "P = NOT 0, so P is 1. Q = 0 AND 1, so Q is 0. R = 0 NOR 1, so R is 0. X = 0 OR 0, so X is 0.", title="Predict, then switch on", circuit={**predict(BRIDGE, E=0, K=0, N=1), "order": list("KEN")}),
    fill("Tap the words to finish the plan for the drawbridge.", ["X = (K AND (NOT E)) OR (E NOR N)", "P = [[NOT E]]", "Q = [[K AND P]]", "R = [[E NOR N]]", "X = [[Q OR R]]"], ["K AND E", "P OR Q"], "Start with the inside brackets. Column X uses Q and R."),
    build("Find the mistake: the drawbridge", glitch("An enemy? He said he was a friend.") + "<p>The circuit must do<br><strong>X = (K AND (NOT E)) OR (E NOR N)</strong>.</p><p>Now the bridge comes down for an enemy! Rows 011, 110 and 111 are wrong.</p>"
          "<ol><li>Turn on E and K. The bridge must stay up, but it comes down.</li><li>Look at the AND gate. What does it take?</li><li>Add the gate that is missing.</li></ol>", BRIDGE, "The story says \u201cno enemy\u201d. So AND must take NOT E, not E.", start=WRONG4, most=4, given=True, scene="drawbridge", order="KEN",
          steps=["1. Tap NOT to add a NOT gate.", "2. Join E to the NOT gate.", "3. Join the NOT gate to the dot of the AND gate that E goes to. The old wire goes away."]),
    quiz("The castle must be safe from enemies. Which rows of the truth table do you check?", ["The four rows where E is 1", "The four rows where K is 1", "The four rows where N is 1", "Only the first row, 000"], 3, "When E is 1, an enemy is near. So X must be 0 in all four of these rows."),
    build("Question 1 of 4 (5 marks)", "<p><strong>Draw</strong> the logic circuit for this expression. Do not simplify it.</p><p><code>X = ((NOT A) AND B)</code><br><code>NOR (B XOR (NOT C))</code></p>", B1, "Count the gate words: NOT, AND, NOR, XOR and NOT. That is five gates. B goes to two of them.", most=5, given=True),
    write_expr("Write the logic expression for the mummy.", B2, "\u201cThe door is open and no torch is lit\u201d is D AND (NOT T). \u201cThe door is open and someone takes the gold\u201d is D AND G. OR joins them. Marks: 1 for (NOT T), 1 for each AND part, and 1 for OR.", given=False, title="Question 2 of 4 (4 marks)",
               html="<p>A mummy wakes when the tomb door is open and no torch is lit, or when the tomb door is open and someone takes the gold.</p>" + MUMMY),
    learn("Meet the mummy", "<p>Here is the circuit from question 2. Can you take the gold and get out?</p><ul><li>Keep the door closed, and take the gold. She sleeps.</li><li>Now open the door to leave...</li></ul><p>D is in both parts of the expression. So she never wakes when the door is closed.</p>", circuit=live(B2, work=["NOT T", "D AND (NOT T)", "D AND G"], scene="mummy", order=list("TDG"))),
    build("Question 3 (a) of 4 (3 marks)", "<p>At the monster disco, the disco ball spins when <strong>only one</strong> DJ plays, and DJ Kai and the lamps are <strong>not both</strong> on. (Together they blow a fuse.)</p>" + DISCO + "<p><strong>Draw</strong> the logic circuit.</p>", B3,
          "\u201cOnly one\u201d of two is XOR. \u201cNot both\u201d is NAND. \u201cAnd\u201d joins them.", most=3, scene="disco"),
    table("Complete the truth table for the disco ball: X = (J XOR K) AND (K NAND L). Columns P and Q are your working. Column X gets the marks.", B3, "P is 1 when only one DJ plays. Q is 0 only when K and L are both 1. X is 1 when P and Q are both 1: rows 010, 100 and 101. Marks: 8 right outputs in column X get 4 marks, 6 or 7 get 3, 4 or 5 get 2, and 2 or 3 get 1.",
          work=["J XOR K", "K NAND L"], title="Question 3 (b) of 4 (4 marks)"),
    or_fewer(build("Question 4 of 4 (4 marks)", "<p><strong>Draw</strong> a logic circuit for this truth table.</p>" + rows_table(("A, B, C", "X"), *[(", ".join(str(v[n]) for n in "ABC"), str(x)) for v, x in values(B4)]), B4,
          "X is 1 only in row 010. There, A is 0, B is 1 and C is 0. Put NOT on each input that is 0.", most=4)),
    learn("Mark scheme for set B", "<p>Give yourself marks for your <strong>first</strong> try. Then add them up.</p>" + rows_table(("Question", "What gets the marks", "Marks"), *SET_B, ("Total", "", 20))
          + "<p>In questions 2, 3 (a) and 4, another correct answer gets the marks too. For example, question 4 can also be (A NOR C) AND B.</p>"),
    learn("Which lesson can help me?", "<p>Did you lose marks in a question? Go back to the lesson that teaches it. Then try the question again.</p>"
          + rows_table(("Question", "Lesson"), ("1", '<a href="circuit-from-an-expression.html">Circuit from an Expression</a> and <a href="four-gates.html">Four Gates, Step by Step</a>'), ("2", '<a href="expression-from-a-problem-statement.html">Expression from a Problem Statement</a>'),
                       ("3 (a)", '<a href="circuit-from-a-problem-statement.html">Circuit from a Problem Statement</a>'), ("3 (b)", '<a href="table-from-an-expression.html">Truth Table from an Expression</a>'), ("4", '<a href="expression-from-a-truth-table.html">Expression from a Truth Table</a> and <a href="circuit-from-an-expression.html">Circuit from an Expression</a>'))),
    remember(54, "Set B is done. You raised a drawbridge, woke a mummy and ran a disco!")]},

 {"id": "final-quiz", "title": "Final Quiz and Certificate", "summary": "Answer 12 questions from all five sections and get your certificate.", "certificate": True,
  "certificate_text": "and used all six logic gates to answer two sets of exam-style questions.", "steps": [
    learn("One last challenge", "<p>You started this course with a small circle. Now you can read, write and draw circuits with five gates.</p><p>There are 12 questions, from all five sections. You can try each one again until it is right.</p><p>There are no questions from the \u201cExtra\u201d lessons. Your certificate is waiting at the end. Good luck!</p>"),
    quiz("Which gate gives 0 only when both inputs are 1?", ["NAND", "NOR", "AND", "XOR"], 2, "NAND is the opposite of AND. AND gives 1 only in row 11, so NAND gives 0 only there.", title="Question 1 of 12"),
    quiz("Which gate is this?", ["XOR", "OR", "NOR", "NAND"], 0, "It has the shape of OR, with an extra curved line at the back. There is no small circle. So it is XOR.", title="Question 2 of 12", circuit=plain("A XOR B", unnamed=True)),
    quiz("X = (A NAND B) NOR C. A is 1, B is 1 and C is 0. What is X?", ["1", "0", "2", "110"], 1, "1 NAND 1 is 0. Then 0 NOR 0 is 1. So X is 1.", title="Question 3 of 12"),
    true_false("True or false? NOT (A NAND B) gives the same output as A AND B.", True, "NAND inverts AND. NOT inverts it again. So you are back at AND.", title="Question 4 of 12"),
    quiz("Which expression matches this circuit?", ["(A NAND B) AND (B XOR C)", "(A NAND B) AND (B OR C)", "(A NOR B) AND (B XOR C)", "(A NAND B) OR (B XOR C)"], 3, "A and B go into the NAND gate. B and C go into the XOR gate, with its extra line. The last gate is AND.", title="Question 5 of 12", circuit=plain("(A NAND B) AND (B XOR C)", unnamed=True)),
    quiz("X is 1 only in row 001. The rows go A, B, C. Which expression is right?", ["((NOT A) AND (NOT B)) AND C", "(A AND B) AND (NOT C)", "((NOT A) AND B) AND C", "((NOT A) OR (NOT B)) OR C"], 1, "In row 001, A is 0, B is 0 and C is 1. Put NOT on A and on B, and use AND.", title="Question 6 of 12"),
    quiz("A robot sleeps when neither arm moves, and its battery is low. B = 1 battery low. L = 1 left arm moves. R = 1 right arm moves. Which expression is right?", ["(L NOR R) AND B", "(L NAND R) AND B", "(L NOR R) OR B", "(L XOR R) AND B"], 2, "\u201cNeither\u201d is NOR, so the arms are L NOR R. \u201cAnd\u201d joins the battery.", title="Question 7 of 12"),
    quiz("X = ((A XOR B) OR C) AND (NOT B). A is 1, B is 0 and C is 0. What is X?", ["1", "0", "2", "100"], 0, "1 XOR 0 is 1. Then 1 OR 0 is 1. NOT 0 is 1. Last, 1 AND 1 is 1.", title="Question 8 of 12"),
    quiz("A circuit must do (A XOR B) AND C. Glitch uses OR in place of XOR. Which is the only wrong row? The rows go A, B, C.", ["111", "110", "101", "000"], 3, "OR and XOR are different only when A and B are both 1. In row 110, C is 0, so X is 0 in both circuits. Only row 111 is wrong.", title="Question 9 of 12"),
    quiz("How many gates do you draw for X = (A OR B) NAND C, as given?", ["2", "3", "1", "4"], 1, "There are two gate words: OR and NAND. NAND is one gate. Do not draw AND and NOT.", title="Question 10 of 12"),
    {**fill("X = ((NOT A) OR B) NAND C. A, B and C are all 1. Fill in the working.", ["NOT 1 = [[0]]", "0 OR 1 = [[1]]", "1 NAND 1 = [[0]]"], ["10", "11"], "Start with the inside brackets. X is 0."), "title": "Question 11 of 12: fill in the blanks"},
    {**fill("How do you turn a story into a tested circuit? Fill in the order.", ["1. Write what the [[letters]] mean.", "2. Write the [[expression]].", "3. Draw the [[circuit]].", "4. Check it with a [[truth table]]."], ["lamp", "marks"], "Letters, expression, circuit, truth table. You can do all four!"), "title": "Question 12 of 12: fill in the blanks"},
    learn("Remember", "<p>You finished Logic Gates Advanced! Tap <strong>Finish lesson</strong> to get your certificate.</p><p><strong>What next?</strong></p><ul><li><a href=\"../python-course-2/logic-gates-as-functions.html\">Extra: Logic Gates as Functions</a>: write gates in Python.</li>"
          "<li><a href=\"../igcse-cs/boolean-logic.html\">Unit 10 Boolean Logic</a>: read the full IGCSE lesson.</li><li><a href=\"../tools/logic-gate-simulator.html\">Logic Gate Simulator</a>: build anything you like.</li><li><a href=\"../tools/truth-table.html\">Truth Table Generator</a>: check any expression.</li></ul>", remember=REM2[55])]},
]

if __name__ == "__main__":
    save2(5, LESSONS)
