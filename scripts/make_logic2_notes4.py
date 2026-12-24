"""Builds content/logic-course-2/notes-4.json (Logic Gates Advanced, Section 4 Bigger Circuits: the same theory in full, for revision and printing).
Key word cards, alt text and Remember points come from make_logic2_section4.py. Run: python3 scripts/make_logic2_notes4.py
Two outputs (the adders): expressions are a list, with outputs=CS. The solution circuits show columns P, Q and R from "work"."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_logic2_section4 as S4   # noqa: E402   (adds the cards, Remember boxes and alt text of Section 4 to the lists)
from make_logic2_notes1 import fill_in, im, live, plain, save_notes2, table_html, terms   # noqa: E402
from make_logic2_notes2 import ways   # noqa: E402
from make_logic2_notes3 import board, write_in   # noqa: E402
from make_logic2_section4 import AND_NAND, CARRY, CS, FOUR1, FOUR2, FULL, HALF, NAND_ONLY, OR_NAND, SUM, UP_TO, WORK1, WORK2, WORK4, WORK6, XOR_NAND   # noqa: E402

REM2 = S4.REM2


def four(short, n):
    """The four diagrams of a circuit: its parts, its table, to the expression, to the circuit."""
    return [im(f"bigger-parts-{short}", f"s4-parts-{n}"), im(f"bigger-table-{short}", f"s4-table-{n}"), im(f"bigger-to-expression-{short}", f"s4-expr-{n}"), im(f"bigger-to-circuit-{short}", f"s4-circuit-{n}")]


def adder(kind, n):
    return [im(f"adder-{kind}-parts", f"s4-parts-{n}"), im(f"adder-{kind}-table", f"s4-table-{n}"), im(f"adder-{kind}-to-expression", f"s4-expr-{n}"), im(f"adder-{kind}-to-circuit", f"s4-circuit-{n}")]


EXTRA = "<p><strong>This part is extra.</strong> It goes further than the Cambridge IGCSE exam (0478).</p>"

CONCEPTS = [
 {"id": "four-gates", "lesson": "four-gates", "title": "Four gates, step by step",
  "intro": "<p>A circuit with four gates needs three working columns: P, Q and R. Work in this order: first gates, middle gate, last gate.</p>"
           "<p>In X = ((A XOR B) NAND C) XOR (NOT B), the first gates are XOR and NOT. They take only letters. NAND is the <strong>middle gate</strong>. It needs P. So P is A XOR B, Q is P NAND C, R is NOT B, and X is Q XOR R.</p>"
           "<p><strong>Brackets inside brackets:</strong> start with the inside pair. If you move them, the output can change. When A, B and C are all 0, ((A XOR B) NAND C) XOR (NOT B) gives 0. But (A XOR B) NAND (C XOR (NOT B)) gives 1.</p>"
           + ways("write gate 1, and put it in brackets. Write gate 2 around it, with new brackets: ((A XOR B) NAND C). Then write (NOT B), and join the two parts.", "count the gate words. Draw XOR and NOT. Draw NAND, and join XOR and C to it. Draw the last XOR gate, and join it to X."),
  "terms": terms("Middle gate"),
  "steps": ["Write the headings: A, B, C, P, Q, R, X.", "Write the 8 rows of inputs, from 000 to 111.", "Fill in P, the gate in the inside brackets.", "Fill in Q from P and C. Then fill in R.", "Fill in X from Q and R only."],
  "images": [im("bigger-middle-gate", "s4-middle"), *four("xor-nand-xor-not", 1)],
  "example": {"title": "find X when A = 0, B = 1 and C = 1", "intro": "<p><strong>Question:</strong> X = ((A XOR B) NAND C) XOR (NOT B). A is 0, B is 1 and C is 1. What is X?</p>", "circuit": live(FOUR1, work=WORK1),
              "explain": ["Inside brackets: 0 XOR 1 is 1. So P = 1.", "Middle gate: 1 NAND 1 is 0. So Q = 0.", "NOT gate: NOT 1 is 0. So R = 0.", "Last gate: 0 XOR 0 is 0. So <strong>X = 0</strong>."]},
  "mistakes": [{"wrong": "Q = B NAND C", "why": "The brackets say that NAND takes the output of A XOR B, not B alone.", "right": "Q = P NAND C"},
               {"wrong": "Two working columns for four gates", "why": "Each gate before X needs its own column.", "right": "Use P, Q and R"}],
  "remember": REM2[41],
  "practice": [
    fill_in("Easy", "Three columns first", "Fill in P, Q, R and X for X = ((A AND B) XOR C) OR (NOT B).", "((A AND B) XOR C) OR (NOT B)", "P is 1 only in the last two rows.", "Q is 1 when P and C are different.", "X is 0 only when Q and R are both 0.", work=["A AND B", "(A AND B) XOR C", "NOT B"]),
    write_in("Medium", "Read four gates", "Write the expression for this circuit.", "((D XOR E) NOR F) OR (NOT E)", "Gate 1 is (D XOR E). NOR takes gate 1 and F.", "NOT takes E. OR is the last gate.", circuit=plain("((D XOR E) NOR F) OR (NOT E)", unnamed=True)),
    board("Challenge", "Build four gates", "Build X = ((A OR B) NAND C) XOR (NOT A), as given.", "((A OR B) NAND C) XOR (NOT A)", "OR takes A and B. NAND takes the OR gate and C.", "A goes to two gates: OR and NOT.", given=True, most=4, work=["A OR B", "(A OR B) NAND C", "NOT A"])]},
 {"id": "find-the-mistake", "lesson": "find-the-mistake", "title": "Find the mistake in a big circuit",
  "intro": "<p>Do not guess. <strong>Trace</strong> a wrong row: follow the signals from the inputs to X, one gate at a time.</p>"
           "<p>First, you need the right values. For X = ((A XOR B) OR C) NAND (NOT A), P is A XOR B, Q is P OR C, R is NOT A, and X is Q NAND R.</p>"
           "<p>Now check P, then Q, then R in the wrong row. The first wrong column shows where the mistake is. If all three are right, look at the last gate.</p>"
           + table_html(("Mistake", "What you see"), ("Wrong gate", "One gate has the wrong name"), ("Lost bracket", "The gates are joined in the wrong order"), ("Swapped wire", "One wire starts at the wrong letter"))
           + "<p><strong>A lost bracket changes the circuit.</strong> When A is 0, B is 1 and C is 0, ((A XOR B) OR C) NAND (NOT A) gives 0. But (A XOR B) OR (C NAND (NOT A)) gives 1.</p>"
           + ways("read the circuit back, gate by gate. Compare it with the right expression.", "build the right circuit in your head: XOR and NOT first, then OR, then NAND. Compare each wire."),
  "terms": terms("Trace"),
  "steps": ["Count the gates in the expression and in the circuit.", "Compare each gate and each wire.", "Test every row, and choose a row where X is wrong.", "Trace that row: check P, then Q, then R.", "Fix the first thing that is wrong. Then test every row again."],
  "images": [im("bigger-trace-a-row", "s4-trace"), *four("xor-or-nand-not", 2)],
  "example": {"title": "trace the row A = 1, B = 1 and C = 0", "intro": "<p><strong>Question:</strong> This is the right circuit for X = ((A XOR B) OR C) NAND (NOT A). What must P, Q, R and X be when A is 1, B is 1 and C is 0?</p>", "circuit": live(FOUR2, work=WORK2),
              "explain": ["1 XOR 1 is 0. So P = 0.", "0 OR 0 is 0. So Q = 0.", "NOT 1 is 0. So R = 0.", "0 NAND 0 is 1. So <strong>X = 1</strong>. If a circuit shows other values, you have found the mistake."]},
  "mistakes": [{"wrong": "Test only row 000", "why": "A wrong circuit can be right in some rows.", "right": "Test every row"},
               {"wrong": "Start at the last gate", "why": "A wrong P makes Q and X wrong too. So X does not show where the mistake began.", "right": "Start with P"}],
  "remember": REM2[42],
  "practice": [
    board("Easy", "A wrong gate", "This circuit must do X = ((A OR B) NAND C) AND (NOT B). Find the wrong gate, and fix it.", "((A OR B) NAND C) AND (NOT B)", "The first gate was AND. It must be OR.", "In row 101, P must be 1, but it was 0.", start="((A AND B) NAND C) AND (NOT B)", given=True, most=4, work=["A OR B", "(A OR B) NAND C", "NOT B"]),
    board("Medium", "A swapped wire", "This circuit must do X = ((A XOR B) NAND C) XOR (NOT B). One wire starts at the wrong letter. Fix it.", FOUR1, "The NOT gate took A. It must take B.", start="((A XOR B) NAND C) XOR (NOT A)", given=True, most=4, work=WORK1),
    board("Challenge", "A lost bracket", "This circuit must do X = ((A NOR B) OR C) AND (NOT A). The gates are right, but the order is wrong. Fix it.", "((A NOR B) OR C) AND (NOT A)", "OR must take the NOR gate and C.", "AND is the last gate.", start="(A NOR B) OR (C AND (NOT A))", given=True, most=4, work=["A NOR B", "(A NOR B) OR C", "NOT A"])]},
 {"id": "nand-makes-every-gate", "lesson": "nand-makes-every-gate", "title": "Extra: NAND makes NOT, AND and OR",
  "intro": EXTRA + "<p>NAND is a <strong>universal gate</strong>. You can make every other gate from it.</p>"
           + table_html(("Gate", "Made from NAND", "How many"), ("NOT A", "A NAND A", "1"), ("A AND B", "(A NAND B) NAND (A NAND B)", "2"), ("A OR B", "(A NAND A) NAND (B NAND B)", "3"))
           + "<p>When both inputs of a NAND gate are joined to A, they are always the same. 0 NAND 0 is 1, and 1 NAND 1 is 0. So the output is NOT A.</p>"
           "<p>For OR, P is A NAND A, Q is B NAND B, and X is P NAND Q.</p>"
           "<p><strong>Brackets matter here too.</strong> When A and B are both 0, (A NAND A) NAND (B NAND B) gives 0. But A NAND (A NAND (B NAND B)) gives 1.</p>"
           + ways("number the gates, because they all have the same name. Write (A NAND A) and (B NAND B). Then join them with NAND.", "join A to both dots of gate 1. Join B to both dots of gate 2. Join both gates to gate 3, and gate 3 to X."),
  "terms": terms("Universal gate"),
  "steps": ["Write the headings: A, B, P, Q, X.", "Fill in P, the opposite of A.", "Fill in Q, the opposite of B.", "Fill in X. Write 0 only when P and Q are both 1.", "Compare X with the OR table: 0, 1, 1, 1."],
  "images": [im("bigger-three-from-nand", "s4-three"), im("bigger-not-from-nand", "s4-not"), *four("or-from-nand", 3)],
  "example": {"title": "find X when A = 1 and B = 1", "intro": "<p><strong>Question:</strong> X = (A NAND A) NAND (B NAND B). A is 1 and B is 1. What is X?</p>", "circuit": live(OR_NAND, work=["A NAND A", "B NAND B"]),
              "explain": ["Gate 1: 1 NAND 1 is 0. So P = 0.", "Gate 2: 1 NAND 1 is 0. So Q = 0.", "Last gate: 0 NAND 0 is 1. So <strong>X = 1</strong>, the same as 1 OR 1."]},
  "mistakes": [{"wrong": "Join only one input of a NAND gate", "why": "A gate with a loose input does not work. For NOT, both inputs take the same signal.", "right": "Join both inputs to A"},
               {"wrong": "Draw A NAND B two times for AND", "why": "It is one gate. Its output goes to both inputs of the next gate.", "right": "Draw it once, and split the wire"}],
  "remember": REM2[43],
  "practice": [
    board("Easy", "NOT from NAND", "You have only NAND gates. Make X = NOT A with one gate.", "A NAND A", "Both inputs take A.", gates=NAND_ONLY, most=1, steps=["1. Tap NAND to add a NAND gate.", "2. Join A to its top dot. Then join A to its bottom dot too.", "3. Join the NAND gate to X."]),
    fill_in("Medium", "One input has no gate", "Fill in P and X for X = (A NAND A) NAND B.", "(A NAND A) NAND B", "P is the opposite of A.", "X is 0 only when A is 0 and B is 1.", work=["A NAND A"]),
    board("Challenge", "AND from NAND", "Make a circuit that works like A AND B. Use two NAND gates.", AND_NAND, "The second gate inverts the first one.", gates=NAND_ONLY, most=2, work=["A NAND B"], steps=["1. Tap NAND two times.", "2. Join A and B to NAND gate 1.", "3. Join NAND gate 1 to both dots of NAND gate 2.", "4. Join NAND gate 2 to X."])]},
 {"id": "xor-from-nand", "lesson": "xor-from-nand", "title": "Extra: XOR from four NAND gates",
  "intro": EXTRA + "<p>XOR needs four NAND gates: X = (A NAND (A NAND B)) NAND (B NAND (A NAND B)).</p>"
           "<p>A NAND B is in the expression twice, but you draw it once. It is a <strong>shared gate</strong>: its output splits at a dot and goes to two gates.</p>"
           "<p>P is A NAND B. Q is A NAND P. R is B NAND P. X is Q NAND R. Q is 0 only in row 1, 0. R is 0 only in row 0, 1. So X is 1 in these two rows.</p>"
           "<p><strong>Keep the inside brackets.</strong> When A is 1 and B is 0, (A NAND (A NAND B)) NAND (B NAND (A NAND B)) gives 1. But ((A NAND A) NAND B) NAND (B NAND (A NAND B)) gives 0.</p>"
           + ways("write the shared gate first: (A NAND B). Write it again each time a gate uses it.", "build the shared gate once. Join it to gate 2 with A, and to gate 3 with B. Join gates 2 and 3 to gate 4."),
  "terms": terms("Shared gate"),
  "steps": ["Write the headings: A, B, P, Q, R, X.", "Fill in P from A and B.", "Fill in Q from A and P.", "Fill in R from B and P.", "Fill in X from Q and R. It must be 0, 1, 1, 0."],
  "images": [im("bigger-shared-gate", "s4-shared"), *four("xor-from-nand", 4)],
  "example": {"title": "find X when A = 1 and B = 0", "intro": "<p><strong>Question:</strong> In the XOR circuit made from NAND gates, A is 1 and B is 0. What is X?</p>", "circuit": live(XOR_NAND, work=WORK4),
              "explain": ["Gate 1: 1 NAND 0 is 1. So P = 1.", "Gate 2: A NAND P is 1 NAND 1, which is 0. So Q = 0.", "Gate 3: B NAND P is 0 NAND 1, which is 1. So R = 1.", "Gate 4: 0 NAND 1 is 1. So <strong>X = 1</strong>."]},
  "mistakes": [{"wrong": "Five gates, because A NAND B is there twice", "why": "Both parts are the same gate.", "right": "Four gates, and one of them is shared"},
               {"wrong": "Q = A NAND B", "why": "That is P. Gate 2 takes A and the output of gate 1.", "right": "Q = A NAND P"}],
  "remember": REM2[44],
  "practice": [
    fill_in("Easy", "Half of it", "Fill in P and X for X = A NAND (A NAND B).", "A NAND (A NAND B)", "P is 0 only in row 1, 1.", "X is 0 only in row 1, 0.", work=["A NAND B"]),
    write_in("Medium", "A shared NOR gate", "Write the expression for this circuit. Gate 1 is shared.", "(D NOR (D NOR E)) NOR (E NOR (D NOR E))", "Gate 1 is (D NOR E). Write it two times.", "The last NOR gate joins the two parts.", circuit=plain("(D NOR (D NOR E)) NOR (E NOR (D NOR E))", unnamed=True)),
    board("Challenge", "One wire is wrong", "This circuit must work like XOR. Row 11 is wrong. Fix it.", XOR_NAND, "The gate that takes A must also take the shared gate.", gates=NAND_ONLY, most=4, start="(A NAND A) NAND (B NAND (A NAND B))", work=WORK4,
          steps=["1. Tap the dot on the right of the gate that takes A and B.", "2. Tap the bottom dot of the gate that has both inputs on A. The old wire goes away."])]},
 {"id": "half-adder", "lesson": "half-adder", "title": "Extra: the half adder",
  "intro": EXTRA + "<p>A <strong>half adder</strong> adds two bits. In binary, 1 + 1 is 10. So there are two outputs: C is the <strong>carry</strong>, and S is the <strong>sum</strong>.</p>"
           + table_html(("Add", "C", "S", "Number"), ("0 + 0", "0", "0", "0"), ("0 + 1", "0", "1", "1"), ("1 + 0", "0", "1", "1"), ("1 + 1", "1", "0", "2"))
           + "<p>Column C is AND. Column S is XOR. Two outputs need two expressions: C = A AND B, and S = A XOR B.</p>"
           "<p>We write C before S. Then each row reads like the binary answer. There are no brackets, because each expression has only one gate.</p>"
           + ways("start at lamp C and go back to its gate and its inputs. Then do the same for lamp S.", "add AND, join A and B to it, and join it to C. Add XOR, join A and B to it too, and join it to S. A and B each split at a dot."),
  "terms": terms("Sum", "Carry", "Half adder"),
  "steps": ["Write the headings: A, B, C, S.", "Write the inputs: 00, 01, 10, 11.", "Fill in C. Write 1 only when both inputs are 1.", "Fill in S. Write 1 when the inputs are different.", "Read C, then S, as a binary number. Check it: 1 + 1 must be 10."],
  "images": [im("adder-four-sums", "s4-columns"), im("adder-match-the-gates", "s4-match"), *adder("half", 5)],
  "example": {"title": "add 1 + 1", "intro": "<p><strong>Question:</strong> A half adder has A = 1 and B = 1. What are C and S?</p>", "circuit": live(HALF, outputs=CS),
              "explain": ["Carry: 1 AND 1 is 1. So <strong>C = 1</strong>.", "Sum: 1 XOR 1 is 0. So <strong>S = 0</strong>.", "Read C, then S: 10 in binary is 2."]},
  "mistakes": [{"wrong": "S = A OR B", "why": "1 OR 1 is 1. But 1 + 1 is 10, so the sum digit is 0.", "right": "S = A XOR B"},
               {"wrong": "Write one expression for both lamps", "why": "Each output has its own gate.", "right": "Write C = ... and S = ..."}],
  "remember": REM2[45],
  "practice": [
    write_in("Easy", "Which lamp?", "This half adder has inputs K and L. Write the expression for lamp S.", "K XOR L", "The gate that goes to S has an extra line. It is XOR.", output="S", circuit=plain(["K AND L", "K XOR L"], outputs=CS, unnamed=True)),
    fill_in("Medium", "Add two bits", "Fill in C and S for the half adder. Read each row as a number to check it.", HALF, "The rows read 00, 01, 01 and 10.", outputs=CS),
    board("Challenge", "The wrong sum", "This half adder says that 1 + 1 is 11. Fix it.", HALF, "The gate for S was OR. It must be XOR.", "Only row 11 was wrong.", start=["A AND B", "A OR B"], most=UP_TO, outputs=CS,
          steps=["1. Tap the OR gate, then tap Delete.", "2. Tap XOR to add an XOR gate. Join A and B to it.", "3. Join the XOR gate to S."])]},
 {"id": "adding-machine", "lesson": "adding-machine", "title": "Extra: the full adder",
  "intro": EXTRA + "<p>A <strong>full adder</strong> adds three bits: A, B and E. E is the extra 1 that comes in from the column before. Count the 1s, then write the number in binary with C and S. For example, 1 + 1 + 1 is 11.</p>"
           "<p>S = (A XOR B) XOR E. It is 1 when there is one 1, or when there are three.</p>"
           "<p>C = (A AND B) OR (E AND (A XOR B)). It is 1 when there are two 1s, or three.</p>"
           "<p>P is A XOR B, Q is A AND B, and R is E AND P. Then C is Q OR R, and S is P XOR E. P is a shared gate, so draw it once.</p>"
           "<p><strong>Brackets change the carry.</strong> When A is 1, B is 1 and E is 0, (A AND B) OR (E AND (A XOR B)) gives 1. But ((A AND B) OR E) AND (A XOR B) gives 0.</p>"
           + ways("write the gates that take only letters: (A XOR B) and (A AND B). Then write (E AND (A XOR B)). Join the parts for C. Then write S.", "build the shared gate, A XOR B. Finish S, and test it. Then add two AND gates and an OR gate for C.")
           + "<p><strong>Bigger numbers:</strong> use one full adder for each column. The carry C of one column goes into E of the next column on the left.</p>",
  "terms": terms("Full adder"),
  "steps": ["Write the headings: A, B, E, P, Q, R, C, S.", "Write the 8 rows of inputs, from 000 to 111.", "Fill in P from A and B. Then fill in Q from A and B.", "Fill in R from E and P.", "Fill in C from Q and R. Fill in S from P and E.", "Check each row: count the 1s, and compare the number with C and S."],
  "images": [im("adder-three-bits", "s4-three-bits"), *adder("full", 6), im("adder-row-of-adders", "s4-ripple")],
  "example": {"title": "add 1 + 0 + 1", "intro": "<p><strong>Question:</strong> A full adder has A = 1, B = 0 and E = 1. What are C and S?</p>", "circuit": live(FULL, outputs=CS, work=WORK6),
              "explain": ["Gate 1: 1 XOR 0 is 1. So P = 1.", "Gate 2: 1 AND 0 is 0. So Q = 0.", "Gate 3: E AND P is 1 AND 1, which is 1. So R = 1.", "Carry: 0 OR 1 is 1. So <strong>C = 1</strong>.", "Sum: P XOR E is 1 XOR 1, which is 0. So <strong>S = 0</strong>. The number 10 is 2."]},
  "mistakes": [{"wrong": "C = (A AND B) OR (E AND A)", "why": "In row 011, B and E are both 1, so C must be 1. But this gives 0.", "right": "C = (A AND B) OR (E AND (A XOR B))"},
               {"wrong": "1 + 1 + 1 = 111", "why": "Three 1s make the number 3. In binary, 3 is 11.", "right": "1 + 1 + 1 = 11"}],
  "remember": REM2[46],
  "practice": [
    fill_in("Easy", "Only the sum", "Fill in P and S for S = (A XOR B) XOR E.", SUM, "P is A XOR B.", "S is 1 when P and E are different.", work=["A XOR B"], outputs=["S"]),
    board("Medium", "Add the carry", "The sum works already. Add three gates for C = (A AND B) OR (E AND (A XOR B)).", FULL, "Use the first XOR gate again. Its output goes to an AND gate with E.", "Join both AND gates to OR, and OR to C.", start=["", SUM], most=UP_TO, outputs=CS, work=WORK6,
          steps=["1. Tap AND to add AND gate 1. Join A and B to it.", "2. Tap AND to add AND gate 2. Join E and the first XOR gate to it.", "3. Tap OR to add an OR gate. Join both AND gates to it.", "4. Join the OR gate to C."]),
    board("Challenge", "The whole machine", "Build a full adder on an empty board. Start with the shared gate, A XOR B.", FULL, "Five gates are enough: two XOR, two AND and one OR.", "Test S first. Then build C.", most=UP_TO, outputs=CS, work=WORK6,
          steps=["1. Tap XOR to add XOR gate 1. Join A and B to it.", "2. Tap XOR to add XOR gate 2. Join XOR gate 1 and E to it. Join it to S.", "3. Tap AND to add AND gate 1. Join A and B to it.", "4. Tap AND to add AND gate 2. Join E and XOR gate 1 to it.", "5. Tap OR to add an OR gate. Join both AND gates to it. Join it to C."])]},
]

if __name__ == "__main__":
    save_notes2(4, "Bigger Circuits: Notes", "Detailed notes on circuits with four gates and more: find mistakes, make gates from NAND, and add in binary with a half adder and a full adder, with worked examples and practice tasks.", CONCEPTS)
