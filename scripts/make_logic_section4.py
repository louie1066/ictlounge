"""Builds content/logic-course/section-4.json (Logic Gates Basic, Section 4 Bigger Circuits). Run: python3 scripts/make_logic_section4.py
Key words, Remember boxes and the project were approved by Mark (claude/logic-gates-basic-section4-proposal.md). Helpers, tests and the wording
rule: see make_logic_section1.py. Diagrams: section_4 in make_logic_diagrams.py. Importing this file adds its key words, Remember points and alt
text to the lists of Section 1 (Remember boxes 41 to 46). New here: live pictures ("scene", js/logic-scenes.js), glitch() and optional bonus tasks."""
from make_logic_section1 import T, REM, ALT, glitch, img, live, predict, plain, learn, quiz, true_false, fill, table, build, write_expr, remember, save, LC

T.update({
    "Junction": {"word": "Junction", "say": "A dot where one wire splits. The same signal goes along every branch.", "eg": "A goes to the OR gate and to the AND gate"},
    "Column R": {"word": "Column R", "say": "A third working column. It holds the output of one more gate in the middle of the circuit.", "eg": "R = NOT Q"},
    "Sub-circuit": {"word": "Sub-circuit", "say": "A small circuit inside a bigger circuit.", "eg": "(A OR B) AND C"},
    "Equivalent circuits": {"word": "Equivalent circuits", "say": "Circuits with different gates that give the same output in every row.", "eg": "A AND (B OR C) and (A AND B) OR (A AND C)"},
    "Majority": {"word": "Majority", "say": "More than half.", "eg": "2 of 3 judges say yes"},
})
REM.update({
    41: ["A dot means that the wires are joined. No dot means that they only cross.", "One input can go to many gates. It has the same value at each gate."],
    42: ["Split a big circuit into small parts. Work out one part at a time.", "Work from the inputs to X. Fill in P, Q and R first."],
    43: ["Two circuits are equivalent when every row gives the same output.", "Fewer gates can do the same job."],
    44: ["With three inputs, a majority means that two or three of them are 1.", "Three gates check the pairs. Two OR gates join the results."],
    45: ["Write one expression for each part of the story. Then join the parts.", "Test every row before you open the door."],
    46: ["Big circuits are made of small gates. AND, OR and NOT are enough to build them.", "Story, expression, circuit, truth table: you can start from one and find the others."],
})
ALT.update({
    "write-pqr": "How to write the truth table for X = (A OR B) AND (NOT (A AND B)). First the four input rows. Then P, which is A OR B, Q, which is A AND B, and R, which is NOT Q. Last X, which is P AND R: 0, 1, 1, 0.",
    "junction": "Input A is 1. Its wire splits at a dot called a junction. One branch goes to an OR gate and the other goes to an AND gate. Both branches carry the same signal, 1.",
    "joined": "Two pairs of wires. On the left, the wires meet at a dot, so they are joined and share one signal. On the right, the wires cross with no dot, so they are not joined and carry two signals.",
    "column-r": "The circuit for X = (A OR B) AND (NOT (A AND B)) with its truth table. P is A OR B: 0, 1, 1, 1. Q is A AND B: 0, 0, 0, 1. Column R is marked. R is NOT Q: 1, 1, 1, 0. X is P AND R: 0, 1, 1, 0.",
    "sub-circuit": "The circuit for X = ((A OR B) AND C) OR (NOT A). A purple box is drawn around the OR gate and the AND gate. This is a sub-circuit. It does (A OR B) AND C. The NOT gate and the last OR gate are outside the box.",
    "big-table": "A truth table with columns A, B, C, P, Q, R and X. P is A OR B. Q is P AND C. R is NOT A. X is Q OR R, and it gives 1, 1, 1, 1, 0, 1, 0, 1.",
    "equivalent": "Two circuits with an equals sign between them. (A AND B) OR (A AND C) has three gates. A AND (B OR C) has two gates. Below them is one output for both: 0, 0, 0, 0, 0, 1, 1, 1.",
    "take-out": "Three steps. Start with (A AND B) OR (A AND C). A is in both brackets, so write A once. The result is A AND (B OR C), which has two gates and not three.",
    "majority": "Three judges vote in four ways. No judge says yes, so X is 0. One judge says yes, so X is 0. Two judges say yes, which is a majority, so X is 1. Three judges say yes, which is a majority, so X is 1.",
    "majority-circuit": "The majority circuit with five gates. Three AND gates check the pairs: A and B give P, B and C give Q, A and C give R. Two OR gates join P, Q and R to give X.",
    "escape-plan": "A plan of the professor's lab. When the alarm is off, so A is 0, pull the lever: L = 1 opens the door. When the alarm is on, so A is 1, use the code: C = 1 opens the door.",
})
XOR, BIG, THREE, TWO = "(A OR B) AND (NOT (A AND B))", "((A OR B) AND C) OR (NOT A)", "(A AND B) OR (A AND C)", "A AND (B OR C)"
MAJOR, MAJOR4 = "((A AND B) OR (B AND C)) OR (A AND C)", "(A AND B) OR (C AND (A OR B))"
W_XOR, W_BIG, W_MAJOR = ["A OR B", "A AND B", "NOT (A AND B)"], ["A OR B", "(A OR B) AND C", "NOT A"], ["A AND B", "B AND C", "A AND C"]
STAIRS, GHOST, SNACK3, SNACK2 = "(D OR U) AND (NOT (D AND U))", "(NOT L) AND (V OR (NOT M))", "(C AND M) OR (C AND T)", "C AND (M OR T)"
DOOR, W_DOOR = "(L AND (NOT A)) OR (A AND C)", ["NOT A", "L AND (NOT A)", "A AND C"]


