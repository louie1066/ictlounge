"""Builds content/logic-course-2/notes-2.json (Logic Gates Advanced, Section 2 Pairs: the same theory in full, for revision and printing).
Key word cards, alt text and Remember points come from make_logic2_section2.py. Run: python3 scripts/make_logic2_notes2.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_logic2_section2 as S2   # noqa: E402   (adds the cards, Remember boxes and alt text of Section 2 to the lists)
from make_logic2_notes1 import board, fill_in, im, live, plain, save_notes2, table_html, terms, write_in   # noqa: E402

REM2 = S2.REM2
TWO = S2.TWO


def ways(to_expr, to_circuit):
    """Every topic shows both ways: circuit to expression, and expression to circuit."""
    return f"<p><strong>From circuit to expression:</strong> {to_expr}</p><p><strong>From expression to circuit:</strong> {to_circuit}</p>"


CONCEPTS = [
 {"id": "not-after", "lesson": "not-after-a-gate", "title": "NOT after a gate",
  "intro": "<p>Join a NOT gate to the output of another gate, and you invert the output. In X = NOT (A NAND B), NAND works first and gives P. Then NOT inverts P.</p>"
           "<p>NAND inverts AND. NOT inverts it again. So you are back at the start:</p>"
           + table_html(("Circuit", "Column X", "Same output as"), ("NOT (A NAND B)", "0, 0, 0, 1", "AND"), ("NOT (A NOR B)", "0, 1, 1, 1", "OR"))
           + ways("start at the inputs. Write A NAND B, and put it in brackets. NOT has one input, so it goes in front: X = NOT (A NAND B).", "build the gate in the brackets first. Join it to the NOT gate. Join the NOT gate to X. In an exam, draw the circuit as it is written, with both gates."),
  "terms": terms("Working column"),
  "steps": ["Write the headings: A, B, P, X.", "Write the inputs in order: 00, 01, 10, 11.", "Fill in P. Look at A and B, and do the gate in the brackets.", "Fill in X. Look at P only, and write its opposite.", "Read a row to check it: when A is 1 and B is 1, P is 0 and X is 1."],
  "images": [im("not-after-nand-sign", "full-sign"), im("pairs-parts-not-nand", "s2-parts-1"), im("pairs-table-not-nand", "s2-table-1"), im("pairs-to-expression-not-nand", "s2-expr-1"), im("pairs-to-circuit-not-nor", "s2-circuit-1")],
  "example": {"title": "find X when A = 0 and B = 1", "intro": "<p><strong>Question:</strong> X = NOT (A NOR B). A is 0 and B is 1. What is X?</p>", "circuit": live("NOT (A NOR B)", work=["A NOR B"]),
              "explain": ["Brackets first: 0 NOR 1 is 0. So P = 0.", "Last gate: NOT 0 is 1. So <strong>X = 1</strong>.", "Tap B to check it."]},
  "mistakes": [{"wrong": "NOT (1 NAND 1) = 0", "why": "1 NAND 1 is 0. Then NOT inverts it.", "right": "NOT (1 NAND 1) = 1"},
               {"wrong": "Draw one AND gate for NOT (A NAND B)", "why": "The output is the same, but the exam asks for the circuit as it is written.", "right": "Draw NAND, then NOT"}],
  "remember": REM2[21],
  "practice": [
    fill_in("Easy", "NOT after NAND", "Fill in P and X for X = NOT (A NAND B).", "NOT (A NAND B)", "P is A NAND B: 1, 1, 1, 0.", "X is the opposite of P: 0, 0, 0, 1.", work=["A NAND B"]),
    write_in("Medium", "Read the circuit", "Write the expression for this circuit.", "NOT (E NOR F)", "Gate 1 is NOR, so (E NOR F) goes in brackets. NOT goes in front.", circuit=plain("NOT (E NOR F)", unnamed=True)),
    board("Challenge", "Build both gates", "Build the circuit for X = NOT (A NAND B). Use a NAND gate and a NOT gate.", "NOT (A NAND B)", "Join A and B to the NAND gate.", "Join the NAND gate to the NOT gate, and the NOT gate to X.", gates=TWO, most=2, work=["A NAND B"])]},
 {"id": "not-before", "lesson": "not-before-a-gate", "title": "NOT before a gate",
  "intro": "<p>NOT can also sit on one input. In X = (NOT A) NAND B, only A goes through the NOT gate. Its output is P. Then P and B go into the NAND gate.</p>"
           "<p><strong>Brackets change the order.</strong> Look at A = 0 and B = 0:</p>"
           + table_html(("Expression", "Working", "X"), ("(NOT A) NAND B", "NOT 0 is 1. Then 1 NAND 0 is 1.", "1"), ("NOT (A NAND B)", "0 NAND 0 is 1. Then NOT 1 is 0.", "0"))
           + ways("find the input that goes through NOT. Write (NOT A) in brackets. Then write the last gate between the brackets and B.", "build NOT A first. Join it to the last gate. Join B straight to the last gate."),
  "terms": terms("Brackets"),
  "steps": ["Write the headings: A, B, P, X.", "Write the inputs in order: 00, 01, 10, 11.", "Fill in P. It is NOT A, so look at column A only.", "Fill in X. Use columns P and B, not A and B."],
  "images": [im("not-before-or-after", "not-places"), im("pairs-parts-not-a-nand", "s2-parts-2"), im("pairs-table-not-a-nand", "s2-table-2"), im("pairs-to-expression-not-a-nand", "s2-expr-2"), im("pairs-to-circuit-not-a-nor", "s2-circuit-2")],
  "example": {"title": "find X when A = 0 and B = 1", "intro": "<p><strong>Question:</strong> X = (NOT A) NAND B. A is 0 and B is 1. What is X?</p>", "circuit": live("(NOT A) NAND B", work=["NOT A"]),
              "explain": ["Brackets first: NOT 0 is 1. So P = 1.", "Last gate: 1 NAND 1 is 0. So <strong>X = 0</strong>.", "Tap B to check it."]},
  "mistakes": [{"wrong": "(NOT A) NAND B is the same as NOT (A NAND B)", "why": "In the first, NOT changes one input. In the second, it changes the output.", "right": "Read the brackets first"},
               {"wrong": "Fill in X from A and B", "why": "A goes through NOT first. The last gate uses P.", "right": "Fill in X from P and B"}],
  "remember": REM2[22],
  "practice": [
    fill_in("Easy", "NOT on B", "Fill in P and X for X = A NOR (NOT B).", "A NOR (NOT B)", "P is the opposite of B: 1, 0, 1, 0.", "X is 1 only when A and P are both 0. That is row 01.", work=["NOT B"]),
    write_in("Medium", "The oven", "An oven is safe unless the door is not closed and the heat is on. D = 1 when the door is closed. H = 1 when the heat is on. X = 1 when it is safe. Write the expression.", "(NOT D) NAND H", "\u201cNot closed\u201d is NOT D. \u201cUnless both\u201d is NAND."),
    board("Challenge", "Move the NOT gate", "This circuit must do X = A NAND (NOT B). NOT is on the wrong input. Fix it.", "A NAND (NOT B)", "The brackets hold NOT B.", "A goes straight to the NAND gate.", gates=TWO, start="(NOT A) NAND B", most=2, work=["NOT B"])]},
 {"id": "three-inputs", "lesson": "three-inputs-eight-rows", "title": "Three inputs: NAND with XOR",
  "intro": "<p>Three inputs make <strong>8 rows</strong>, from 000 to 111. Fill in column A first: four 0s, then four 1s. Column B: two 0s, two 1s, and again. Column C: 0, 1, 0, 1, to the end.</p>"
           "<p>Each gate has two inputs, so three inputs need two gates. In X = (A NAND B) XOR C, NAND works first and gives P. Then XOR compares P with C.</p>"
           "<p><strong>Brackets change the order.</strong> When A is 0, B is 0 and C is 1, (A NAND B) XOR C gives 0. But A NAND (B XOR C) gives 1.</p>"
           + ways("find the gate that has two letters joined to it. That is gate 1. Put it in brackets. Then write gate 2 and the last letter.", "build the brackets first. Join gate 1 and C to the last gate. Join the last gate to X."),
  "terms": terms("Three inputs"),
  "steps": ["Write the headings: A, B, C, P, X.", "Write the 8 rows of inputs, one column at a time.", "Fill in P from columns A and B.", "Fill in X from columns P and C.", "Check that the first row is 000 and the last row is 111."],
  "images": [{"src": "logic-course/write-eight-rows.svg", "alt": S2.ALT2["eight"]}, im("pairs-parts-nand-xor", "s2-parts-3"), im("pairs-table-nand-xor", "s2-table-3"), im("pairs-to-expression-nand-xor", "s2-expr-3"), im("pairs-to-circuit-xor-nand", "s2-circuit-3")],
  "example": {"title": "find X when A = 1, B = 0 and C = 1", "intro": "<p><strong>Question:</strong> X = (A XOR B) NAND C. A is 1, B is 0 and C is 1. What is X?</p>", "circuit": live("(A XOR B) NAND C", work=["A XOR B"]),
              "explain": ["Brackets first: 1 XOR 0 is 1. So P = 1.", "Last gate: 1 NAND 1 is 0. So <strong>X = 0</strong>.", "Tap A and C to check it."]},
  "mistakes": [{"wrong": "Three inputs make 6 rows", "why": "Each new input doubles the rows: 2, 4, 8.", "right": "Three inputs make 8 rows"},
               {"wrong": "Fill in X from B and C", "why": "The last gate joins P and C.", "right": "Fill in X from P and C"}],
  "remember": REM2[23],
  "practice": [
    fill_in("Easy", "Eight rows", "Fill in P and X for X = (A NAND B) XOR C.", "(A NAND B) XOR C", "P is 0 only in the last two rows.", "X is 1 when P and C are different.", work=["A NAND B"]),
    write_in("Medium", "Read the circuit", "Write the expression for this circuit.", "(F NAND G) XOR H", "F and G go into gate 1, so (F NAND G) goes in brackets.", circuit=plain("(F NAND G) XOR H", unnamed=True)),
    board("Challenge", "XOR, then NAND", "Build the circuit for X = (A XOR B) NAND C.", "(A XOR B) NAND C", "Join A and B to the XOR gate.", "Join the XOR gate and C to the NAND gate.", most=2, work=["A XOR B"])]},
 {"id": "flip-switch", "lesson": "xor-flip-switch", "title": "NOR with XOR: the flip switch",
  "intro": "<p>One input of an XOR gate can be a switch for the other input. We call it a <strong>flip switch</strong>. This is our own name, not an exam word.</p>"
           + table_html(("Switch", "Rule", "Example"), ("0", "Keeps the signal", "1 XOR 0 is 1"), ("1", "Inverts the signal", "1 XOR 1 is 0"))
           + "<p>In X = (A NOR B) XOR C, NOR works first and gives P. C is the switch. When C is 0, the circuit does NOR. When C is 1, it does the opposite, which is OR.</p>"
           "<p><strong>Brackets change the order.</strong> When A is 1, B is 0 and C is 1, (A NOR B) XOR C gives 1. But A NOR (B XOR C) gives 0.</p>"
           + ways("A and B go into NOR, so write (A NOR B). Then write XOR C after it.", "build NOR first. Join the NOR gate and C to an XOR gate. Join the XOR gate to X."),
  "terms": terms("Flip switch"),
  "steps": ["Write the headings and the 8 rows of inputs.", "Fill in P. It is 1 only when A and B are both 0.", "In each row with C = 0, copy P into X.", "In each row with C = 1, write the opposite of P in X."],
  "images": [im("xor-flip-switch", "flip"), im("pairs-parts-nor-xor", "s2-parts-4"), im("pairs-table-nor-xor", "s2-table-4"), im("pairs-to-expression-nor-xor", "s2-expr-4"), im("pairs-to-circuit-xor-nor", "s2-circuit-4")],
  "example": {"title": "find X when A = 0, B = 0 and C = 1", "intro": "<p><strong>Question:</strong> X = (A NOR B) XOR C. A is 0, B is 0 and C is 1. What is X?</p>", "circuit": live("(A NOR B) XOR C", work=["A NOR B"]),
              "explain": ["Brackets first: 0 NOR 0 is 1. So P = 1.", "Last gate: 1 XOR 1 is 0. So <strong>X = 0</strong>.", "Tap C to check it."]},
  "mistakes": [{"wrong": "P XOR 1 = P", "why": "XOR with 1 inverts the signal. XOR with 0 keeps it.", "right": "P XOR 1 = NOT P"},
               {"wrong": "Use OR for the flip switch", "why": "An OR gate with a 1 always gives 1. It cannot invert a signal.", "right": "Use XOR"}],
  "remember": REM2[24],
  "practice": [
    fill_in("Easy", "NOR and a switch", "Fill in P and X for X = (A NOR B) XOR C.", "(A NOR B) XOR C", "P is 1 only in the first two rows.", "Where C is 1, X is the opposite of P.", work=["A NOR B"]),
    write_in("Medium", "Brackets on the right", "Write the expression for this circuit. Take care with gate 1.", "K XOR (M NOR N)", "M and N go into gate 1, so (M NOR N) goes in brackets.", circuit=plain("K XOR (M NOR N)", unnamed=True)),
    board("Challenge", "Glitch was here", "This circuit must do X = (A NOR B) XOR C. Only one row is wrong. Find it and fix the circuit.", "(A NOR B) XOR C", "Row 001 was wrong.", "OR gives 1 there, but XOR gives 0.", start="(A NOR B) OR C", most=2, work=["A NOR B"])]},
 {"id": "last-gate", "lesson": "find-the-last-gate", "title": "Find the last gate",
  "intro": "<p>The <strong>last gate</strong> gives X. In an expression, it is outside the brackets. In X = (A OR B) NAND C, OR works first and NAND is the last gate.</p>"
           "<p>In a story, small words tell you the last gate:</p>"
           + table_html(("Words in the story", "Last gate"), ("only when both", "AND"), ("unless both", "NAND"), ("one or the other, or both", "OR"), ("only when neither of them", "NOR"))
           + "<p><strong>Brackets change the last gate.</strong> When A is 1, B is 0 and C is 1, (A OR B) NAND C gives 0. But A OR (B NAND C) gives 1.</p>"
           + ways("name gate 1 from its symbol, and put it in brackets. Then name the last gate, and write it outside the brackets.", "build the brackets first. Join gate 1 and C to the last gate. Join the last gate to X."),
  "terms": terms("Last gate"),
  "steps": ["Write the headings and the 8 rows of inputs.", "Fill in P from the gate in the brackets.", "Find the last gate, outside the brackets.", "Fill in X from P and C."],
  "images": [im("ninja-biscuits", "ninja"), im("pairs-parts-or-nand", "s2-parts-5"), im("pairs-table-or-nand", "s2-table-5"), im("pairs-to-expression-or-nand", "s2-expr-5"), im("pairs-to-circuit-and-nor", "s2-circuit-5")],
  "example": {"title": "find X when A = 1, B = 1 and C = 0", "intro": "<p><strong>Question:</strong> X = (A AND B) NOR C. A is 1, B is 1 and C is 0. What is X?</p>", "circuit": live("(A AND B) NOR C", work=["A AND B"]),
              "explain": ["Brackets first: 1 AND 1 is 1. So P = 1.", "Last gate: 1 NOR 0 is 0. So <strong>X = 0</strong>.", "Tap A and B to check it."]},
  "mistakes": [{"wrong": "The last gate is the last word in the expression", "why": "In A NOR (B AND C), the last gate is NOR. It is outside the brackets.", "right": "The last gate is outside the brackets"},
               {"wrong": "\u201cNeither\u201d means NAND", "why": "NAND also gives 1 when only one of them is 1.", "right": "\u201cNeither\u201d means NOR"}],
  "remember": REM2[25],
  "practice": [
    fill_in("Easy", "OR, then NAND", "Fill in P and X for X = (A OR B) NAND C.", "(A OR B) NAND C", "P is 0 only in the first two rows.", "X is 0 only when P and C are both 1.", work=["A OR B"]),
    write_in("Medium", "The quiet zone", "A green light is on only when neither of these is true: the TV and the radio are both on, or someone shouts. R = 1 when the radio is on. S = 1 when someone shouts. T = 1 when the TV is on. Write the expression.", "(R AND T) NOR S", "\u201cBoth on\u201d is R AND T. \u201cNeither\u201d is NOR."),
    board("Challenge", "AND, then NOR", "Build the circuit for X = (A AND B) NOR C.", "(A AND B) NOR C", "Join A and B to the AND gate.", "Join the AND gate and C to the NOR gate.", most=2, work=["A AND B"])]},
 {"id": "brackets-matter", "lesson": "same-gate-twice", "title": "Same gate twice: do brackets matter?",
  "intro": "<p>Two circuits are <strong>equivalent</strong> when they give the same output in every row.</p>"
           "<p>With only AND gates, you can move the brackets. (A AND B) AND C and A AND (B AND C) are equivalent. The same is true with only OR gates.</p>"
           "<p>With only NAND gates, the brackets matter:</p>"
           + table_html(("Expression", "Column X"), ("(A NAND B) NAND C", "1, 0, 1, 0, 1, 0, 1, 1"), ("A NAND (B NAND C)", "1, 1, 1, 1, 0, 0, 0, 1"))
           + "<p>NOR works in the same way as NAND: the brackets matter.</p>"
           + ways("find the two letters that go into gate 1. Put that gate in brackets. Then write the other NAND and the last letter.", "build the brackets first. Join that gate and the last letter to a second NAND gate."),
  "terms": terms("Equivalent"),
  "steps": ["Write one truth table for each circuit.", "Compare column X, row by row.", "One different row: they are not equivalent.", "All rows the same: they are equivalent."],
  "images": [im("nand-brackets-matter", "two-nands"), im("pairs-parts-nand-nand", "s2-parts-6"), im("pairs-table-nand-nand", "s2-table-6"), im("pairs-to-expression-nand-nand", "s2-expr-6"), im("pairs-to-circuit-nand-nand", "s2-circuit-6")],
  "example": {"title": "find X when A = 1, B = 0 and C = 0", "intro": "<p><strong>Question:</strong> X = A NAND (B NAND C). A is 1, B is 0 and C is 0. What is X?</p>", "circuit": live("A NAND (B NAND C)", work=["B NAND C"]),
              "explain": ["Brackets first: 0 NAND 0 is 1. So P = 1.", "Last gate: 1 NAND 1 is 0. So <strong>X = 0</strong>.", "Tap A to check it."]},
  "mistakes": [{"wrong": "Same gates and same letters mean the same output", "why": "The order of the gates can change the output.", "right": "Compare every row"},
               {"wrong": "Leave out the brackets: A NAND B NAND C", "why": "Nobody can tell which NAND works first.", "right": "Always write the brackets"}],
  "remember": REM2[26],
  "practice": [
    fill_in("Easy", "The other brackets", "Fill in P and X for X = (A NAND B) NAND C.", "(A NAND B) NAND C", "P is 0 only in the last two rows.", "X is 0 only when P and C are both 1.", work=["A NAND B"]),
    write_in("Medium", "Two NOR gates", "Write the expression for this circuit.", "D NOR (E NOR F)", "E and F go into gate 1, so (E NOR F) goes in brackets.", circuit=plain("D NOR (E NOR F)", unnamed=True)),
    board("Challenge", "Move the wires", "This circuit does X = (A NAND B) NAND C. Change it to X = A NAND (B NAND C).", "A NAND (B NAND C)", "B and C go into the first NAND gate.", "A goes straight to the last gate.", gates=("AND", "NAND", "NOT"), start="(A NAND B) NAND C", most=2, work=["B NAND C"])]},
 {"id": "match-checker", "lesson": "match-checker", "title": "The match checker",
  "intro": "<p>XOR gives 1 when two inputs are different. Invert it, and you get 1 when they are the <strong>same</strong>. So X = NOT (A XOR B) finds a match. Column X is 1, 0, 0, 1.</p>"
           "<p>Computers use this circuit to compare two bits.</p>"
           "<p>There is a second way to build it: X = A XOR (NOT B). Here NOT comes before the XOR gate. Column X is 1, 0, 0, 1 again, so the two circuits are equivalent.</p>"
           "<p>You can also add a flip switch. (A XOR B) XOR S finds a match when S is 1, and a difference when S is 0.</p>"
           + ways("write (A XOR B) in brackets. Then write NOT in front.", "join A and B to an XOR gate. Join it to a NOT gate. Join the NOT gate to X."),
  "steps": ["Write the headings: A, B, P, X.", "Fill in P. Ask: are A and B different?", "Fill in X, the opposite of P. It says: are they the same?"],
  "images": [im("odd-sock-factory", "socks"), im("pairs-parts-not-xor", "s2-parts-7")],
  "example": {"title": "do 1 and 1 match?", "intro": "<p><strong>Question:</strong> X = NOT (A XOR B). A is 1 and B is 1. What is X?</p>", "circuit": live("NOT (A XOR B)", work=["A XOR B"]),
              "explain": ["Brackets first: 1 XOR 1 is 0. So P = 0.", "Last gate: NOT 0 is 1. So <strong>X = 1</strong>. They match.", "Tap both switches to check it."]},
  "mistakes": [{"wrong": "AND finds a match", "why": "AND gives 0 for 0 and 0, but they are the same.", "right": "NOT (A XOR B) finds a match"}],
  "remember": REM2[27],
  "practice": [
    fill_in("Easy", "The second way", "Fill in P and X for X = A XOR (NOT B).", "A XOR (NOT B)", "P is the opposite of B: 1, 0, 1, 0.", "X is 1, 0, 0, 1, just like NOT (A XOR B).", work=["NOT B"]),
    write_in("Medium", "Two coins", "Two coins land. H = 1 when coin 1 shows heads. K = 1 when coin 2 shows heads. X = 1 when both coins show the same side. Write the expression.", "NOT (H XOR K)", "XOR finds a difference. NOT turns it into a match."),
    board("Challenge", "Match or no match", "Build X = (A XOR B) XOR C. When C is 1, it finds a match. When C is 0, it finds a difference.", "(A XOR B) XOR C", "Join A and B to the first XOR gate.", "Join it and C to a second XOR gate.", most=2, work=["A XOR B"])]},
]

if __name__ == "__main__":
    save_notes2(2, "Pairs: Notes", "Detailed notes on circuits with two logic gates, using NAND, NOR, XOR, AND, OR and NOT: brackets, three inputs, eight-row truth tables, worked examples and practice tasks.", CONCEPTS)
