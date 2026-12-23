"""Builds content/logic-course/section-3.json (Logic Gates Basic, Section 3 Threes). Run: python3 scripts/make_logic_section3.py
Key words, Remember boxes and the project were approved by Mark (claude/logic-gates-basic-section3-proposal.md). Helpers, tests and the wording
rule: see make_logic_section1.py. Diagrams: section_3 in make_logic_diagrams.py. Importing this file adds its key words, Remember points and alt
text to the lists of Section 1 (Remember boxes 31 to 36). New here: write_expr, a step where the learner writes the expression."""
from make_logic_section1 import T, REM, ALT, glitch, img, live, predict, plain, only_table, learn, quiz, true_false, fill, table, build, write_expr, remember, save

T.update({
    "Column Q": {"word": "Column Q", "say": "A second working column. It holds the output of another gate in the middle of the circuit.", "eg": "Q = NOT C"},
    "Last gate": {"word": "Last gate", "say": "The gate that gives X. In the expression, it is outside the brackets.", "eg": "(A AND B) OR (NOT C): the last gate is OR", "mark": "OR"},
    "Problem statement": {"word": "Problem statement", "say": "A story that tells you what a circuit must do.", "eg": "The pump is on when the soil is dry and it is not raining."},
    "Expected output": {"word": "Expected output", "say": "The output that the circuit should give.", "eg": "A = 1, B = 1: X should be 1"},
})
REM.update({
    31: ["Three gates need two working columns, P and Q.", "Fill in P and Q first. Then use them to find X."],
    32: ["Find the last gate first. It joins to X.", "Each AND, OR or NOT in the expression is one gate in the circuit."],
    33: ["Start at the inputs and move towards X. Write what each gate does.", "Put brackets around each part before you join it to the next part.",
         "Two different expressions can give the same output. (NOT A) AND (NOT B) gives the same output as NOT (A OR B)."],
    34: ["Give each input a letter. Write what 1 means.", "Look for hidden gates. \u201cNo\u201d can mean NOT. \u201cBut only if\u201d can mean AND."],
    35: ["Test every row. One wrong row means there is a mistake.", "Look at P and Q in the wrong row. They help you find the wrong gate."],
    36: ["Work in this order: story, expression, circuit, truth table.", "Test all 8 rows before you submit."],
})
ALT.update({
    "parts-three": "The expression X = (A OR B) AND (NOT C) with labels. X is the output. A OR B is part 1 and goes in column P. AND is the last gate. NOT C is part 2 and goes in column Q.",
    "write-pq": "How to write the truth table for X = (A OR B) AND (NOT C) when the eight input rows are there. First P, which is A OR B, and Q, which is NOT C. Last X, which is P AND Q: 0, 0, 1, 0, 1, 0, 1, 0.",
    "three-gates": "The circuit for X = (A OR B) AND (NOT C). A and B go into an OR gate, and its output is called P. C goes into a NOT gate, and its output is called Q. P and Q go into an AND gate, which gives X.",
    "two-columns": "A truth table with columns A, B, C, P, Q and X. Step 1 fills in P, which is A OR B. Step 2 fills in Q, which is NOT C. Step 3 fills in X, which is P AND Q. X is 1 in the rows 010, 100 and 110.",
    "last-gate": "The expression (A AND B) OR (NOT C). The two parts in brackets are purple. The word OR is between them, outside the brackets, and it is marked as the last gate. Its output goes to X.",
    "draw-steps": "Three drawings of the same circuit. In drawing 1 there is only the last gate, OR, joined to X. In drawing 2 an AND gate and a NOT gate are added on its left. In drawing 3 the inputs A, B and C are joined too.",
    "read-circuit": "The circuit for X = (NOT A) AND (NOT B). The wire after the first NOT gate is labelled NOT A. The wire after the second NOT gate is labelled NOT B. The AND gate joins the two parts.",
    "same-output": "Two circuits side by side. (NOT A) AND (NOT B) has three gates. NOT (A OR B) has two gates. Their truth tables are the same: X is 1, 0, 0, 0.",
    "sprinkler": "A garden sprinkler next to dry soil, with a sun and no rain. B is 0, because the button is not pressed. D is 1, because the soil is dry. W is 0, because it is not raining. So X is 1 and the sprinkler is on.",
    "hidden-gates": "Words in a story and the gates that they can mean. No can mean NOT. But only if can mean AND. But not can mean AND with NOT. Either can mean OR.",
    "expected": "Two lists of outputs side by side, for the eight rows from 000 to 111. The expected output is 1, 0, 1, 0, 1, 0, 1, 1. The circuit gives 1, 0, 1, 1, 1, 1, 1, 1. Rows 011 and 101 are different, and they have a cross.",
    "three-mistakes": "Three mistakes in the circuit for (A AND B) OR (NOT C). In the first, an OR gate is in the place of the AND gate. In the second, the NOT gate is missing. In the third, the wires of B and C are swapped.",
    "rocket": "A rocket on its launch pad with three checks. The crew is ready, so C is 1. There is no fuel leak, so L is 0. The weather is good, so W is 1. The rocket launches, so X is 1.",
})
E1, E2, E3 = "(A OR B) AND (NOT C)", "(A AND B) OR (NOT C)", "(NOT A) AND (NOT B)"
W1, W2, W3 = ["A OR B", "NOT C"], ["A AND B", "NOT C"], ["NOT A", "NOT B"]
LAPTOP, ROCKET = "(B AND L) OR (NOT F)", "(C AND W) AND (NOT L)"
LAPTOP_KEY = ("<ul><li><strong>B</strong> = 1 when the battery is low.</li><li><strong>F</strong> = 1 when the fan works.</li>"
              "<li><strong>L</strong> = 1 when the lid is open.</li><li><strong>X</strong> = 1 when the warning is on.</li></ul>")
