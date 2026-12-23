"""Builds content/logic-course/section-2.json (Logic Gates Basic, Section 2 Pairs). Run: python3 scripts/make_logic_section2.py
Key words, Remember boxes and the project were approved by Mark (claude/logic-gates-basic-section2-proposal.md). Helpers, tests and the wording
rule: see make_logic_section1.py. Diagrams: section_2 in make_logic_diagrams.py. Importing this file adds its key words, Remember points and alt
text to the lists of Section 1 (Remember boxes 21 to 26), so the notes and diagrams scripts find them in one place."""
from make_logic_section1 import T, REM, ALT, glitch, img, live, predict, plain, only_table, learn, quiz, true_false, fill, table, build, write_expr, remember, save

T.update({
    "Working column": {"word": "Working column", "say": "An extra column in a truth table. It holds the output of a gate in the middle of the circuit. We call it P.", "eg": "P = A AND B"},
    "Brackets": {"word": "Brackets", "say": "Marks that show which part to work out first.", "eg": "NOT (A AND B): do A AND B first", "mark": "(A AND B)"},
    "Binary order": {"word": "Binary order", "say": "The order we list the rows in. Count up in binary, so no row is missed.", "eg": "000, 001, 010, 011"},
})
REM.update({
    21: ["The output of one gate can be the input of the next gate.", "Fill in column P first. Then use P to find X."],
    22: ["Work out the brackets first.", "NOT (A AND B) and (NOT A) AND B give different outputs."],
    23: ["NOT (A OR B) gives 1 only when both inputs are 0.", "In A OR (NOT B), the NOT changes B only."],
    24: ["Three inputs make 8 rows.", "Each new input doubles the number of rows.", "Three inputs joined with AND give 1 only when all three are 1."],
    25: ["Moving the brackets can change the output.", "Work out the brackets first and write the answer in column P."],
    26: ["Find the part of the story that belongs together. Put it in brackets.", "Test all 8 rows before you submit."],
})
ALT.update({
    "parts-two": "The expression X = NOT (A AND B) with labels. X is the output. NOT is the second gate. A AND B is in brackets, and it is the first gate. Below: do the brackets first, then NOT.",
    "write-p": "How to write the truth table for X = NOT (A AND B) in three steps. Step 1: write the headings A, B, P, X and the four input rows. Step 2: fill in P, which is A AND B: 0, 0, 0, 1. Step 3: fill in X, which is NOT P: 1, 1, 1, 0.",
    "write-eight": "How to write the inputs of a table with eight rows. Column A is four 0s, then four 1s. Column B is two 0s, then two 1s, and again. Column C is 0, 1, 0, 1 all the way down.",
    "write-eight-x": "How to write the truth table for X = (A AND B) OR C when the eight input rows are there. Step 2: fill in P, which is A AND B. It is 1 in the last two rows. Step 3: fill in X, which is P OR C: 0, 1, 0, 1, 0, 1, 1, 1.",
    "car-doors": "A car seen from above with its left door closed and its right door open. L is 1 and R is 0. An AND gate gives 0, because both doors are not closed. A NOT gate changes the 0 to 1, so the car beeps and X is 1.",
    "two-gates": "The circuit for X = NOT (A AND B). A and B go into an AND gate. The wire that leaves the AND gate is called P. P goes into a NOT gate, and the NOT gate gives X.",
    "work-column": "A truth table with columns A, B, P and X. P is A AND B, and it gives 0, 0, 0, 1. X is NOT P, and it gives 1, 1, 1, 0. Step 1 is to fill in P from A and B. Step 2 is to fill in X from P.",
    "brackets": "Two expressions with the bracket part marked. In NOT (A AND B), do A AND B first and then NOT. In (NOT A) AND B, do NOT A first and then AND.",
    "not-place": "Two circuits side by side. In NOT (A AND B), the NOT gate is after the AND gate, and X gives 1, 1, 1, 0. In (NOT A) AND B, the NOT gate is on input A only, and X gives 0, 1, 0, 0.",
    "hotel-sign": "Two hotel room doors. In the first room there is no guest and no cleaner, so G is 0 and C is 0, and the Free sign is on. In the second room there is a guest, so G is 1 and C is 0, and the sign is off.",
    "not-one": "The circuit for X = A OR (NOT B). Input A goes straight to the OR gate and does not change. Input B goes through a NOT gate first, so it becomes the opposite.",
    "coaster": "A roller coaster with three checks. The belt is closed, so B is 1. The bar is down, so D is 1. Start is pressed, so S is 1. All three are 1, so the ride starts and X is 1.",
    "eight-rows": "How to list three inputs. Column A is 0 four times and then 1 four times. Column B is 0, 0, 1, 1, 0, 0, 1, 1. Column C is 0, 1, 0, 1, 0, 1, 0, 1. The eight rows count in binary from 0 to 7.",
    "doubling": "The number of rows doubles with each new input. One input makes 2 rows, two inputs make 4 rows, and three inputs make 8 rows.",
    "move": "Two circuits that use the same gates. In (A AND B) OR C, the AND gate comes first and five rows give 1. In A AND (B OR C), the OR gate comes first and only three rows give 1.",
    "story-brackets": "A story turned into an expression. The chest opens with the key or the code, but only if the guard is away. The part key or code is marked, because it belongs together. It becomes K OR C in brackets. Then AND G is added, so X = (K OR C) AND G.",
})
P_AND, AB_C, A_BC = ["A AND B"], "(A AND B) OR C", "A AND (B OR C)"
CHEST = "(K OR C) AND G"
CHEST_KEY = ("<ul><li><strong>C</strong> = 1 when the code is right.</li><li><strong>G</strong> = 1 when the guard is away.</li>"
             "<li><strong>K</strong> = 1 when you have the key.</li><li><strong>X</strong> = 1 when the chest opens.</li></ul>")