def key(*means):
    """key("A the alarm is on", ...): the list that says what 1 means for each letter."""
    return "<ul>" + "".join(f"<li><strong>{m[0]}</strong> = 1 when {m[2:]}.</li>" for m in means) + "</ul>"


GHOST_KEY = key("L the lights are on", "M the music is playing", "V a visitor is near", "X the ghost jumps out")
SNACK_KEY = key("C you put in a coin", "M you press the milkshake button", "T you press the toffee button", "X the robot gives a snack")
VOTE_KEY = key("A judge A says yes", "B judge B says yes", "C judge C says yes", "X the frog is in the final")
DOOR_KEY = key("A the alarm is on", "C the code is right", "L the lever is pulled down", "X the door opens")
BONUS = "<p><strong>Bonus:</strong> this one is extra. You can press Continue at any time.</p>"

LESSONS = [
 {"id": "one-input-many-gates", "title": "One Input, Many Gates", "summary": "Split a wire so that one input goes to two gates, and use column R.", "steps": [
    learn("The quick-press game", "<p>Two players each have a button, A and B. You get a point when A <strong>or</strong> B presses, <strong>but not both</strong>.</p>"
          "<p>\u201cA or B\u201d needs input A. \u201cNot both\u201d needs input A too. So A must go to two gates.</p><p>We split its wire.</p><!--term-->",
          terms=[T["Junction"]], image=img("junction-one-wire-splits", "junction"), cheat=[{"code": "Junction", "say": "A dot where one wire splits"}]),
    learn("Joined, or only crossing?", "<p>Wires often cross in a big circuit. Look for the dot.</p><p><strong>Dot:</strong> the wires are joined. They carry the same signal.</p><p><strong>No dot:</strong> the wires only cross. They carry two signals.</p>"
          "<p>On our board, a wire can split at the dot of a switch or gate.</p>", image=img("joined-or-crossing", "joined"), cheat=[{"code": "No dot", "say": "The wires cross, but they are not joined"}]),
    learn("Write \u201cbut not both\u201d", "<p>Now write the game as an expression. Write each part, then join the parts.</p>"
          "<ol><li><strong>\u201cA or B presses\u201d</strong> is <code>(A OR B)</code></li><li><strong>\u201cBoth press\u201d</strong> is <code>(A AND B)</code></li><li><strong>\u201cNot both\u201d</strong> is NOT (A AND B). It is one part, so put brackets around all of it:<br><code>(NOT (A AND B))</code></li>"
          "<li><strong>\u201cBut\u201d</strong> means that both parts must be true. So join them with AND.</li></ol><p><code>X = (A OR B) AND (NOT (A AND B))</code></p><p>The letter A is there two times. It is still one input with one value.</p>"),
    learn("Four gates, three working columns", "<p>The game is <strong>X = (A OR B) AND (NOT (A AND B))</strong>. It has four gates.</p><p>The last gate gives X. The other three gates need three working columns.</p><!--term-->",
          terms=[T["Column R"]], image=img("column-r", "column-r"), cheat=[{"code": XOR, "say": "1 when A or B is 1, but not both"}, {"code": "P, Q and R", "say": "Three working columns for four gates"}]),
    learn("How to write the table", "<p>There are only two inputs, so the table has 4 rows. The three gates in the middle need the columns P, Q and R.</p>"
          "<ol><li><strong>Headings:</strong> A, B, P, Q, R, X. Fill in 00, 01, 10, 11.</li><li><strong>Column P:</strong> A OR B.</li><li><strong>Column Q:</strong> A AND B.</li><li><strong>Column R:</strong> NOT Q. So look at column Q only.</li>"
          "<li><strong>Column X:</strong> P AND R. Look at those two columns only.</li></ol>", image=img("write-a-table-p-q-r", "write-pqr")),
    learn("Worked example: both players press", "<p><strong>Question:</strong> X = (A OR B) AND (NOT (A AND B)). A is 1 and B is 1. What is X?</p>"
          "<ol><li><strong>Find P.</strong> P = 1 OR 1, so P is 1.</li><li><strong>Find Q.</strong> Q = 1 AND 1, so Q is 1.</li><li><strong>Find R.</strong> R = NOT Q. That is NOT 1, so R is 0.</li>"
          "<li><strong>Find X.</strong> X = P AND R. That is 1 AND 0, so X is 0.</li></ol><p><strong>Answer:</strong> X = 0. Both players pressed, so there is no point.</p>"),
    learn("Play the game", "<p>Tap <strong>A</strong> and <strong>B</strong>. Get a point. Then press both buttons. What happens?</p>", circuit=live(XOR, work=W_XOR, scene="game")),
    quiz("Two wires cross in a circuit, and there is no dot. What does this mean?", ["They are not joined", "They are joined", "The circuit is broken", "Both wires carry a 1"], 2, "Only a dot joins wires. With no dot, each wire keeps its own signal."),
    quiz("A is 0 and B is 1. What is X?", ["1", "0", "2", "01"], 0, "P = 0 OR 1, so P is 1. Q = 0 AND 1, so Q is 0. R = NOT 0, so R is 1. X = 1 AND 1, so X is 1.", title="Predict, then switch on", circuit=predict(XOR, A=0, B=1)),
    fill("Tap the words to finish each line.", ["X = (A OR B) AND (NOT (A AND B))", "P = A [[OR]] B", "Q = A [[AND]] B", "R = NOT [[Q]]", "X = P AND [[R]]"], ["X", "NOT"],
         "Each gate in the middle gets its own column. R uses Q, and X uses P and R."),
    table("Fill in P, Q, R and X for the game.", XOR, "P is 1 when one or both press. Q is 1 when both press. R is the opposite of Q. X is 1 in the rows 01 and 10.", work=W_XOR),
    build("Find the mistake: Glitch was here", glitch("Hee hee! I ate one of your gates.") + "<p>This circuit must do <strong>X = (A OR B) AND (NOT (A AND B))</strong>. One gate is missing.</p>"
          "<ol><li>Tap <strong>A</strong> only. You should get a point.</li><li>Count the gate words. Then count the gates.</li><li>Add the missing gate and join its wires.</li></ol>",
          XOR, "Which gate goes between the first AND gate and the last AND gate?", start="(A OR B) AND (A AND B)", most=4, scene="game",
          steps=["1. Tap NOT to add a NOT gate.", "2. Join the AND gate that A and B go into to the NOT gate.", "3. Join the NOT gate to the bottom dot of the last AND gate. The old wire goes away."]),
    build("Your turn: the stairs light", "<p>There is a switch at the bottom of the stairs and one at the top. The light is on when one switch is on, <strong>but not both</strong>.</p>"
          + key("D the switch downstairs is on", "U the switch upstairs is on", "X the light is on") + "<p>Build the circuit with four gates. Who is on the dark stairs?</p>",
          STAIRS, "It is the same idea as the game. D and U each go to two gates.", most=4, scene="stairs"),
    remember(41, "You split a wire and built your first circuit with four gates.")]},

 {"id": "split-a-big-circuit", "title": "Split a Big Circuit", "summary": "Break a big circuit into small parts, and work out one part at a time.", "steps": [
    learn("Small parts are easy", "<p>A big circuit can look scary. But it is made of small parts.</p><!--term--><p>Draw a box around one part. Work out its output. Then use it in the next part.</p>",
          terms=[T["Sub-circuit"]], image=img("sub-circuit-in-a-box", "sub-circuit"), cheat=[{"code": "Sub-circuit", "say": "A small circuit inside a bigger circuit"}]),
    learn("One column for each part", "<p>The circuit is <strong>X = ((A OR B) AND C) OR (NOT A)</strong>.</p><p>Start with the brackets inside the other brackets. That is P = A OR B.</p><p>Now Q can use P. So Q = P AND C.</p>",
          image=img("big-circuit-table", "big-table"), cheat=[{"code": BIG, "say": "Inside brackets first: P, then Q, then R, then X"}]),
    learn("Brackets inside brackets", "<p>How do you write a long expression? Start with the smallest part. Add one gate at a time.</p>"
          "<ol><li><strong>First gate:</strong><br><code>(A OR B)</code></li><li><strong>AND joins it with C.</strong> Put new brackets around all of it:<br><code>((A OR B) AND C)</code></li><li><strong>The other part:</strong><br><code>(NOT A)</code></li><li><strong>The last gate joins the two parts:</strong><br><code>((A OR B) AND C) OR (NOT A)</code></li></ol>"
          "<p>To read it, do the same. Find the inside brackets first. Then move out, one step at a time.</p><p><strong>Check:</strong> count ( and ). There are three of each.</p>", cheat=[{"code": "((A OR B) AND C)", "say": "Do the inside brackets first"}]),
    learn("Worked example: one part at a time", "<p><strong>Question:</strong> X = ((A OR B) AND C) OR (NOT A). A is 1, B is 0 and C is 0. What is X?</p>"
          "<ol><li><strong>Find P.</strong> P = 1 OR 0, so P is 1.</li><li><strong>Find Q.</strong> Q = P AND C. That is 1 AND 0, so Q is 0.</li><li><strong>Find R.</strong> R = NOT 1, so R is 0.</li>"
          "<li><strong>Find X.</strong> X = Q OR R. That is 0 OR 0, so X is 0.</li></ol><p><strong>Answer:</strong> X = 0.</p>"),
    learn("Try the switches", "<p>The lamp is on at the start, because NOT A is 1.</p><p>Only two rows turn the lamp off. Can you find them both?</p>", circuit=live(BIG, work=W_BIG)),
    quiz("X = ((A OR B) AND C) OR (NOT A). Why do you find P before Q?", ["Q uses P", "P is the final output", "P has more gates", "Q is always 0"], 1, "Q = P AND C. You cannot find Q until you know P."),
    quiz("A is 0, B is 0 and C is 0. What is X?", ["1", "0", "2", "000"], 3, "P = 0 OR 0, so P is 0. Q = 0 AND 0, so Q is 0. R = NOT 0, so R is 1. X = 0 OR 1, so X is 1.", title="Predict, then switch on", circuit=predict(BIG, A=0, B=0, C=0)),
    fill("Tap the words to finish each line.", ["X = ((A OR B) AND C) OR (NOT A)", "P = A OR B", "Q = [[P]] AND C", "R = [[NOT]] A", "X = Q [[OR]] R"], ["AND", "X"], "Q uses P. The last gate is OR, and it joins Q and R."),
    table("Fill in P, Q, R and X. The first two rows are done for you.", BIG, "R is 1 in the first four rows, because A is 0. So X is 1 there. After that, X is 1 when Q is 1.", given=2, work=W_BIG),
    build("Find the mistake: Glitch was here", glitch("I swapped one gate. You will never find it!") + "<p>This circuit must do <strong>X = ((A OR B) AND C) OR (NOT A)</strong>. One gate is wrong.</p>"
          "<ol><li>Turn on only <strong>A</strong>. The lamp should be off.</li><li>Check one part at a time: P, then Q, then R.</li><li>Delete the wrong gate. Add the right one.</li></ol>",
          BIG, "Q should be P AND C. Which gate does C go into?", start="((A OR B) OR C) OR (NOT A)", most=4,
          steps=["1. Tap the OR gate that C goes into, then tap Delete.", "2. Tap AND to add an AND gate.", "3. Join the first OR gate and C to the AND gate.", "4. Join the AND gate to the top dot of the last OR gate."]),
    write_expr("Read the story. Write the expression.", GHOST, "\u201cThe lights are not on\u201d gives NOT L. \u201cA visitor is near or the music stops\u201d gives V OR (NOT M). The word \u201cand\u201d joins the two parts.",
               html="<p>A ghost lives in a haunted house. It jumps out when the lights are <strong>not</strong> on, <strong>and</strong> a visitor is near <strong>or</strong> the music stops.</p>" + GHOST_KEY + "<p>Tip: \u201cthe music stops\u201d is the opposite of M.</p>", title="Your turn: the haunted house"),
    build("Your turn: wake the ghost", "<p>Now build the haunted house: <strong>X = (NOT L) AND (V OR (NOT M))</strong>.</p>" + GHOST_KEY + "<p>Then tap the switches and wake the ghost!</p>",
          GHOST, "Start with the small part: V OR (NOT M). Then join it to NOT L.", most=4, order="LVM", scene="ghost"),
    remember(42, "You split big circuits into small parts. The ghost is impressed.")]},

 {"id": "same-table-different-circuit", "title": "Same Table, Different Circuit", "summary": "Find two circuits that do the same job, and use fewer gates.", "steps": [
    learn("Two circuits, one job", "<p>These two circuits have different gates. But look at the outputs. Every row is the same.</p><!--term--><p>So you can use the smaller one.</p>",
          terms=[T["Equivalent circuits"]], image=img("equivalent-circuits", "equivalent"), cheat=[{"code": "Equivalent circuits", "say": "Different gates, but the same output in every row"}]),
    learn("How to save a gate", "<p>Look for a letter that is in both brackets. Write it once.</p><p>Here, A AND B or A AND C both need A. So check A once, and then check B OR C.</p><p>Fewer gates use less space and less power.</p>",
          image=img("write-the-letter-once", "take-out"), cheat=[{"code": THREE, "say": "Same output as " + TWO}]),
    learn("Try the three-gate circuit", "<p>This is <strong>X = (A AND B) OR (A AND C)</strong>. Turn A off. Can B or C turn the lamp on?</p>", circuit=live(THREE, work=["A AND B", "A AND C"])),
    learn("Worked example: are they equivalent?", "<p><strong>Question:</strong> Are NOT (A AND B) and (NOT A) OR (NOT B) equivalent?</p>"
          "<ol><li><strong>First output.</strong> NOT (A AND B) gives 1, 1, 1, 0.</li><li><strong>Second output.</strong> (NOT A) OR (NOT B) gives 1, 1, 1, 0.</li><li><strong>Compare every row.</strong> All four rows are the same.</li></ol>"
          "<p><strong>Answer:</strong> Yes. They are equivalent. The first one needs only two gates.</p>"),
    true_false("Two circuits are equivalent when most of their rows are the same.", False, "Every row must be the same. One different row means that they are not equivalent."),
    quiz("This circuit has two gates. A is 1, B is 0 and C is 1. What is X?", ["1", "0", "2", "101"], 2, "B OR C is 0 OR 1, so it is 1. Then A AND 1 is 1.", title="Predict, then switch on", circuit=predict(TWO, A=1, B=0, C=1)),
    quiz("Which circuit is equivalent to (A AND C) OR (B AND C)?", ["C AND (A OR B)", "C OR (A AND B)", "A AND (B OR C)", "(A OR C) AND B"], 0, "C is in both brackets. Write C once, then A OR B is left."),
    fill("Tap the words to finish each line.", ["(A AND B) OR (A AND C)", "The letter in both brackets is [[A]].", "What is left is B [[OR]] C.", "So X = A [[AND]] (B OR C)."], ["NOT", "X"], "Write A once. Then the circuit has two gates, not three."),
    table("Fill in P, Q and X for X = (A OR B) AND (A OR C).", "(A OR B) AND (A OR C)", "X is 1 in the last five rows: 011, 100, 101, 110 and 111.", work=["A OR B", "A OR C"]),
    quiz("You found the output 0, 0, 0, 1, 1, 1, 1, 1. Which smaller circuit gives the same output?", ["A OR (B AND C)", "A AND (B OR C)", "(A OR B) OR C", "(A AND B) AND C"], 3, "A is in both brackets. Write A once. It is on in the last four rows, and B AND C adds the row 011."),
    build("Gate golf 1: the snack robot", "<p>In golf, the fewest hits wins. In <strong>gate golf</strong>, the fewest gates wins!</p>"
          "<p>A robot gives a snack when you put in a coin <strong>and</strong> press milkshake. <strong>Or</strong> when you put in a coin <strong>and</strong> press toffee.</p>" + SNACK_KEY + "<p>First build it with <strong>three</strong> gates, just like the story.</p>",
          SNACK3, "The coin goes to two gates. Split its wire.", most=3, order="MCT", scene="snack"),
    build("Gate golf 2: can you do it with two?", "<p>Build the same robot again. This time use only <strong>two</strong> gates.</p>" + SNACK_KEY + "<p>The robot must work in the same way in every row.</p>",
          SNACK2, "Which letter is in both brackets of (C AND M) OR (C AND T)? Use it once.", most=2, scene="snack"),
    remember(43, "You are a gate golf champion. Same job, fewer gates.")]},

 {"id": "majority-vote", "title": "The Majority Vote", "summary": "Build a voting machine with five gates for a talent show with three judges.", "steps": [
    learn("Will the frog win?", "<p>A singing frog is in a talent show. Three judges vote yes (1) or no (0).</p><p>The frog goes to the final when the <strong>majority</strong> say yes.</p><!--term-->",
          terms=[T["Majority"]], image=img("majority-of-three", "majority"), cheat=[{"code": "Majority", "say": "More than half. With 3 inputs, 2 or 3 of them are 1"}]),
    learn("Check every pair", "<p>How can gates count votes? They check pairs.</p><p>There are three pairs: A and B, B and C, A and C. If one pair says yes, that is two votes.</p><p>So use three AND gates. Then join them with two OR gates.</p>",
          image=img("majority-circuit", "majority-circuit"), cheat=[{"code": MAJOR, "say": "1 when two or three inputs are 1"}]),
    learn("Write it from the pairs", "<p>Write one part for each pair. Then join the parts.</p>"
          "<ol><li><strong>The pairs:</strong> (A AND B), (B AND C) and (A AND C).</li><li><strong>Join the first two with OR.</strong> An OR gate has only two inputs. So put brackets around the result:<br><code>((A AND B) OR (B AND C))</code></li>"
          "<li><strong>Join the last pair with OR:</strong><br><code>((A AND B) OR (B AND C)) OR (A AND C)</code></li></ol><p>The table uses P, Q and R for the three pairs. X is 1 when at least one of them is 1.</p>"),
    learn("Worked example: two votes", "<p><strong>Question:</strong> Judges A and C say yes. Judge B says no. Does the frog go to the final?</p>"
          "<ol><li><strong>Find P.</strong> P = A AND B. That is 1 AND 0, so P is 0.</li><li><strong>Find Q.</strong> Q = B AND C. That is 0 AND 1, so Q is 0.</li><li><strong>Find R.</strong> R = A AND C. That is 1 AND 1, so R is 1.</li>"
          "<li><strong>Find X.</strong> One of P, Q and R is 1. So X is 1.</li></ol><p><strong>Answer:</strong> Yes! The frog is in the final.</p>"),
    learn("You are the judges", "<p>Tap <strong>A</strong>, <strong>B</strong> and <strong>C</strong> to vote. Find all four ways to send the frog to the final.</p>", circuit=live(MAJOR, work=W_MAJOR, scene="show")),
    learn("Computers vote too", "<p>Some planes have three main flight computers. They do the same work and compare their answers.</p><p>If one computer is wrong, the other two still agree. So the plane can keep flying safely.</p><p>The idea is the same: two are stronger than one.</p>"),
    quiz("Three judges vote. How many of the eight rows give X = 1?", ["4", "3", "2", "7"], 3, "The rows are 011, 101, 110 and 111. Each one has two or three 1s."),
    quiz("Only judge B says yes. What is X?", ["0", "1", "2", "010"], 1, "Every AND gate needs two votes. There is only one, so P, Q and R are all 0. X is 0.", title="Predict, then switch on", circuit={**predict(MAJOR, A=0, B=1, C=0), "scene": "show"}),
    fill("Tap the words to finish each line.", ["Three [[AND]] gates check the pairs.", "Two [[OR]] gates join the results.", "X is 1 when [[two]] or three judges say yes."], ["NOT", "one"], "One yes from any pair is enough. That is why OR joins the pairs."),
    table("Fill in P, Q, R and X. The first two rows are done for you.", MAJOR, "Each AND gate is 1 when its two judges say yes. X is 1 when at least one of P, Q and R is 1.", given=2, work=W_MAJOR),
    build("Find the mistake: Glitch was here", glitch("I do not like frogs. Now all three judges must say yes!") + "<p>This circuit must do <strong>X = ((A AND B) OR (B AND C)) OR (A AND C)</strong>. One gate is wrong.</p>"
          "<ol><li>Vote yes with <strong>A</strong> and <strong>B</strong>. The frog should win.</li><li>P is 1. So look at the gates after P.</li><li>Delete the wrong gate. Add the right one.</li></ol>",
          MAJOR, "Two OR gates join the pairs. Look at the gate that joins to X.", start="((A AND B) OR (B AND C)) AND (A AND C)", most=5, scene="show",
          steps=["1. Tap the AND gate that joins to X, then tap Delete.", "2. Tap OR to add an OR gate.", "3. Join the first OR gate and the AND gate of A and C to the new OR gate.", "4. Join the new OR gate to X."]),
    build("Your turn: the voting machine", "<p>Glitch has run away with the machine. Build a new one with five gates, and send the frog to the final!</p>" + VOTE_KEY, MAJOR, "Make three AND gates first, one for each pair. Then join them with two OR gates.", most=5, scene="show"),
    build("Gate golf 3: four gates", BONUS + "<p>Can you build the same voting machine with only <strong>four</strong> gates?</p>" + VOTE_KEY, MAJOR4,
          "Judges A and B both say yes, or judge C says yes with A or B.", most=4, scene="show", optional=True),
    remember(44, "You built a machine that counts votes with only AND and OR.")]},

 {"id": "escape-room", "title": "Project: Escape Room", "summary": "Crack a code, plan and build the lock of a door, and escape from the professor's lab.", "steps": [
    learn("You are locked in!", "<p>Click! The door of the professor's lab closes behind you. A note on the wall says:</p>"
          "<p>\u201cWhen the alarm is <strong>off</strong>, pull the lever to open the door. When the alarm is <strong>on</strong>, use the code.\u201d</p><p>The lock has no circuit. You must build it. You have five jobs.</p>", image=img("escape-room-plan", "escape-plan"), cheat=[{"code": "Two ways", "say": "Write one expression for each way. Join them with OR"}]),
    quiz("A locked box is on the desk. Its gates are hidden. Tap A, B and C until it opens. Which code opens the box?", ["A = 1, B = 0, C = 1", "A = 1, B = 1, C = 0", "A = 0, B = 1, C = 1", "A = 1, B = 1, C = 1"], 1,
         "Look at the gates. A and C go into an AND gate, so both must be 1. B goes into a NOT gate, so B must be 0. The duck gives you the plan of the door.", title="Job 1 of 5: crack the box", circuit=live("(A AND C) AND (NOT B)", table=False, mystery=True, opens=True, scene="box"), project=True),
    write_expr("Read the note again. Write the expression for the door.", DOOR, "The first way is L AND (NOT A). The second way is A AND C. One way is enough, so OR joins them.", title="Job 2 of 5: write the expression", project=True,
               html="<p>When the alarm is <strong>not</strong> on, pull the lever. When the alarm is on, use the code.</p>" + DOOR_KEY + "<ol><li>Write the first way in brackets: lever down, and alarm not on.</li><li>Write the second way in brackets: alarm on, and code right.</li><li>Join the two ways.</li></ol>"),
    build("Job 3 of 5: build the lock", "<p>Now build the lock: <strong>X = (L AND (NOT A)) OR (A AND C)</strong>.</p>" + DOOR_KEY + "<p>Watch the door. It opens when your circuit is right.</p>", DOOR,
          "A goes to two gates: the NOT gate, and the AND gate with C.", most=4, order="LAC", scene="door", project=True),
    table("The professor wants proof. Fill in the truth table for your door.", DOOR, "The door opens in four rows: 001, 011, 110 and 111. When A is 0, X is the same as L. When A is 1, X is the same as C.", work=W_DOOR, title="Job 4 of 5: prove that it works", project=True,
          circuit=plain(DOOR, work=W_DOOR, order=["L", "A", "C"])),
    build("Job 5 of 5: stop Glitch", glitch("Not so fast! I swapped two wires. You stay here with me!") + BONUS + "<p>The lock must do <strong>X = (L AND (NOT A)) OR (A AND C)</strong>. The gates are right, but two wires are swapped.</p>"
          "<ol><li>Leave the alarm off. Pull the lever. The door should open.</li><li>Look at both AND gates. Which inputs go into them?</li><li>Swap the two wires, and escape!</li></ol>",
          DOOR, "The lever works when the alarm is off. So L goes with NOT A.", start="(C AND (NOT A)) OR (A AND L)", most=4, order="LAC", scene="door", project=True, optional=True,
          steps=["1. Find the AND gate that the NOT gate goes into. Join L to its top dot. The old wire goes away.", "2. Find the other AND gate. Join C to its bottom dot. The old wire goes away."]),
    remember(45, "The door is open. You escaped from the lab!")]},

 {"id": "final-quiz", "title": "Final Quiz and Certificate", "summary": "Answer 12 questions from all four sections and get your certificate.", "certificate": True,
  "certificate_text": "and built a smart room, a treasure chest lock and a rocket launch circuit, and escaped the lab.", "steps": [
    learn("One last challenge", "<p>You started with one switch and one lamp. Now you can build circuits with five gates.</p><p>There are 12 questions, from all four sections. You can try each one again until it is right.</p><p>Your certificate is waiting at the end. Good luck!</p>"),
    quiz("Which gate gives 1 when one input is 1, or both are?", ["OR", "AND", "NOT", "No gate"], 2, "OR needs only one input to be 1. It also gives 1 when both are 1.", title="Question 1 of 12"),
    quiz("Which gate is this?", ["AND", "OR", "NOT", "It is only a wire"], 0, "It has a flat back and a round front. That is the AND symbol.", title="Question 2 of 12", circuit=plain("A AND B", unnamed=True)),
    quiz("X = NOT (A AND B). Which inputs make X = 0?", ["A = 1 and B = 1", "A = 0 and B = 0", "A = 0 and B = 1", "A = 1 and B = 0"], 3, "A AND B is 1 only when both are 1. Then NOT changes it to 0.", title="Question 3 of 12"),
    quiz("How many rows does a truth table with three inputs have?", ["8", "3", "6", "4"], 1, "Each new input doubles the rows: 2, 4, 8.", title="Question 4 of 12"),
    quiz("What is the last gate in X = (NOT A) AND (B OR C)?", ["AND", "OR", "NOT", "X"], 2, "AND is outside the brackets, so it gives X.", title="Question 5 of 12"),
    quiz("Which expression matches this circuit?", [DOOR.replace("L", "B"), "(B OR (NOT A)) AND (A AND C)", "(B AND A) OR (C AND (NOT A))", "(B AND (NOT A)) AND (A OR C)"], 0,
         "B and NOT A go into one AND gate. A and C go into the other AND gate. The last gate is OR.", title="Question 6 of 12", circuit=plain(DOOR.replace("L", "B"), order=["B", "A", "C"])),
    quiz("What does a dot on the wires mean?", ["The wires are joined", "The wires only cross", "The signal is 0", "A gate is missing"], 3, "A dot is a junction. One wire splits, and the same signal goes along every branch.", title="Question 7 of 12"),
    true_false("A AND (B OR C) and (A AND B) OR (A AND C) are equivalent.", True, "They give the same output in all eight rows. The first one saves a gate.", title="Question 8 of 12"),
    quiz("Three friends vote for pizza. X = 1 when the majority say yes. Which row gives X = 1?", ["011", "100", "010", "000"], 1, "011 has two 1s. Two of three is a majority. Pizza it is!", title="Question 9 of 12"),
    quiz("A drone flies when the battery is full, but only if there is no rain. B = 1 battery full. R = 1 rain. Which expression is right?", ["B AND (NOT R)", "B OR (NOT R)", "NOT (B AND R)", "B AND R"], 2, "\u201cBut only if\u201d means AND. \u201cNo rain\u201d means NOT R.", title="Question 10 of 12"),
    {**fill("Tap the words to finish each line.", ["X = (A OR B) AND (NOT (A AND B))", "P = A [[OR]] B", "Q = A [[AND]] B", "R = [[NOT]] Q"], ["X", "B"], "Each gate in the middle gets a column. Then X = P AND R."), "title": "Question 11 of 12: fill in the blanks"},
    {**fill("Tap the words to finish each line.", ["Turn a story into an [[expression]].", "Turn the expression into a [[circuit]].", "Test every row of the [[truth table]]."], ["lamp", "switch"], "Story, expression, circuit, truth table. You can do all four!"), "title": "Question 12 of 12: fill in the blanks"},
    learn("Remember", "<p>You finished Logic Gates Basic! Tap <strong>Finish lesson</strong> to get your certificate.</p><p><strong>What next?</strong> <a href=\"../logic-course-2/index.html\">Logic Gates Advanced</a> adds three new gates: NAND, NOR and XOR.</p>"
          "<p>You can also build anything you like in the <a href=\"../tools/logic-gate-simulator.html\">Logic Gate Simulator</a>.</p>", remember=REM[46])]},
]

if __name__ == "__main__":
    save(4, LESSONS)