ROCKET_KEY = ("<ul><li><strong>C</strong> = 1 when the crew is ready.</li><li><strong>L</strong> = 1 when there is a fuel leak.</li>"
              "<li><strong>W</strong> = 1 when the weather is good.</li><li><strong>X</strong> = 1 when the rocket launches.</li></ul>")

LESSONS = [
 {"id": "three-gates", "title": "Three Gates, Two Working Columns", "summary": "Follow the signals through three gates, and use columns P and Q to find the output.", "steps": [
    learn("Three gates, one output", "<p>A speaker plays when a laptop <strong>or</strong> a tablet is connected, <strong>and</strong> the sound is <strong>not</strong> muted.</p>"
          "<p>This story has the words or, and, not. So the circuit has three gates.</p><p>In the picture, A is the laptop, B is the tablet and C is mute.</p>",
          image=img("three-gates-p-q", "three-gates"), cheat=[{"code": E1, "say": "OR and NOT first, then AND"}]),
    learn("Read the expression in parts", "<p>This is the expression for the speaker: <strong>X = (A OR B) AND (NOT C)</strong>. Do not read it all at once.</p>"
          "<ol><li><strong>Find the brackets.</strong> There are two parts: (A OR B) and (NOT C).</li><li><strong>Find the gate between them.</strong> It is AND. This is the last gate.</li>"
          "<li><strong>Say what each part means.</strong> \u201cA or B is on\u201d, and \u201cC is off\u201d.</li></ol><p>Both parts must be true, because the last gate is AND.</p>", image=img("expression-parts-three-gates", "parts-three")),
    learn("One more working column", "<p>There are two gates in the middle now. So we need two working columns.</p><!--term--><p>P holds A OR B. Q holds NOT C. Then X is P AND Q.</p>",
          terms=[T["Column Q"]], image=img("working-columns-p-q", "two-columns"), cheat=[{"code": "P and Q", "say": "Two working columns for three gates"}]),
    learn("How to write the table", "<p>Write the truth table for <strong>X = (A OR B) AND (NOT C)</strong>. Work on one column at a time, from left to right.</p>"
          "<ol><li><strong>Headings:</strong> A, B, C, P, Q, X. Fill in the eight input rows.</li><li><strong>Column P:</strong> look at A and B only. P = A OR B.</li><li><strong>Column Q:</strong> look at C only. Q = NOT C.</li>"
          "<li><strong>Column X:</strong> now cover A, B and C with your hand. Look at P and Q only. X = P AND Q.</li></ol>", image=img("write-a-table-p-q", "write-pq"), cheat=[{"code": "Column X", "say": "Use the working columns, not the inputs"}]),
    learn("Worked example: find P, Q and X", "<p><strong>Question:</strong> X = (A OR B) AND (NOT C). A is 0, B is 1 and C is 0. What is X?</p>"
          "<ol><li><strong>Find P.</strong> P = A OR B. That is 0 OR 1, so P is 1.</li><li><strong>Find Q.</strong> Q = NOT C. That is NOT 0, so Q is 1.</li>"
          "<li><strong>Find X.</strong> X = P AND Q. That is 1 AND 1, so X is 1.</li></ol><p><strong>Answer:</strong> X = 1.</p>"),
    learn("Try the switches", "<p>Tap <strong>A</strong>. The lamp comes on. Then tap <strong>C</strong>. The lamp goes off.</p><p>Watch P and Q each time.</p>", circuit=live(E1, work=W1)),
    quiz("X = (A OR B) AND (NOT C). What does column Q hold?", ["NOT C", "A OR B", "The final output", "Input C"], 1, "P holds the first part in brackets. Q holds the second part, NOT C."),
    quiz("A is 1, B is 1 and C is 1. What is X?", ["0", "1", "2", "111"], 3, "P = 1 OR 1, so P is 1. Q = NOT 1, so Q is 0. X = 1 AND 0, so X is 0.", title="Predict, then switch on", circuit=predict(E1, A=1, B=1, C=1)),
    fill("Tap the words to finish each line.", ["X = (A OR B) AND (NOT C)", "P = A [[OR]] B", "Q = [[NOT]] C", "X = P [[AND]] Q"], ["X", "1"],
         "Each part in brackets gets its own column. Then the last gate joins P and Q."),
    table("P and Q are filled in for you. Use them to fill in X.", E1, "X is 1 only when P and Q are both 1. That is in the rows 010, 100 and 110.", work=W1, work_given=True),
    table("Now fill in P, Q and X. The first two rows are done for you.", E2, "P is 1 in the last two rows. Q is the opposite of C. X is 1 when P is 1, when Q is 1, or both.", given=2, work=W2),
    build("Find the mistake: NOT is in the wrong place", glitch("I hid the NOT gate at the end. Hee hee!") + "<p>This circuit must do <strong>X = (A OR B) AND (NOT C)</strong>. It has the right gates, but the NOT is in the wrong place.</p>"
          "<ol><li>Tap the NOT gate. Tap <strong>Delete</strong>.</li><li>Join the AND gate to X.</li><li>Add a NOT gate between C and the AND gate.</li></ol>",
          E1, "Read the brackets. Which letter is next to NOT?", start="NOT ((A OR B) AND C)", most=3,
          steps=["1. Tap the NOT gate, then tap Delete.", "2. Join the AND gate to X.", "3. Tap NOT to add a NOT gate.", "4. Join C to the NOT gate.", "5. Join the NOT gate to the bottom dot of the AND gate."]),
    build("Your turn: the speaker", "<p>A speaker plays when a laptop <strong>or</strong> a tablet is connected, <strong>and</strong> the sound is <strong>not</strong> muted.</p>"
          "<ul><li><strong>L</strong> = 1 when the laptop is connected.</li><li><strong>M</strong> = 1 when the sound is muted.</li><li><strong>T</strong> = 1 when the tablet is connected.</li><li><strong>X</strong> = 1 when the speaker plays.</li></ul>"
          "<p>Build the circuit with three gates.</p>", "(L OR T) AND (NOT M)", "The laptop and the tablet belong together. The word \u201cnot\u201d is about mute only.", most=3, order="LTM", scene="speaker"),
    remember(31, "You followed the signals through three gates.")]},

 {"id": "expression-to-circuit", "title": "From Expression to Circuit", "summary": "Read a logic expression, find its last gate and build the circuit.", "steps": [
    learn("Find the last gate", "<p>An expression tells you how to draw a circuit. But where do you start?</p><p>Start at the end. Find the gate that gives X.</p><!--term-->",
          terms=[T["Last gate"]], image=img("find-the-last-gate", "last-gate"), cheat=[{"code": "Last gate", "say": "Outside the brackets. It joins to X"}]),
    learn("Draw it in three steps", "<p>Now draw the circuit from right to left.</p><ol><li><strong>Draw the last gate.</strong> Join it to X.</li><li><strong>Draw a gate for each part in brackets.</strong> Join them to the last gate.</li>"
          "<li><strong>Add the inputs.</strong> Join each letter to its gate.</li></ol>", image=img("draw-in-three-steps", "draw-steps"), cheat=[{"code": "Draw a circuit", "say": "Last gate, then the brackets, then the inputs"}]),
    learn("Worked example: from expression to circuit", "<p><strong>Question:</strong> Draw the circuit for X = (NOT A) AND (B OR C).</p>"
          "<ol><li><strong>Last gate.</strong> AND is outside the brackets. So AND joins to X.</li><li><strong>Brackets.</strong> They hold NOT A and B OR C. So draw a NOT gate and an OR gate.</li>"
          "<li><strong>Inputs.</strong> A goes into the NOT gate. B and C go into the OR gate.</li></ol><p><strong>Answer:</strong></p>", circuit=plain("(NOT A) AND (B OR C)", work=["NOT A", "B OR C"])),
    quiz("What is the last gate in X = (A OR B) AND (NOT C)?", ["AND", "OR", "NOT", "There is no last gate"], 2, "AND is outside the brackets. So its output goes to X."),
    quiz("How many gates do you need for X = (NOT A) OR (B AND C)?", ["3", "2", "4", "1"], 0, "Count the gate words: NOT, OR, AND. That is three gates."),
    quiz("X = (A AND B) OR (NOT C). Which gate does input C go into?", ["The NOT gate", "The AND gate", "The OR gate", "No gate"], 3, "The brackets hold NOT C. So C goes into the NOT gate first."),
    learn("Try the switches", "<p>This is <strong>X = (A AND B) OR (NOT C)</strong>. The lamp is on at the start, because NOT C is 1.</p><p>Find the three rows that turn the lamp off.</p>", circuit=live(E2, work=W2)),
    quiz("A is 0, B is 1 and C is 1. What is X?", ["0", "1", "2", "011"], 1, "P = 0 AND 1, so P is 0. Q = NOT 1, so Q is 0. X = 0 OR 0, so X is 0.", title="Predict, then switch on", circuit=predict(E2, A=0, B=1, C=1)),
    fill("Tap the words to finish each line.", ["X = (A AND B) OR (NOT C)", "The last gate is [[OR]].", "A and B go into the [[AND]] gate.", "C goes into the [[NOT]] gate."], ["X", "lamp"],
         "OR is outside the brackets, so it is the last gate. The other two gates are inside the brackets."),
    build("Find the mistake: the last gate", glitch("The last gate is the best one to break!") + "<p>This circuit must do <strong>X = (A AND B) OR (NOT C)</strong>. But its last gate is wrong.</p>"
          "<ol><li>Find the gate that joins to X. Delete it.</li><li>Read the expression. Add the right gate.</li><li>Join the wires.</li></ol>",
          E2, "The last gate is the word between the two brackets.", start="(A AND B) AND (NOT C)", most=3,
          steps=["1. Tap the AND gate that joins to X, then tap Delete.", "2. Tap OR to add an OR gate.", "3. Join the AND gate and the NOT gate to the OR gate.", "4. Join the OR gate to X."]),
    build("Your turn: build it from the expression", "<p>Build the circuit for <strong>X = (NOT A) OR (B AND C)</strong>.</p><ol><li>Find the last gate.</li><li>Add the gates for the two parts in brackets.</li><li>Join the inputs.</li></ol>",
          "(NOT A) OR (B AND C)", "OR is the last gate. NOT A and B AND C go into it.", most=3),
    remember(32, "You turned an expression into a circuit.")]},

 {"id": "circuit-to-expression", "title": "From Circuit to Expression", "summary": "Read a circuit from its inputs to its output, and write its logic expression.", "steps": [
    learn("Start at the inputs", "<p>Now go the other way. You have a circuit, and you write its expression.</p><p>Start on the left. Write what each gate does on the wire after it.</p><p>Then join the parts at the last gate.</p>",
          image=img("read-from-the-inputs", "read-circuit"), cheat=[{"code": "Read a circuit", "say": "Start at the inputs. Write each part on its wire"}]),
    learn("Worked example: from circuit to expression", "<p><strong>Question:</strong> Write the expression for this circuit.</p><!--circuit-->"
          "<ol><li><strong>Top gate.</strong> A and B go into an OR gate. Write (A OR B).</li><li><strong>Bottom gate.</strong> C goes into a NOT gate. Write (NOT C).</li>"
          "<li><strong>Last gate.</strong> An AND gate joins the two parts.</li></ol><p><strong>Answer:</strong> X = (A OR B) AND (NOT C).</p>", circuit=plain(E1)),
    learn("Check your expression", "<p>You wrote an expression. Is it right? Use these four checks.</p>"
          "<ol><li><strong>Output:</strong> does it start with X = ?</li><li><strong>Gates:</strong> count the gate words. Then count the gates in the drawing. They must match.</li><li><strong>Brackets:</strong> count ( and ). You need the same number of each.</li>"
          "<li><strong>One row:</strong> choose a row and put in the numbers. Does your expression give the same X as the circuit?</li></ol>", cheat=[{"code": "Check it", "say": "Output, gates, brackets, one row"}]),
    learn("Try the switches", "<p>A museum has a green light. It is on when the door is <strong>not</strong> open <strong>and</strong> the alarm is <strong>not</strong> on.</p>"
          "<p>A = 1 means that the door is open. B = 1 means that the alarm is on.</p><p>How many rows turn the green light on?</p>", circuit=live(E3, work=W3)),
    learn("Different expression, same output", "<p>Look at <strong>(NOT A) AND (NOT B)</strong>. It says: A is off and B is off.</p><p>Now look at <strong>NOT (A OR B)</strong>. It says: no input is on.</p><p>They mean the same thing. So their X columns are the same.</p>",
          image=img("same-output-two-ways", "same-output"), cheat=[{"code": E3, "say": "Same output as NOT (A OR B)"}]),
    quiz("Which expression matches this circuit?", ["(NOT A) OR (NOT B)", "(NOT A) AND (NOT B)", "NOT (A OR B)", "(NOT A) OR B"], 0, "Each input goes through its own NOT gate. Then an OR gate joins the two parts.", title="Read the circuit", circuit=plain("(NOT A) OR (NOT B)")),
    quiz("A is 0 and B is 1. What is X?", ["0", "1", "2", "01"], 2, "P = NOT 0, so P is 1. Q = NOT 1, so Q is 0. X = 1 AND 0, so X is 0.", title="Predict, then switch on", circuit=predict(E3, A=0, B=1)),
    fill("Tap the words to finish each line.", ["Start at the [[inputs]].", "Put [[brackets]] around each part.", "Write the [[last]] gate outside them."], ["lamps", "first"],
         "Work from left to right. The gate that joins to X comes last."),
    table("Fill in P, Q and X for X = (NOT A) AND (NOT B).", E3, "P is the opposite of A. Q is the opposite of B. X is 1 only in the first row.", work=W3),
    build("Find the mistake: the wrong last gate", glitch("Only one row turns the lamp on? I want three!") + "<p>This circuit must do <strong>X = (NOT A) AND (NOT B)</strong>. But it does (NOT A) OR (NOT B).</p>"
          "<ol><li>Tap <strong>A</strong> only. The lamp should be off.</li><li>Find the wrong gate. Delete it.</li><li>Add the right gate and join the wires.</li></ol>",
          E3, "The two NOT gates are right. Look at the gate that joins to X.", start="(NOT A) OR (NOT B)", most=3,
          steps=["1. Tap the OR gate, then tap Delete.", "2. Tap AND to add an AND gate.", "3. Join the two NOT gates to the AND gate.", "4. Join the AND gate to X."]),
    write_expr("Write the expression for this circuit.", E2, "The AND gate gives A AND B. The NOT gate gives NOT C. The last gate is OR.", circuit=plain(E2)),
    write_expr("Write the expression for this circuit. The gates have no names this time.", "(NOT A) AND (B OR C)", "The top gate is NOT, so it gives NOT A. The bottom gate gives B OR C. The last gate is AND.", circuit=plain("(NOT A) AND (B OR C)", unnamed=True)),
    build("Bonus: only two gates", "<p><strong>Bonus:</strong> this one is extra. You can press Continue at any time.</p>"
          "<p>The green light of the museum uses <strong>X = (NOT A) AND (NOT B)</strong>. That is three gates.</p><p>Glitch says that two gates are not enough. Show him that he is wrong!</p>"
          "<p>Build a circuit with the same output. Use only <strong>two</strong> gates.</p>",
          "NOT (A OR B)", "Think of the two expressions with the same output. The other one says: no input is on.", most=2, optional=True),
    remember(33, "You can read a circuit and write its expression.")]},

 {"id": "story-to-circuit", "title": "From Story to Circuit", "summary": "Find the gates that hide in a story, write the expression and build the circuit.", "steps": [
    learn("A story is a problem to solve", "<p>In an exam, a story like this is called a problem statement.</p><!--term--><p>Work in three steps.</p>"
          "<ol><li><strong>Give each input a letter.</strong> Write what 1 means.</li><li><strong>Underline the gate words:</strong> and, or, not.</li><li><strong>Put the parts that belong together in brackets.</strong></li></ol>",
          terms=[T["Problem statement"]], image=img("garden-sprinkler", "sprinkler"), cheat=[{"code": "Problem statement", "say": "Letters first, then gate words, then brackets"}]),
    learn("Look for hidden gates", "<p>Some stories do not say and, or, not. The gates hide in other words.</p><p>\u201cThere is <strong>no</strong> rain\u201d means NOT rain.</p><p>\u201c<strong>But only if</strong> it is dry\u201d means AND it is dry.</p>",
          image=img("hidden-gate-words", "hidden-gates"), cheat=[{"code": "no", "say": "Can mean NOT"}, {"code": "but only if", "say": "Can mean AND"}, {"code": "but not", "say": "Can mean AND with NOT"}]),
    learn("Worked example: the sprinkler", "<p><strong>Story:</strong> A sprinkler is on when the button is pressed or the soil is dry. But it is not on when it rains.</p>"
          "<ol><li><strong>Letters.</strong> B = 1 the button is pressed. D = 1 the soil is dry. W = 1 it is raining.</li><li><strong>First part.</strong> \u201cButton or dry\u201d gives (B OR D).</li>"
          "<li><strong>Second part.</strong> \u201cNot when it rains\u201d gives (NOT W).</li><li><strong>Last gate.</strong> \u201cBut\u201d means that both parts must be true. So use AND.</li></ol>"
          "<p><strong>Answer:</strong> X = (B OR D) AND (NOT W).</p>", circuit=live("(B OR D) AND (NOT W)", work=["B OR D", "NOT W"])),
    quiz("\u201cYou can swim, but only if a lifeguard is here.\u201d Which gate is \u201cbut only if\u201d?", ["AND", "OR", "NOT", "No gate"], 1, "Both things must be true. So the gate is AND."),
    quiz("You win when you have a coin and a star, or when you find the key. Which expression is right?", ["(C AND S) OR K", "C AND (S OR K)", "(C OR S) AND K", "(C AND S) AND K"], 3,
         "The coin and the star belong together, so they go in brackets. The key is enough on its own."),
    quiz("The sprinkler: B is 1, D is 0 and W is 1. What is X?", ["0", "1", "2", "101"], 0, "P = 1 OR 0, so P is 1. Q = NOT 1, so Q is 0. X = 1 AND 0, so X is 0. It is raining, so the sprinkler stays off.", title="Predict, then switch on",
         circuit=predict("(B OR D) AND (NOT W)", B=1, D=0, W=1)),
    fill("A light is on when it is dark, but only if there is no guest asleep. Tap the words to finish each line.", ["D = 1 when it is dark.", "S = 1 when a guest is asleep.", "\u201cBut only if\u201d means [[AND]].", "\u201cNo\u201d means [[NOT]].", "X = [[D]] AND (NOT S)"], ["OR", "X"],
         "Both parts must be true: it is dark, and no guest is asleep."),
    table("Fill in the truth table for the sprinkler. The first two rows are done for you.", "(B OR D) AND (NOT W)", "P is 0 only when B and D are both 0. Q is the opposite of W. X is 1 when both are 1.", given=2, work=["B OR D", "NOT W"]),
    write_expr("Read the story. Write the expression.", LAPTOP, "\u201cBattery low and lid open\u201d gives B AND L. \u201cFan is not working\u201d gives NOT F. The word \u201cor\u201d joins the two parts.",
               html="<p>A laptop shows a warning when the battery is low <strong>and</strong> the lid is open. <strong>Or</strong> it shows a warning when the fan is <strong>not</strong> working.</p>" + LAPTOP_KEY, title="Your turn: write it"),
    build("Your turn: build it", "<p>Now build the circuit for the laptop warning: <strong>X = (B AND L) OR (NOT F)</strong>.</p>" + LAPTOP_KEY, LAPTOP, "OR is the last gate. Which two gates go into it?", most=3, order="BLF", scene="laptop"),
    build("Your turn: a heater", "<p>A heater is on when the room is cold <strong>and</strong> someone is home. <strong>But only if</strong> there is <strong>no</strong> open window.</p>"
          "<ul><li><strong>C</strong> = 1 when the room is cold.</li><li><strong>H</strong> = 1 when someone is home.</li><li><strong>W</strong> = 1 when a window is open.</li><li><strong>X</strong> = 1 when the heater is on.</li></ul>"
          "<p>Write the expression on paper first. Then build the circuit.</p>", "(C AND H) AND (NOT W)", "All three parts must be true. \u201cNo\u201d means that W goes through a NOT gate.", most=3, order="CHW", scene="heater"),
    remember(34, "You found the gates in a story and built the circuit.")]},

 {"id": "find-the-mistake", "title": "Find the Mistake", "summary": "Test every row of a circuit, find the row that is wrong and fix the gate or wire.", "steps": [
    learn("Compare every row", "<p>How do you know that a circuit is right? You test it.</p><!--term--><p>Look at each row. Compare the output of your circuit with the expected output.</p><p>If they are different, there is a mistake.</p>",
          terms=[T["Expected output"]], image=img("compare-every-row", "expected"), cheat=[{"code": "Expected output", "say": "What X should be in each row"}]),
    learn("How to write the expected output", "<p>You need the expected output before you test. It comes from the expression, not from the circuit.</p>"
          "<ol><li>Write the truth table for the expression. Use P and Q.</li><li>Set the switches to row 1. Look at the lamp.</li><li>Is it the same as X in your table? Then go to the next row.</li><li>Is it different? Stop. You found a wrong row.</li></ol>"),
    learn("Three common mistakes", "<p>Most mistakes are one of these three.</p><ol><li><strong>Wrong gate.</strong> For example, OR in place of AND.</li><li><strong>Missing NOT.</strong> The signal is not changed to its opposite.</li>"
          "<li><strong>Swapped wires.</strong> Two inputs go to the wrong gates.</li></ol>", image=img("three-common-mistakes", "three-mistakes"), cheat=[{"code": "3 mistakes", "say": "Wrong gate, missing NOT, swapped wires"}]),
    learn("Worked example: use P and Q", "<p><strong>Question:</strong> A circuit must do X = (A AND B) OR (NOT C). When A is 0, B is 1 and C is 1, it gives 1. What is wrong?</p>"
          "<ol><li><strong>Expected output.</strong> P should be 0 AND 1, which is 0. Q should be NOT 1, which is 0. So X should be 0.</li>"
          "<li><strong>Look at the circuit.</strong> Its Q is 0, which is right. But its P is 1.</li><li><strong>Find the gate.</strong> The gate that makes P is wrong. 0 OR 1 is 1, so it is an OR gate.</li></ol>"
          "<p><strong>Answer:</strong> The first gate is OR. It should be AND.</p>", circuit=live("(A OR B) OR (NOT C)", work=["A OR B", "NOT C"])),
    true_false("A circuit is right in seven rows and wrong in one row. So the circuit is correct.", False, "One wrong row means that there is a mistake. Every row must be right."),
    quiz("A circuit must do (A OR B) AND (NOT C). Its NOT gate is missing. A is 1, B is 0 and C is 0. X should be 1. What does this circuit give?", ["0", "1", "2", "100"], 2,
         "P = 1 OR 0, so P is 1. C goes straight to the AND gate, so X = 1 AND 0. That is 0, and it should be 1.", title="Predict, then switch on", circuit=predict("(A OR B) AND C", A=1, B=0, C=0)),
    quiz("In a wrong row, P is right but Q is wrong. Where do you look first?", ["At the gate that makes Q", "At the gate that makes P", "At the lamp", "At all the switches"], 1, "P is right, so its gate is right. The mistake is in the part that makes Q."),
    fill("Tap the words to finish each line.", ["Test [[every]] row.", "Compare X with the [[expected]] output.", "In a wrong row, look at P and [[Q]]."], ["one", "first"], "Test all the rows. Then P and Q show you which part to check."),
    table("Work out the expected output of X = (A AND B) AND (NOT C).", "(A AND B) AND (NOT C)", "X is 1 in only one row: 110. A and B are 1, and C is 0.", work=W2),
    build("Mistake 1: wrong gate", glitch("Round one! I swapped a gate. Can you find it?") + "<p>This circuit must do <strong>X = (A AND B) OR (NOT C)</strong>. One gate is wrong.</p>"
          "<ol><li>Turn on <strong>B</strong> and <strong>C</strong>. The lamp should be off.</li><li>Which gate gives the wrong output?</li><li>Delete it and add the right gate.</li></ol>",
          E2, "Read the first brackets. Which gate do A and B need?", start="(A OR B) OR (NOT C)", most=3,
          steps=["1. Tap the OR gate that A and B go into, then tap Delete.", "2. Tap AND to add an AND gate.", "3. Join A and B to the AND gate.", "4. Join the AND gate to the top dot of the OR gate."]),
    build("Mistake 2: missing NOT", glitch("Round two! I was hungry, so I ate a gate.") + "<p>This circuit must do <strong>X = (A OR B) AND (NOT C)</strong>. One gate is missing.</p>"
          "<ol><li>Turn on only <strong>A</strong>. The lamp should be on.</li><li>Count the gate words in the expression. Then count the gates.</li><li>Add the missing gate.</li></ol>",
          E1, "C goes straight to the AND gate. What does the expression say about C?", start="(A OR B) AND C", most=3,
          steps=["1. Tap NOT to add a NOT gate.", "2. Join C to the NOT gate.", "3. Join the NOT gate to the bottom dot of the AND gate. The old wire goes away."]),
    build("Mistake 3: swapped wires", glitch("Round three! I mixed up your wires.") + "<p>This circuit must do <strong>X = (A AND B) OR (NOT C)</strong>. The gates are right, but two wires are swapped.</p>"
          "<ol><li>Look at the NOT gate. Which input goes into it?</li><li>Join the right input to the NOT gate.</li><li>Join the other input to the AND gate.</li></ol>",
          E2, "The expression says NOT C. So C goes into the NOT gate.", start="(A AND C) OR (NOT B)", most=3,
          steps=["1. Join C to the NOT gate. The old wire goes away.", "2. Join B to the bottom dot of the AND gate. The old wire goes away."]),
    remember(35, "You tested circuits, found three mistakes and fixed them.")]},

 {"id": "rocket-launch", "title": "Quiz and Project: Rocket Launch", "summary": "Check what you know about three gates, then plan, build and test the launch circuit of a rocket.", "steps": [
    learn("Four steps for every problem", "<p>You will soon build the launch circuit of a rocket. Use these four steps.</p>"
          "<ol><li><strong>Story:</strong> find the inputs and the gate words.</li><li><strong>Expression:</strong> write it with brackets.</li><li><strong>Circuit:</strong> start with the last gate.</li><li><strong>Truth table:</strong> test every row.</li></ol>",
          image=img("rocket-three-checks", "rocket"), cheat=[{"code": "4 steps", "say": "Story, expression, circuit, truth table"}]),
    quiz("How many working columns do you need for a circuit with three gates?", ["2", "1", "3", "8"], 1, "The last gate gives X. The other two gates give P and Q.", title="Question 1 of 10"),
    quiz("What is the last gate in X = (NOT A) OR (B AND C)?", ["OR", "AND", "NOT", "X"], 3, "OR is outside the brackets, so it gives X.", title="Question 2 of 10"),
    quiz("X = (A OR B) AND (NOT C). A is 1, B is 0 and C is 0. What is X?", ["1", "0", "2", "100"], 0, "P = 1 OR 0, so P is 1. Q = NOT 0, so Q is 1. X = 1 AND 1, so X is 1.", title="Question 3 of 10"),
    true_false("(NOT A) AND (NOT B) gives the same output as NOT (A OR B).", True, "Both give 1 only when A and B are both 0.", title="Question 4 of 10"),
    quiz("Which expression matches this circuit?", [E2, E1, "(A AND B) AND (NOT C)", "(A AND C) OR (NOT B)"], 2, "A and B go into an AND gate. C goes into a NOT gate. The last gate is OR.", title="Question 5 of 10", circuit=plain(E2)),
    quiz("X = (NOT A) AND (NOT B). Which inputs make X = 1?", ["A = 0 and B = 0", "A = 0 and B = 1", "A = 1 and B = 0", "A = 1 and B = 1"], 1, "Both NOT gates must give 1. So both inputs must be 0.", title="Question 6 of 10"),
    quiz("A door opens with a card or a code, but not when the alarm is on. A = 1 alarm on. C = 1 card. N = 1 code number. Which expression is right?", ["(C OR N) AND (NOT A)", "(C AND N) OR (NOT A)", "NOT ((C OR N) AND A)", "(C OR N) AND A"], 3,
         "The card or the code is enough, so use OR. \u201cBut not\u201d means AND with NOT.", title="Question 7 of 10"),
    quiz("Your circuit gives the wrong output in one row. What do you do?", ["Find the mistake and fix it", "Leave it, because one row is not important", "Delete the row", "Change the expected output"], 0, "Every row must be right. Look at P and Q in the wrong row.", title="Question 8 of 10"),
    {**fill("Tap the words to finish each line.", ["X = (NOT A) AND (B OR C)", "P = [[NOT]] A", "Q = B [[OR]] C", "X = P [[AND]] Q"], ["X", "1"], "Each part in brackets gets its own column. AND joins P and Q."), "title": "Question 9 of 10: fill in the blanks"},
    {**fill("Tap the words to finish each line.", ["To draw a circuit, start with the [[last]] gate.", "To read a circuit, start at the [[inputs]].", "To test a circuit, check every [[row]]."], ["lamp", "middle"],
            "Draw from right to left. Read from left to right. Then test all the rows."), "title": "Question 10 of 10: fill in the blanks"},
    write_expr("Read the story. Write the expression.", ROCKET, "All three parts must be true, so AND joins them. \u201cBut not if there is a leak\u201d means AND (NOT L).",
               html="<p>The rocket launches when the crew is ready <strong>and</strong> the weather is good. <strong>But not</strong> if there is a fuel leak.</p>" + ROCKET_KEY, title="Project 1 of 3: write the expression", project=True),
    build("Project 2 of 3: build the circuit", "<p>Now build the launch circuit: <strong>X = (C AND W) AND (NOT L)</strong>.</p>" + ROCKET_KEY + "<p>Use three gates. Start with the last gate, if you like.</p>",
          ROCKET, "The crew and the weather go into one AND gate. The leak goes through a NOT gate.", most=3, order="CWL", scene="rocket", project=True),
    table("Fill in the truth table for your rocket.", ROCKET, "The rocket launches in only one row: 101. The crew is ready, there is no leak and the weather is good.",
          title="Project 3 of 3: test the rocket", work=["C AND W", "NOT L"], html=ROCKET_KEY, circuit=plain(ROCKET, work=["C AND W", "NOT L"], order=["C", "W", "L"]), project=True),
    remember(36, "Lift-off! You turned one story into three gates and eight rows.")]},
]

if __name__ == "__main__":
    save(3, LESSONS)
