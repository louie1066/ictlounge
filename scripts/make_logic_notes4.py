"""Builds content/logic-course/notes-4.json (Logic Gates Basic, Section 4 Bigger Circuits: the same theory in full, for revision and printing).
Key word cards, alt text and Remember points come from make_logic_section4.py. Run: python3 scripts/make_logic_notes4.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_logic_section4 import XOR, BIG, THREE, TWO, MAJOR, DOOR, W_XOR, W_BIG, W_MAJOR, W_DOOR   # noqa: E402  (first: it adds the key words of Section 4)
from make_logic_section1 import REM, live, plain   # noqa: E402
from make_logic_notes1 import terms, im, board, fill_in, write_in, save_notes   # noqa: E402

PETS, ROBOT = "(C OR D) AND (NOT (C AND D))", "(NOT S) AND (B OR (NOT H))"
CONCEPTS = [
 {"id": "one-input-many-gates-notes", "lesson": "one-input-many-gates", "title": "One input, many gates",
  "intro": "<p>One input can go to more than one gate. Its wire splits at a <strong>junction</strong>, which we draw as a dot. Every branch carries the same signal.</p>"
           "<p>When two wires cross with no dot, they are not joined. A circuit with four gates needs three working columns: P, Q and <strong>R</strong>.</p>",
  "terms": terms("Junction", "Column R"),
  "circuit": plain(XOR, table=True, work=W_XOR),
  "steps": ["Count how many times each letter is in the expression.", "A letter that is there two times goes to two gates. Split its wire.", "Give P, Q and R to the gates in the middle.", "Fill in P, Q and R. Then find X."],
  "images": [im("junction-one-wire-splits", "junction"), im("joined-or-crossing", "joined"), im("column-r", "column-r"), im("write-a-table-p-q-r", "write-pqr")],
  "example": {"title": "find X when A = 1 and B = 1", "intro": "<p><strong>Question:</strong> X = (A OR B) AND (NOT (A AND B)). A is 1 and B is 1. What is X?</p>", "circuit": live(XOR, work=W_XOR, scene="game"),
              "explain": ["P = 1 OR 1, so P is 1.", "Q = 1 AND 1, so Q is 1.", "R = NOT Q. That is NOT 1, so R is 0.", "X = P AND R. That is 1 AND 0. So <strong>X = 0</strong>."]},
  "mistakes": [{"wrong": "Two switches with the name A", "why": "A is one input. It has one switch and one value.", "right": "One switch, and a wire that splits"},
               {"wrong": "Wires that cross are joined", "why": "Only a dot joins wires.", "right": "No dot = not joined"}],
  "remember": REM[41],
  "practice": [
    fill_in("Easy", "Fill in P, Q, R and X", "Fill in all the columns for X = (A OR B) AND (NOT (A AND B)).", XOR, "P is 0 only in the first row. Q is 1 only in the last row.", "R is the opposite of Q.", "X is 1 when P and R are both 1.", work=W_XOR),
    write_in("Medium", "Read the junctions", "Write the expression for this circuit. Follow the wires from each dot.", "(A AND B) OR (NOT (A OR B))", "A and B go to an AND gate and to an OR gate.", "The NOT gate comes after the OR gate.", circuit=plain("(A AND B) OR (NOT (A OR B))"), work=["A AND B", "A OR B", "NOT (A OR B)"]),
    board("Challenge", "The pet door", "A pet door opens when a cat or a dog is near, <strong>but not both</strong>. They always fight! C = 1 when the cat is near. D = 1 when the dog is near. Build the circuit.", PETS,
          "\u201cCat or dog\u201d is C OR D. \u201cNot both\u201d is NOT (C AND D).", "AND joins the two parts.", most=4, work=["C OR D", "C AND D", "NOT (C AND D)"])]},
 {"id": "sub-circuits", "lesson": "split-a-big-circuit", "title": "Sub-circuits: split a big circuit into parts",
  "intro": "<p>A big circuit is made of small circuits. Each small part is a <strong>sub-circuit</strong>. Work out one part at a time.</p>"
           "<p>Start with the brackets inside the other brackets. Then a later column can use an earlier one, such as Q = P AND C.</p>",
  "terms": terms("Sub-circuit"),
  "circuit": plain(BIG, table=True, work=W_BIG, order=["C", "B", "A"]),
  "steps": ["Find the inside brackets. Call this part P.", "Find the next part. It may use P. Call it Q.", "Find the last part before the last gate. Call it R.", "Use the last gate to find X."],
  "images": [im("sub-circuit-in-a-box", "sub-circuit"), im("big-circuit-table", "big-table")],
  "example": {"title": "find X when A = 1, B = 0 and C = 0", "intro": "<p><strong>Question:</strong> X = ((A OR B) AND C) OR (NOT A). A is 1, B is 0 and C is 0. What is X?</p>", "circuit": live(BIG, work=W_BIG),
              "explain": ["P = 1 OR 0, so P is 1.", "Q = P AND C. That is 1 AND 0, so Q is 0.", "R = NOT 1, so R is 0.", "X = Q OR R. That is 0 OR 0. So <strong>X = 0</strong>."]},
  "mistakes": [{"wrong": "Q = B AND C", "why": "The AND gate does not use B. It uses the output of the first gate.", "right": "Q = P AND C"},
               {"wrong": "Start with the last gate to find X", "why": "The last gate needs Q and R. You do not know them yet.", "right": "Find P, Q and R first"}],
  "remember": REM[42],
  "practice": [
    fill_in("Easy", "Four columns to fill in", "Fill in P, Q, R and X for X = ((A OR B) AND C) OR (NOT A).", BIG, "R is 1 when A is 0, so X is 1 in the first four rows.", "Q is 1 in the rows 011, 101 and 111.", work=W_BIG),
    write_in("Medium", "Read a bigger circuit", "Write the expression for this circuit. Start with the gate next to A and B.", "((A AND B) OR C) AND (NOT A)", "The first part is A AND B.", "The next part is (A AND B) OR C.", "The last gate is AND. It joins this part and NOT A.",
             circuit=plain("((A AND B) OR C) AND (NOT A)", order=["C", "B", "A"]), work=["A AND B", "(A AND B) OR C", "NOT A"]),
    board("Challenge", "The sleepy robot", "A robot wakes up when it is <strong>not</strong> in sleep mode, <strong>and</strong> someone presses its button <strong>or</strong> the house is <strong>not</strong> quiet. B = 1 when the button is pressed. H = 1 when the house is quiet. S = 1 when sleep mode is on. Build the circuit.", ROBOT,
          "The small part is B OR (NOT H).", "Join it to NOT S with AND.", most=4, order="SBH", work=["NOT S", "NOT H", "B OR (NOT H)"])]},
 {"id": "equivalent-circuits-notes", "lesson": "same-table-different-circuit", "title": "Equivalent circuits",
  "intro": "<p><strong>Equivalent circuits</strong> have different gates but give the same output in every row. To check, make both truth tables and compare every row.</p>"
           "<p>A circuit with fewer gates uses less space and less power. If a letter is in both brackets, you can often write it once.</p>",
  "terms": terms("Equivalent circuits"),
  "circuit": plain(TWO, table=True, work=["B OR C"]),
  "steps": ["Make the truth table of each circuit.", "Compare the two X columns, row by row.", "Every row is the same: they are equivalent.", "Use the circuit with fewer gates."],
  "images": [im("equivalent-circuits", "equivalent"), im("write-the-letter-once", "take-out")],
  "example": {"title": "save a gate", "intro": "<p><strong>Question:</strong> Which smaller circuit is equivalent to (A AND B) OR (A AND C)?</p>", "circuit": live(THREE, work=["A AND B", "A AND C"]),
              "explain": ["A is in both brackets. Write it once: A AND ( ).", "B OR C is left. Put it in the brackets.", "So the smaller circuit is <strong>A AND (B OR C)</strong>.", "Both give 0, 0, 0, 0, 0, 1, 1, 1."]},
  "mistakes": [{"wrong": "Compare only the first row", "why": "Two circuits can match in one row and be different in the next.", "right": "Compare every row"},
               {"wrong": "(A AND B) OR (A AND C) = A OR (B AND C)", "why": "In row 100, the first gives 0 and the second gives 1.", "right": "(A AND B) OR (A AND C) = A AND (B OR C)"}],
  "remember": REM[43],
  "practice": [
    fill_in("Easy", "Check with a table", "Fill in P, Q and X for X = (A AND B) OR (A AND C). Then compare X with the table at the top of this part.", THREE, "X is 1 in the rows 101, 110 and 111.", "It is the same as A AND (B OR C), so the circuits are equivalent.", work=["A AND B", "A AND C"]),
    board("Medium", "Gate golf: two gates", "This circuit does (NOT A) AND (NOT B). It has three gates. Build an equivalent circuit with only <strong>two</strong> gates.", "NOT (A OR B)",
          "Both are 1 only when A and B are both 0.", "One OR gate and one NOT gate can do the job.", start="(NOT A) AND (NOT B)", most=2, work=["A OR B"]),
    board("Challenge", "Gate golf: the ice cream shop", "You get an ice cream when you have money <strong>and</strong> it is hot, <strong>or</strong> when you have money <strong>and</strong> it is your birthday. B = 1 when it is your birthday. H = 1 when it is hot. M = 1 when you have money. Use only <strong>two</strong> gates.", "M AND (H OR B)",
          "M is in both parts, so use it once.", "What is left is H OR B.", most=2, order="MHB", work=["H OR B"])]},
 {"id": "majority-notes", "lesson": "majority-vote", "title": "The majority vote",
  "intro": "<p>A <strong>majority</strong> is more than half. With three inputs, X is 1 when two or three of them are 1.</p>"
           "<p>Three AND gates check the pairs: A and B, B and C, A and C. Two OR gates join the results. This makes five gates.</p>",
  "terms": terms("Majority"),
  "circuit": plain(MAJOR, table=True, work=W_MAJOR),
  "steps": ["List the pairs: A and B, B and C, A and C.", "Use one AND gate for each pair. These are P, Q and R.", "Join P and Q with an OR gate.", "Join the result and R with another OR gate."],
  "images": [im("majority-of-three", "majority"), im("majority-circuit", "majority-circuit")],
  "example": {"title": "the singing frog", "intro": "<p><strong>Question:</strong> Judges A and C say yes. Judge B says no. Does the frog go to the final?</p>", "circuit": live(MAJOR, work=W_MAJOR, scene="show"),
              "explain": ["P = 1 AND 0, so P is 0.", "Q = 0 AND 1, so Q is 0.", "R = 1 AND 1, so R is 1.", "One of them is 1, so <strong>X = 1</strong>. The frog is in the final."]},
  "mistakes": [{"wrong": "(A AND B) AND C", "why": "This needs all three votes. A majority needs only two.", "right": "Check each pair"},
               {"wrong": "(A OR B) OR C", "why": "This gives 1 when only one judge says yes.", "right": "Use AND for the pairs, then OR"}],
  "remember": REM[44],
  "practice": [
    fill_in("Easy", "Count the votes", "Fill in P, Q, R and X for the majority circuit.", MAJOR, "P, Q and R are each 1 in two rows.", "X is 1 in the rows 011, 101, 110 and 111.", work=W_MAJOR),
    write_in("Medium", "At least one pair", "A game show door opens when players A and B both press, <strong>or</strong> when players B and C both press. Write the expression.", "(A AND B) OR (B AND C)", "There are only two pairs here, so there are only two AND gates.", work=["A AND B", "B AND C"]),
    board("Challenge", "Four gates", "Build the majority vote with only <strong>four</strong> gates.", "(A AND B) OR (C AND (A OR B))", "A and B both say yes. Or C says yes with A or B.", "This is equivalent to the circuit with five gates.", most=4, work=["A AND B", "A OR B", "C AND (A OR B)"])]},
 {"id": "from-story-to-big-circuit", "lesson": "escape-room", "title": "From a longer story to a big circuit",
  "intro": "<p>A longer story often has two ways to get X = 1. Write one expression for each way. Put each one in brackets. Then join them with OR.</p>"
           "<p>Two words can hide the same input. \u201cAlarm on\u201d is A, and \u201calarm off\u201d is NOT A. So A goes to two gates.</p>",
  "circuit": plain(DOOR, table=True, work=W_DOOR, order=["L", "A", "C"]),
  "steps": ["Give each input one letter. Write what 1 means.", "Write one expression for each way.", "Join the ways with OR.", "Build the circuit and test every row."],
  "images": [im("escape-room-plan", "escape-plan")],
  "example": {"title": "the door of the lab", "intro": "<p><strong>Story:</strong> When the alarm is off, pull the lever. When the alarm is on, use the code.</p><p>A = 1 the alarm is on. C = 1 the code is right. L = 1 the lever is down.</p>", "circuit": live(DOOR, work=W_DOOR, order=["L", "A", "C"], scene="door"),
              "explain": ["Way 1: the lever is down and the alarm is not on. Write (L AND (NOT A)).", "Way 2: the alarm is on and the code is right. Write (A AND C).", "One way is enough, so join them with OR.", "So <strong>X = (L AND (NOT A)) OR (A AND C)</strong>."]},
  "mistakes": [{"wrong": "A = alarm on, B = alarm off", "why": "This is one input, not two. Off is the opposite of on.", "right": "A and NOT A"},
               {"wrong": "(L AND (NOT A)) AND (A AND C)", "why": "The alarm cannot be on and off at the same time. X is always 0.", "right": "Join two ways with OR"}],
  "remember": REM[45] + REM[46],
  "practice": [
    write_in("Easy", "The two torches", "At night, a camper uses a torch. In the day, the camper uses the sun. The camper can see when it is night <strong>and</strong> the torch is on, <strong>or</strong> when it is <strong>not</strong> night <strong>and</strong> the sun shines. N = 1 when it is night. S = 1 when the sun shines. T = 1 when the torch is on. Write the expression.",
             "(N AND T) OR ((NOT N) AND S)", "Way 1 is N AND T.", "Way 2 is (NOT N) AND S.", work=["N AND T", "NOT N", "(NOT N) AND S"]),
    fill_in("Medium", "Prove that the door works", "Fill in P, Q, R and X for X = (L AND (NOT A)) OR (A AND C).", DOOR, "When A is 0, X is the same as L.", "When A is 1, X is the same as C.", work=W_DOOR),
    board("Challenge", "The dragon's cave", "A dragon guards a cave. When the dragon is asleep, you can walk in quietly. When the dragon is <strong>not</strong> asleep, you must give it a pizza. A = 1 when the dragon is asleep. G = 1 when you give it a pizza. W = 1 when you walk quietly. Build the circuit that says when you can go in.", "(A AND W) OR (G AND (NOT A))",
          "Way 1 is A AND W. Way 2 is G AND (NOT A).", "A goes to two gates.", most=4, order="WAG", work=["A AND W", "NOT A", "G AND (NOT A)"])]},
]

if __name__ == "__main__":
    save_notes(4, "Bigger Circuits: Notes", "Detailed notes on circuits with four and five logic gates: junctions, column R, sub-circuits, equivalent circuits and the majority vote, with practice tasks.", CONCEPTS)