LESSONS = [
 {"id": "join-two-gates", "title": "Join Two Gates", "summary": "Send the output of one gate into the next gate, and use a working column to find the answer.", "steps": [
    learn("One gate feeds the next", "<p>A car beeps when its two front doors are <strong>not both closed</strong>.</p>"
          "<p>First, an AND gate checks both doors. It gives 1 when both are closed.</p><p>Then a NOT gate gives the opposite. So the car beeps when a door is open.</p>", image=img("car-door-beep", "car-doors")),
    learn("The circuit and the expression", "<p>The output of the AND gate goes into the NOT gate. We call this middle wire <strong>P</strong>.</p>"
          "<p>The logic expression is <strong>X = NOT (A AND B)</strong>. The brackets show the part that comes first.</p>",
          image=img("join-two-gates", "two-gates"), cheat=[{"code": "NOT (A AND B)", "say": "AND first, then NOT"}, {"code": "P", "say": "The wire between two gates"}]),
    learn("How to write it", "<p>You know how to write an expression with one gate. For two gates, start at the gate next to the inputs.</p>"
          "<ol><li><strong>Write the first gate.</strong><br><code>A AND B</code></li><li><strong>Put brackets around it.</strong> Now it is one part.<br><code>(A AND B)</code></li><li><strong>Write the next gate.</strong> NOT goes in front of the part.<br><code>NOT (A AND B)</code></li>"
          "<li><strong>Write the output in front.</strong><br><code>X = NOT (A AND B)</code></li></ol><p>Say: \u201cX is NOT, open bracket, A AND B, close bracket\u201d. It means \u201cnot both\u201d.</p>",
          image=img("expression-parts-two-gates", "parts-two"), cheat=[{"code": "(A AND B)", "say": "Brackets make one part out of a gate and its inputs"}]),
    learn("A column for P", "<p>It is hard to do two gates in your head. So we write down the middle step.</p><!--term--><p>Now each step uses only one gate.</p>",
          terms=[T["Working column"]], image=img("working-column", "work-column"), cheat=[{"code": "Working column", "say": "Fill in P first, then use P to find X"}]),
    learn("How to write the table", "<p>Write the truth table for <strong>X = NOT (A AND B)</strong>. Finish one column before you start the next.</p>"
          "<ol><li><strong>Headings and inputs.</strong> Write A, B, P and X. Fill in 00, 01, 10, 11.</li><li><strong>Column P.</strong> Look at A and B only. Work out A AND B for all four rows.</li>"
          "<li><strong>Column X.</strong> Now look at P only. Write the opposite of P in every row.</li></ol>", image=img("write-a-table-p", "write-p"), cheat=[{"code": "A, B, P, X", "say": "The order of the headings: inputs, working column, output"}]),
    learn("Worked example: find P, then X", "<p><strong>Question:</strong> X = NOT (A AND B). A is 1 and B is 0. What is X?</p>"
          "<ol><li><strong>Do the first gate.</strong> P = A AND B. That is 1 AND 0, so P is 0.</li><li><strong>Do the next gate.</strong> X = NOT P. That is NOT 0, so X is 1.</li></ol>"
          "<p><strong>Answer:</strong> X = 1.</p>"),
    learn("Try the switches", "<p>Tap <strong>A</strong> and <strong>B</strong>. Watch P first. Then watch X.</p><p>X is always the opposite of P.</p>", circuit=live("NOT (A AND B)", work=P_AND)),
    quiz("What does column P hold?", ["The output of the first gate", "The final output of the circuit", "A new input for the circuit", "The number of gates"], 2,
         "P is the output of the gate in the middle. It is also the input of the next gate."),
    quiz("A is 1 and B is 1. What is X?", ["0", "1", "2", "11"], 0, "P = 1 AND 1, so P is 1. X = NOT 1, so X is 0.", title="Predict, then switch on", circuit=predict("NOT (A AND B)", A=1, B=1)),
    fill("Tap the words to finish each line.", ["P = A [[AND]] B", "X = [[NOT]] P", "Find [[P]] first, then find X."], ["OR", "B"],
         "The AND gate comes first and gives P. Then the NOT gate changes P to its opposite."),
    table("P is filled in for you. Use it to fill in X.", "NOT (A AND B)", "X is the opposite of P in every row.", work=P_AND, work_given=True),
    table("Now fill in both columns for X = NOT (A AND B).", "NOT (A AND B)", "P is 1 only in the last row. X is the opposite of P, so X is 0 only in the last row.", work=P_AND),
    write_expr("Write the expression for this circuit. Write the first gate in brackets, then put NOT in front.", "NOT (A AND B)", "The AND gate comes first, so A AND B goes in brackets. NOT comes next. So X = NOT (A AND B).", circuit=plain("NOT (A AND B)")),
    build("Find the mistake: a gate is missing", glitch("Yum! That gate tasted like cheese.") + "<p>This circuit must do <strong>X = NOT (A AND B)</strong>. But every row is wrong.</p>"
          "<ol><li>Read the expression. Which gate is missing?</li><li>Add the gate.</li><li>Join it between the AND gate and X.</li></ol>",
          "NOT (A AND B)", "The first word of the expression is NOT. Is there a NOT gate on the board?", start="A AND B", most=2,
          steps=["1. Tap NOT to add a NOT gate.", "2. Join the AND gate to the NOT gate.", "3. Join the NOT gate to X. The old wire goes away."]),
    build("Your turn: the car door beep", "<p>A car beeps when its two front doors are <strong>not both closed</strong>.</p>"
          "<ul><li><strong>L</strong> = 1 when the left door is closed.</li><li><strong>R</strong> = 1 when the right door is closed.</li><li><strong>X</strong> = 1 when the car beeps.</li></ul>"
          "<p>Build the circuit. Then test all four rows.</p>", "NOT (L AND R)", "First check that both doors are closed. Then turn the answer around.", most=2, scene="beep"),
    remember(21, "You joined two gates and found the output one step at a time.")]},

 {"id": "where-the-not-goes", "title": "Where the NOT Goes", "summary": "Learn what brackets do, and see how moving a NOT gate changes the output.", "steps": [
    learn("Brackets come first", "<p>In maths, 2 \u00d7 (3 + 4) means \u201cadd first, then multiply\u201d. Logic works in the same way.</p><!--term--><p>The part in brackets is the gate nearest to the inputs.</p>",
          terms=[T["Brackets"]], image=img("brackets-first", "brackets"), cheat=[{"code": "( )", "say": "Work out this part first"}]),
    learn("A NOT on one input", "<p>Look at <strong>X = (NOT A) AND B</strong>. The brackets say: do NOT A first.</p><p>Only input A goes through the NOT gate. B goes straight to the AND gate.</p><p>So here, P = NOT A.</p>",
          circuit=plain("(NOT A) AND B", work=["NOT A"]), cheat=[{"code": "(NOT A) AND B", "say": "NOT on A only, then AND"}]),
    learn("Same gates, different output", "<p>Both circuits have one NOT gate and one AND gate. But the NOT is in a different place.</p><p>Read the two X columns. They are not the same.</p>", image=img("not-in-two-places", "not-place")),
    learn("Read the brackets aloud", '<p>First find the brackets. Then ask: is NOT inside them, or outside?</p><div class="table-wrap"><table class="lesson-table"><thead><tr><th scope="col">Expression</th><th scope="col">What it says</th><th scope="col">First gate</th></tr></thead><tbody><tr><td><strong>NOT&nbsp;(A&nbsp;AND&nbsp;B)</strong></td><td>Not both of them</td><td>AND</td></tr><tr><td><strong>(NOT&nbsp;A)&nbsp;AND&nbsp;B</strong></td><td>A is off, and B is on</td><td>NOT, on A</td></tr><tr><td><strong>A&nbsp;AND&nbsp;(NOT&nbsp;B)</strong></td><td>A is on, and B is off</td><td>NOT, on B</td></tr></tbody></table></div><p>When you write an expression, use the same idea. Put brackets around the part that comes first.</p>',
          cheat=[{"code": "NOT ( ... )", "say": "NOT changes the whole part in the brackets"}, {"code": "(NOT A)", "say": "NOT changes A only"}]),
    learn("Worked example: brackets first", "<p><strong>Question:</strong> X = (NOT A) AND B. A is 0 and B is 1. What is X?</p>"
          "<ol><li><strong>Find the brackets.</strong> They hold NOT A.</li><li><strong>Work them out.</strong> P = NOT 0, so P is 1.</li><li><strong>Do the next gate.</strong> X = P AND B. That is 1 AND 1, so X is 1.</li></ol>"
          "<p><strong>Answer:</strong> X = 1.</p>"),
    learn("Try the switches", "<p>Tap the switches. Find the only row that turns the lamp on.</p>", circuit=live("(NOT A) AND B", work=["NOT A"])),
    quiz("X = NOT (A AND B). What do you work out first?", ["A AND B", "NOT A", "NOT B", "It does not matter"], 1, "A AND B is in brackets, so it comes first. NOT comes after it."),
    quiz("A is 1 and B is 1. What is X?", ["0", "1", "2", "11"], 3, "P = NOT 1, so P is 0. X = 0 AND 1, so X is 0.", title="Predict, then switch on", circuit=predict("(NOT A) AND B", A=1, B=1)),
    quiz("Which expression matches this circuit?", ["(NOT A) AND B", "NOT (A AND B)", "A AND (NOT B)", "(NOT A) OR B"], 2, "The NOT gate is on input A only. Then an AND gate joins it with B.", title="Read the circuit", circuit=plain("(NOT A) AND B")),
    fill("Tap the words to finish each line.", ["X = (NOT A) AND B", "P = [[NOT]] A", "X = P [[AND]] B", "Work out the [[brackets]] first."], ["OR", "letters"],
         "The brackets hold NOT A, so P = NOT A. Then P goes into the AND gate with B."),
    table("Fill in both columns for X = (NOT A) AND B.", "(NOT A) AND B", "P is the opposite of A. X is 1 only when P and B are both 1.", work=["NOT A"]),
    write_expr("Write the expression for this circuit. Look with care: which input does the NOT gate change?", "A AND (NOT B)", "B goes through the NOT gate, so write (NOT B). A goes straight to the AND gate. So X = A AND (NOT B).", circuit=plain("A AND (NOT B)")),
    build("Find the mistake: NOT is in the wrong place", glitch("I moved one little gate. Nobody will see it!") + "<p>This circuit must do <strong>X = (NOT A) AND B</strong>. It has the right gates, but the NOT is in the wrong place.</p>"
          "<ol><li>Tap the NOT gate. Tap <strong>Delete</strong>.</li><li>Add a NOT gate again.</li><li>Join it between A and the AND gate.</li></ol>",
          "(NOT A) AND B", "Only A goes through the NOT gate. The AND gate goes straight to X.", start="NOT (A AND B)", most=2,
          steps=["1. Tap the NOT gate, then tap Delete.", "2. Join the AND gate to X.", "3. Tap NOT to add a NOT gate.", "4. Join A to the NOT gate.", "5. Join the NOT gate to the top dot of the AND gate."]),
    build("Your turn: a shop door", "<p>A shop door opens when it is <strong>not</strong> locked <strong>and</strong> someone is near.</p>"
          "<ul><li><strong>L</strong> = 1 when the door is locked.</li><li><strong>N</strong> = 1 when someone is near.</li><li><strong>X</strong> = 1 when the door opens.</li></ul>"
          "<p>Build the circuit. Then test all four rows.</p>", "(NOT L) AND N", "The word \u201cnot\u201d is about the lock only. So only L goes through a NOT gate.", most=2, scene="shop"),
    remember(22, "You can read brackets, and you put the NOT in the right place.")]},

 {"id": "or-with-not", "title": "OR with NOT", "summary": "Join an OR gate and a NOT gate in two ways, and compare the outputs.", "steps": [
    learn("Not one or the other", "<p>A hotel room has a sign that says \u201cFree\u201d. It is on when there is <strong>no</strong> guest and <strong>no</strong> cleaner inside.</p>"
          "<p>First, an OR gate asks: is a guest or a cleaner inside?</p><p>Then a NOT gate gives the opposite.</p>", image=img("hotel-free-sign", "hotel-sign")),
    learn("NOT after OR", "<p>The expression is <strong>X = NOT (A OR B)</strong>. The brackets come first, so P = A OR B.</p><p>X is 1 in only <strong>one</strong> row: the first one.</p>",
          circuit=plain("NOT (A OR B)", table=True, work=["A OR B"]), cheat=[{"code": "NOT (A OR B)", "say": "1 only when both inputs are 0"}]),
    learn("Worked example: NOT after OR", "<p><strong>Question:</strong> X = NOT (A OR B). A is 0 and B is 1. What is X?</p>"
          "<ol><li><strong>Work out the brackets.</strong> P = 0 OR 1, so P is 1.</li><li><strong>Do the next gate.</strong> X = NOT 1, so X is 0.</li></ol><p><strong>Answer:</strong> X = 0.</p>"),
    quiz("A is 0 and B is 0. What is X?", ["1", "0", "2", "00"], 0, "P = 0 OR 0, so P is 0. X = NOT 0, so X is 1.", title="Predict, then switch on", circuit=predict("NOT (A OR B)", A=0, B=0)),
    learn("NOT on one input", "<p>Now look at <strong>X = A OR (NOT B)</strong>. The NOT gate is on B only.</p><p>A goes straight to the OR gate. It does not change.</p>",
          image=img("not-on-one-input", "not-one"), cheat=[{"code": "A OR (NOT B)", "say": "NOT on B only, then OR"}]),
    learn("Try the switches", "<p>Here, P = NOT B. Tap the switches and watch P change.</p><p>Find the only row where the lamp is off.</p>", circuit=live("A OR (NOT B)", work=["NOT B"])),
    quiz("X = A OR (NOT B). Which input does the NOT gate change?", ["Only B", "Only A", "Both A and B", "No input"], 3, "The brackets hold NOT B. So only B goes through the NOT gate."),
    quiz("How many rows of X = NOT (A OR B) give 1?", ["1", "2", "3", "4"], 1, "Only the row 00 gives 1. In the other rows, OR gives 1 and NOT changes it to 0."),
    fill("Tap the words to finish each line.", ["NOT (A OR B): do [[OR]] first.", "A OR (NOT B): do [[NOT]] first.", "NOT (0 OR 0) = [[1]]"], ["AND", "0", "2"],
         "The gate inside the brackets always comes first. NOT (0 OR 0) is NOT 0, and that is 1."),
    write_expr("Write the expression for this circuit. Start with the part in brackets.", "A OR (NOT B)", "The NOT gate is on B, so write (NOT B). Then OR joins it with A. So X = A OR (NOT B).", circuit=plain("A OR (NOT B)")),
    table("Fill in both columns for X = NOT (A OR B).", "NOT (A OR B)", "P is 0 only in the first row. So X is 1 only in the first row.", work=["A OR B"]),
    table("Fill in both columns for X = A OR (NOT B).", "A OR (NOT B)", "P is the opposite of B. X is 0 only when A is 0 and P is 0.", work=["NOT B"]),
    build("Find the mistake: NOT is on the wrong input", glitch("Two inputs, one NOT. I picked the wrong one for you!") + "<p>This circuit must do <strong>X = A OR (NOT B)</strong>. But the NOT gate is on the wrong input.</p>"
          "<ol><li>Tap the NOT gate. Tap <strong>Delete</strong>.</li><li>Join A straight to the OR gate.</li><li>Put a NOT gate between B and the OR gate.</li></ol>",
          "A OR (NOT B)", "Look inside the brackets. Which letter is next to NOT?", start="(NOT A) OR B", most=2,
          steps=["1. Tap the NOT gate, then tap Delete.", "2. Join A to the top dot of the OR gate.", "3. Tap NOT to add a NOT gate.", "4. Join B to the NOT gate.", "5. Join the NOT gate to the bottom dot of the OR gate."]),
    build("Your turn: the hotel sign", "<p>The \u201cFree\u201d sign is on when there is <strong>not</strong> a guest <strong>or</strong> a cleaner inside.</p>"
          "<ul><li><strong>C</strong> = 1 when a cleaner is inside.</li><li><strong>G</strong> = 1 when a guest is inside.</li><li><strong>X</strong> = 1 when the sign is on.</li></ul>"
          "<p>Build the circuit. Then test all four rows.</p>", "NOT (C OR G)", "First ask if anyone is inside. Then turn the answer around.", most=2, scene="hotel"),
    remember(23, "You joined OR and NOT in two ways, and you know how they are different.")]},

 {"id": "three-inputs", "title": "Three Inputs, Eight Rows", "summary": "Add a third input, list all eight rows in binary order and join three inputs with AND.", "steps": [
    learn("Three checks", "<p>A roller coaster has three checks. The belt is closed, the bar is down <strong>and</strong> Start is pressed.</p><p>All three must be true. Then the ride starts.</p>", image=img("coaster-three-checks", "coaster")),
    learn("Two AND gates", "<p>Each AND gate has only two inputs. So three inputs need <strong>two</strong> AND gates.</p>"
          "<p>The first gate joins A and B. The second gate joins P and C.</p><p>The logic expression is <strong>X = (A AND B) AND C</strong>.</p>",
          circuit=plain("(A AND B) AND C", work=P_AND), cheat=[{"code": "(A AND B) AND C", "say": "1 only when all three are 1"}]),
    learn("Eight rows", "<p>Three inputs can be set in eight ways. So the truth table has <strong>8 rows</strong>.</p><!--term--><p>Look at column C. It changes in every row. Column A changes only once.</p>",
          terms=[T["Binary order"]], image=img("eight-rows", "eight-rows"), cheat=[{"code": "000 to 111", "say": "The 8 rows for three inputs: count from 0 to 7"}]),
    learn("Why does it double?", "<p>Take the 4 rows for A and B. Now add C.</p><p>Each old row becomes two rows. One has C = 0 and one has C = 1.</p><p>So 4 rows become 8 rows.</p>",
          image=img("rows-double", "doubling"), cheat=[{"code": "2, 4, 8", "say": "Rows for 1, 2 and 3 inputs"}]),
    learn("How to write the eight rows", "<p>You do not need to remember the rows. Fill in one column at a time, from top to bottom.</p>"
          "<ol><li><strong>Column A:</strong> write four 0s, then four 1s.</li><li><strong>Column B:</strong> write two 0s, then two 1s. Then do it again.</li><li><strong>Column C:</strong> write 0, 1, 0, 1, 0, 1, 0, 1.</li>"
          "<li><strong>Check:</strong> the first row is 000. The last row is 111. No row is there two times.</li></ol>", image=img("write-eight-rows", "write-eight"),
          cheat=[{"code": "Column A", "say": "Four 0s, then four 1s"}, {"code": "Column B", "say": "Two 0s, two 1s, two 0s, two 1s"}, {"code": "Column C", "say": "0, 1, 0, 1, all the way down"}]),
    learn("Worked example: three inputs", "<p><strong>Question:</strong> X = (A AND B) AND C. A is 1, B is 1 and C is 0. What is X?</p>"
          "<ol><li><strong>Work out the brackets.</strong> P = 1 AND 1, so P is 1.</li><li><strong>Do the next gate.</strong> X = P AND C. That is 1 AND 0, so X is 0.</li></ol><p><strong>Answer:</strong> X = 0.</p>"),
    learn("Try the switches", "<p>Tap the three switches. Turn the lamp on.</p><p>How many of the eight rows give 1?</p>", circuit=live("(A AND B) AND C", work=P_AND)),
    quiz("How many rows does a truth table with three inputs have?", ["8", "3", "6", "4"], 1, "Two inputs make 4 rows. One more input doubles it, so there are 8 rows."),
    quiz("The rows are in binary order. Which row comes after 011?", ["100", "111", "010", "101"], 0, "011 is 3 in binary. The next number is 4, and 4 is 100."),
    quiz("A is 1, B is 0 and C is 1. What is X?", ["0", "1", "2", "101"], 2, "P = 1 AND 0, so P is 0. X = 0 AND 1, so X is 0.", title="Predict, then switch on", circuit=predict("(A AND B) AND C", A=1, B=0, C=1)),
    fill("Tap the words to finish each line.", ["Three inputs make [[8]] rows.", "The first row is [[000]].", "The last row is [[111]]."], ["6", "001", "100"],
         "Count in binary from 000 to 111. That is 0 to 7, which is 8 rows."),
    table("Fill in P and X. The first two rows are done for you.", "(A AND B) AND C", "P is 1 in the last two rows. X is 1 only in the last row, where C is 1 too.", given=2, work=P_AND),
    write_expr("Write the expression for this circuit. Put the first gate in brackets.", "(A OR B) OR C", "A and B go into the first gate, so write (A OR B). Then the second OR gate joins it with C. So X = (A OR B) OR C.", circuit=plain("(A OR B) OR C")),
    build("Find the mistake: the wrong gate", glitch("Three checks are boring. With my gate, C is enough!") + "<p>This circuit must do <strong>X = (A AND B) AND C</strong>. But the lamp comes on too often.</p>"
          "<ol><li>Tap <strong>C</strong> only. Is the lamp right?</li><li>Find the wrong gate. Delete it.</li><li>Add the right gate and join the wires.</li></ol>",
          "(A AND B) AND C", "All three inputs must be 1. So both gates are the same kind.", start=AB_C, most=2,
          steps=["1. Tap the OR gate, then tap Delete.", "2. Tap AND to add another AND gate.", "3. Join the first AND gate and C to the new AND gate.", "4. Join the new AND gate to X."]),
    build("Your turn: the roller coaster", "<p>The ride starts when the belt is closed, the bar is down <strong>and</strong> Start is pressed.</p>"
          "<ul><li><strong>B</strong> = 1 when the belt is closed.</li><li><strong>D</strong> = 1 when the bar is down.</li><li><strong>S</strong> = 1 when Start is pressed.</li><li><strong>X</strong> = 1 when the ride starts.</li></ul>"
          "<p>Build the circuit with two gates.</p>", "(B AND D) AND S", "Join two of the inputs first. Then join the result with the third input.", most=2, scene="coaster"),
    remember(24, "You can list eight rows in order, and you can join three inputs.")]},

 {"id": "and-with-or", "title": "AND with OR", "summary": "Mix AND and OR in one circuit, and see how moving the brackets changes the output.", "steps": [
    learn("Two ways to get a yes", "<p>You can play a game when your homework is done <strong>and</strong> your room is tidy. <strong>Or</strong> you can play when it is a holiday.</p>"
          "<p>The first two things belong together. So they go in brackets.</p><p>The expression looks like this: <strong>X = (A AND B) OR C</strong>.</p>",
          circuit=plain(AB_C, work=P_AND), cheat=[{"code": AB_C, "say": "AND first, then OR"}]),
    learn("Move the brackets", "<p>Now put the brackets around B OR C. The OR gate comes first.</p><p>The letters and the gates are the same. But the output is different.</p>",
          image=img("move-the-brackets", "move"), cheat=[{"code": A_BC, "say": "OR first, then AND"}]),
    learn("How to write the expression", "<p><strong>Story:</strong> You can play when your homework is done and your room is tidy. Or you can play on a holiday.</p>"
          "<ol><li><strong>Letters.</strong> A = 1 homework done. B = 1 room tidy. C = 1 holiday.</li><li><strong>Find the two things that belong together.</strong> They are A and B. Put them in brackets with their gate:<br><code>(A AND B)</code></li>"
          "<li><strong>Add the other gate and the last letter.</strong> The story says \u201cor\u201d:<br><code>(A AND B) OR C</code></li><li><strong>Write the output in front:</strong><br><code>X = (A AND B) OR C</code></li></ol>"
          "<p>Say: \u201cX is A AND B, in brackets, OR C\u201d.</p>"),
    learn("How to write the table", "<p>Write the truth table for <strong>X = (A AND B) OR C</strong>.</p>"
          "<ol><li><strong>Headings:</strong> A, B, C, P, X. Fill in the eight input rows.</li><li><strong>Column P:</strong> look at A and B. Write 1 where both are 1. C does not matter yet.</li>"
          "<li><strong>Column X:</strong> look at P and C. Write 1 where one of them is 1, or both.</li></ol>", image=img("write-a-table-eight", "write-eight-x")),
    learn("Worked example: AND first", "<p><strong>Question:</strong> X = (A AND B) OR C. A is 0, B is 1 and C is 1. What is X?</p>"
          "<ol><li><strong>Work out the brackets.</strong> P = 0 AND 1, so P is 0.</li><li><strong>Do the next gate.</strong> X = P OR C. That is 0 OR 1, so X is 1.</li></ol><p><strong>Answer:</strong> X = 1.</p>"),
    learn("Worked example: OR first", "<p><strong>Question:</strong> X = A AND (B OR C). The inputs are the same: A is 0, B is 1 and C is 1. What is X?</p>"
          "<ol><li><strong>Work out the brackets.</strong> P = 1 OR 1, so P is 1.</li><li><strong>Do the next gate.</strong> X = A AND P. That is 0 AND 1, so X is 0.</li></ol><p><strong>Answer:</strong> X = 0. The brackets changed the answer.</p>"),
    learn("Try the switches", "<p>This circuit does AND first. Turn on only <strong>C</strong>. The lamp comes on.</p><p>Then find the other rows that give 1.</p>", circuit=live(AB_C, work=P_AND)),
    learn("Try the other circuit", "<p>This circuit does OR first. Turn on only <strong>C</strong>. The lamp stays off.</p><p>Which switch must always be on here?</p>", circuit=live(A_BC, work=["B OR C"])),
    quiz("A is 0, B is 0 and C is 1. What is X?", ["1", "0", "2", "001"], 3, "P = 0 AND 0, so P is 0. X = 0 OR 1, so X is 1.", title="Predict, then switch on", circuit=predict(AB_C, A=0, B=0, C=1)),
    quiz("Which expression matches this circuit?", [A_BC, AB_C, "(A OR B) AND C", "A OR (B AND C)"], 0, "B and C go into the OR gate first. Then A joins at the AND gate.", title="Read the circuit", circuit=plain(A_BC)),
    fill("Tap the words to finish each line.", ["X = (A AND B) OR C", "P = A [[AND]] B", "X = P [[OR]] C", "[[Brackets]] come first."], ["NOT", "Letters"],
         "A AND B is in brackets, so it gives P. Then P goes into the OR gate with C."),
    table("Fill in P and X. The first two rows are done for you.", AB_C, "P is 1 in the last two rows. X is 1 when P is 1, when C is 1, or both.", given=2, work=P_AND),
    table("P is filled in for you. Use A and P to fill in X.", A_BC, "X = A AND P. So X can be 1 only in the last four rows, where A is 1.", work=["B OR C"], work_given=True),
    write_expr("Write the expression for this circuit. Which gate comes first?", "(A OR B) AND C", "A and B go into the OR gate first, so write (A OR B). Then AND joins it with C. So X = (A OR B) AND C.", circuit=plain("(A OR B) AND C")),
    build("Find the mistake: the brackets moved", glitch("I picked up the brackets and ran. Catch me!") + "<p>This circuit must do <strong>X = (A AND B) OR C</strong>. But it does A AND (B OR C).</p>"
          "<ol><li>Read the brackets. Which gate must come first?</li><li>Delete both gates and start again.</li></ol>",
          AB_C, "A and B go into the AND gate. C goes into the last gate.", start=A_BC, most=2),
    build("Your turn: a night door", "<p>At night, a shop door opens with a button <strong>or</strong> a card. It works only when the alarm is off.</p>"
          "<ul><li><strong>A</strong> = 1 when the alarm is off.</li><li><strong>B</strong> = 1 when the button is pressed.</li><li><strong>C</strong> = 1 when the card is right.</li><li><strong>X</strong> = 1 when the door opens.</li></ul>"
          "<p>Build the circuit. Then test the rows.</p>", A_BC, "The button and the card belong together. Do that part first.", most=2, scene="nightdoor"),
    remember(25, "You can mix AND and OR, and you know why brackets matter.")]},

 {"id": "treasure-chest", "title": "Quiz and Project: Treasure Chest", "summary": "Check what you know about pairs of gates, then build the lock of a treasure chest.", "steps": [
    learn("Find the part that belongs together", "<p>You will soon build the lock of a treasure chest. First, learn how to find the brackets in a story.</p>"
          "<ol><li><strong>Underline</strong> the words and, or, not.</li><li><strong>Find the part</strong> that belongs together. Put it in brackets.</li><li><strong>Add the last gate</strong> outside the brackets.</li></ol>",
          image=img("story-with-brackets", "story-brackets"), cheat=[{"code": "Story to brackets", "say": "The part that belongs together goes in brackets"}]),
    quiz("What do you work out first in X = (A OR B) AND C?", ["A OR B", "B AND C", "A AND C", "Any part you like"], 1, "A OR B is in brackets, so it comes first.", title="Question 1 of 10"),
    quiz("X = NOT (A AND B). Which inputs make X = 0?", ["A = 1 and B = 1", "A = 0 and B = 1", "A = 1 and B = 0", "A = 0 and B = 0"], 3, "P is 1 only when both inputs are 1. Then NOT changes it to 0.", title="Question 2 of 10"),
    quiz("X = NOT (A OR B). Which inputs make X = 1?", ["A = 0 and B = 0", "A = 0 and B = 1", "A = 1 and B = 0", "A = 1 and B = 1"], 0, "P is 0 only when both inputs are 0. Then NOT changes it to 1.", title="Question 3 of 10"),
    true_false("NOT (A AND B) and (NOT A) AND B always give the same output.", False, "They are different. When A = 0 and B = 0, the first gives 1 and the second gives 0.", title="Question 4 of 10"),
    quiz("How many rows does a truth table with three inputs have?", ["8", "3", "4", "6"], 2, "The rows go from 000 to 111. That is 8 rows.", title="Question 5 of 10"),
    quiz("Which expression matches this circuit?", ["A OR (NOT B)", "NOT (A OR B)", "(NOT A) OR B", "A AND (NOT B)"], 1, "The NOT gate is on input B only. Then an OR gate joins it with A.", title="Question 6 of 10", circuit=plain("A OR (NOT B)")),
    quiz("X = (A AND B) OR C. A is 1, B is 0 and C is 0. What is X?", ["0", "1", "2", "100"], 3, "P = 1 AND 0, so P is 0. X = 0 OR 0, so X is 0.", title="Question 7 of 10"),
    quiz("A fan is on when it is hot and the window is not open. H = 1 means hot. W = 1 means open. Which expression is right?", ["H AND (NOT W)", "NOT (H AND W)", "(NOT H) AND W", "H OR (NOT W)"], 2,
         "The word \u201cnot\u201d is about the window only. So NOT goes on W.", title="Question 8 of 10"),
    {**fill("Tap the words to finish each line.", ["X = A AND (B OR C)", "P = B [[OR]] C", "X = A [[AND]] P", "P goes in a [[working]] column."], ["NOT", "last"],
            "B OR C is in brackets, so it gives P. Then A AND P gives X."), "title": "Question 9 of 10: fill in the blanks"},
    {**fill("Tap the words to finish each line.", ["Work out the [[brackets]] first.", "Count the rows in [[binary]].", "Each new input [[doubles]] the rows."], ["lamps", "halves"],
            "Brackets show what comes first. Binary order means that you never miss a row."), "title": "Question 10 of 10: fill in the blanks"},
    write_expr("Read the story. Write the expression for the lock.", CHEST, "The key and the code belong together, so write (K OR C). Then AND joins them with G. So X = (K OR C) AND G.", title="Project: plan the lock",
               html="<p>A treasure chest opens with the key <strong>or</strong> the code. But the guard must be away too.</p>" + CHEST_KEY, project=True),
    build("Project 1 of 3: the key or the code", "<p>A treasure chest opens with the key <strong>or</strong> the code. But it opens only if the guard is away.</p>"
          "<p>Start with the first part. Build <strong>X = K OR C</strong>.</p>"
          "<ul><li><strong>C</strong> = 1 when the code is right.</li><li><strong>K</strong> = 1 when you have the key.</li></ul>", "K OR C", "One of them is enough. This part needs one gate.", order="KC", project=True),
    build("Project 2 of 3: add the guard", "<p>Now add the guard. The chest opens with the key or the code, <strong>and</strong> the guard must be away.</p>" + CHEST_KEY +
          "<p>The first gate is on the board. Add one more gate to make <strong>X = (K OR C) AND G</strong>.</p>",
          CHEST, "The OR gate and G are the two inputs of the new gate.", start="K OR C", most=2, order="KCG", scene="chest", project=True,
          steps=["1. Tap AND to add an AND gate.", "2. Join the OR gate to the AND gate.", "3. Join G to the other dot of the AND gate.", "4. Join the AND gate to X. The old wire goes away."]),
    table("Fill in the truth table for your chest.", CHEST, "The chest opens in three rows: 011, 110 and 111. In each one, the guard is away and you have the key, the code or both.",
          title="Project 3 of 3: test the chest", work=["K OR C"], html=CHEST_KEY, circuit=plain(CHEST, work=["K OR C"], order=["K", "C", "G"]), project=True),
    remember(26, "Your treasure chest works! You turned one story into two gates and eight rows.")]},
]

if __name__ == "__main__":
    save(2, LESSONS)
