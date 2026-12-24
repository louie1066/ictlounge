"""Builds content/logic-course-2/notes-5.json (Logic Gates Advanced, Section 5 Exam Practice: the same theory in full, for revision and printing).
Key word cards, alt text and Remember points come from make_logic2_section5.py. Run: python3 scripts/make_logic2_notes5.py
Four parts, one for each of lessons 1 to 4. The practice tasks are new, so the notes do not give away the answers of sets A and B."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_logic2_section5 as S5   # noqa: E402   (adds the cards, Remember boxes and alt text of Section 5 to the lists)
from make_logic2_notes1 import fill_in, im, live, only_table, plain, save_notes2, table_html, terms   # noqa: E402
from make_logic2_notes2 import ways   # noqa: E402
from make_logic2_notes3 import board, write_in   # noqa: E402
from make_logic2_section5 import BAR_ONE, BRIDGE, BRIDGE_STORY, ONE, THREE, TWO, W1, W2, W3, W4, bar   # noqa: E402

REM2 = S5.REM2


def four(short, n):
    """The four diagrams of a circuit: its parts, its table, to the expression, to the circuit."""
    return [im(f"exam-parts-{short}", f"s5-parts-{n}"), im(f"exam-table-{short}", f"s5-table-{n}"), im(f"exam-to-expression-{short}", f"s5-expr-{n}"), im(f"exam-to-circuit-{short}", f"s5-circuit-{n}")]


CONCEPTS = [
 {"id": "other-ways", "lesson": "other-ways-to-write-logic", "title": "Extra: other ways to write logic",
  "intro": "<p><strong>This part is extra.</strong> The Cambridge IGCSE (0478) logic topic does not say which way to use. Write words, as in this course. But you may see signs in books and in other exams.</p>"
           + table_html(("Words", "Signs", "Other signs"), ("A AND B", "A . B", "A \u2227 B"), ("A OR B", "A + B", "A \u2228 B"), ("NOT A", bar("A", "a line above A"), "\u00acA"), ("A XOR B", "A \u2295 B", "\u2013"))
           + "<p><strong>The line works like brackets.</strong> One long line, " + bar("A . B", "one line above A dot B") + ", is NOT (A AND B). Two short lines, " + bar("A", "a line above A") + " . " + bar("B", "a line above B") + ", are (NOT A) AND (NOT B). They give different outputs in rows 01 and 10.</p>"
           "<p><strong>Take care with +.</strong> In logic, + means OR, so 1 + 1 = 1. In a binary sum, + means add, so 1 + 1 = 10.</p>"
           "<p>The example here is <code>" + BAR_ONE + "</code>. In words, it is X = (NOT (A XOR B)) AND C. P is A XOR B, Q is NOT P, and X is Q AND C.</p>"
           "<p><strong>Move the bracket, and the answer changes.</strong> When A, B and C are all 0, (NOT (A XOR B)) AND C gives 0. But NOT ((A XOR B) AND C) gives 1.</p>"
           + ways("write one gate at a time in words. Then change each word into its sign. Draw the line above the whole part that NOT works on.", "change the signs into words first. Then add XOR, then NOT, then AND. Join AND to X."),
  "terms": terms("Notation", "Overbar"),
  "steps": ["Change the signs into words. Put brackets under each long line.", "Write the headings: A, B, C, P, Q, X.", "Fill in P from A and B.", "Fill in Q. Write the opposite of P.", "Fill in X from Q and C."],
  "images": [im("exam-notation", "s5-notation"), im("exam-long-and-short-lines", "s5-bars"), *four("xor-not-and", 1)],
  "example": {"title": "find X when A = 0, B = 0 and C = 1", "intro": "<p><strong>Question:</strong> <code>" + BAR_ONE + "</code>. A is 0, B is 0 and C is 1. What is X?</p>", "circuit": live(ONE, work=W1),
              "explain": ["Under the line: 0 XOR 0 is 0. So P = 0.", "The line: NOT 0 is 1. So Q = 1.", "The dot: 1 AND 1 is 1. So <strong>X = 1</strong>."]},
  "mistakes": [{"wrong": "A + B means A AND B", "why": "In logic, + means OR. The dot means AND.", "right": "A + B means A OR B"},
               {"wrong": "One long line is the same as two short lines", "why": "A long line works on the whole part. A short line works on one letter.", "right": "Look at how long the line is"}],
  "remember": REM2[51],
  "practice": [
    fill_in("Easy", "One long line", "In signs, there is one line above A . B, then \u2295 C. In words: X = (NOT (A AND B)) XOR C. Fill in P, Q and X.", "(NOT (A AND B)) XOR C", "P is 1 only when A and B are both 1.", "Q is the opposite of P. X is 1 when Q and C are different.", work=["A AND B", "NOT (A AND B)"]),
    write_in("Medium", "Signs into words", "Write this in words: X = (D \u2295 E) . \u00acF. The sign \u00ac means NOT.", "(D XOR E) AND (NOT F)", "\u2295 is XOR. The dot is AND, and it is the last gate."),
    board("Challenge", "Build from signs", "Build X = " + bar("A . B", "one line above A dot B") + " . C. Change it into words first.", "(NOT (A AND B)) AND C", "In words, it is (NOT (A AND B)) AND C.", "NOT works on the output of the first AND gate.", given=True, work=["A AND B", "NOT (A AND B)"])]},
 {"id": "mistakes", "lesson": "mistakes-that-lose-marks", "title": "Mistakes that lose marks",
  "intro": "<p>A <strong>mark scheme</strong> says what earns each mark. This is how it works in one published Cambridge 0478 mark scheme (June 2023):</p>"
           + table_html(("Question", "Marks"), ("Circuit", "1 mark for each correct gate with the correct inputs"), ("Table: 8 correct outputs", "4 marks"), ("Table: 6 or 7 correct", "3 marks"), ("Table: 4 or 5 correct", "2 marks"), ("Table: 2 or 3 correct", "1 mark"))
           + "<p>For an expression, our own questions give 1 mark for each correct gate or part.</p>"
           "<p>In a story, <strong>not both</strong> is NAND, and <strong>neither</strong> is NOR.</p>"
           "<p>The example here is X = (A XOR B) AND (B OR C). P is A XOR B, Q is B OR C, and X is P AND Q.</p>"
           "<p><strong>Lost brackets lose marks.</strong> When A is 1, B is 0 and C is 0, (A XOR B) AND (B OR C) gives 0. But A XOR (B AND (B OR C)) gives 1.</p>"
           + ways("look at the back and at the tip of each symbol. Write each gate in brackets: (A XOR B), then (B OR C). Join them with AND.", "count the gate words. Draw XOR and OR, and say each name. B goes to both. Join them to AND, and AND to X."),
  "terms": terms("Mark scheme"),
  "steps": ["Count the gate words. Then count your gates.", "Check each symbol: small circle, extra curved line, two inputs at most.", "Check that every gate in the expression has its brackets.", "Fill in P and Q before X.", "Check that the table has 8 rows, from 000 to 111."],
  "images": [im("exam-how-marks-work", "s5-marks"), im("exam-symbol-mistakes", "s5-symbols"), *four("xor-and-or", 2)],
  "example": {"title": "find X when A = 0, B = 1 and C = 0", "intro": "<p><strong>Question:</strong> X = (A XOR B) AND (B OR C). A is 0, B is 1 and C is 0. What is X?</p>", "circuit": live(TWO, work=W2),
              "explain": ["Gate 1: 0 XOR 1 is 1. So P = 1.", "Gate 2: 1 OR 0 is 1. So Q = 1.", "Last gate: 1 AND 1 is 1. So <strong>X = 1</strong>."]},
  "mistakes": [{"wrong": "NAND with no small circle", "why": "That is the symbol for AND, so you lose the mark for the gate.", "right": "Draw the small circle at the output"},
               {"wrong": "One gate with three inputs", "why": "A gate has two inputs at most. NOT has only one.", "right": "Use two gates"},
               {"wrong": "\u201cNeither\u201d is NAND", "why": "\u201cNeither\u201d means that both are 0. Only NOR gives 1 there, and 0 in every other row.", "right": "\u201cNeither\u201d is NOR"}],
  "remember": REM2[52],
  "practice": [
    fill_in("Easy", "P and Q first", "Fill in P, Q and X for X = (A XOR B) OR (A AND C).", "(A XOR B) OR (A AND C)", "P is 1 when A and B are different.", "Q is 1 when A and C are both 1.", "X is 1 when P or Q is 1.", work=["A XOR B", "A AND C"]),
    write_in("Medium", "Look for small circles", "Write the expression for this circuit.", "(D NAND E) OR (E NOR F)", "Both first gates have a small circle.", "The flat back is NAND. The curved back is NOR.", circuit=plain("(D NAND E) OR (E NOR F)", unnamed=True)),
    board("Challenge", "A lost circle", "This circuit must do X = (A NOR B) XOR (B AND C). One gate has lost its small circle. Fix it.", "(A NOR B) XOR (B AND C)", "The gate that takes A and B was OR. It must be NOR.", start="(A OR B) XOR (B AND C)", given=True, work=["A NOR B", "B AND C"])]},
 {"id": "set-a", "lesson": "exam-set-a", "title": "Exam-style questions: tables and expressions",
  "intro": "<p>Show your <strong>working</strong>. Only column X gets marks in a table, but P, Q and R help you to get X right. In a \u201cwork out X\u201d question, a middle step can get a mark too.</p>"
           "<p><strong>Time:</strong> Cambridge 0478 Paper 2 has 75 marks in 1 hour 45 minutes. That is about 1 and a half minutes for each mark.</p>"
           "<p>The example here is X = (A NAND (NOT B)) XOR (B OR C). P is NOT B, Q is A NAND P, R is B OR C, and X is Q XOR R.</p>"
           "<p><strong>Move a bracket, and the answer changes.</strong> When A is 0, B is 0 and C is 1, (A NAND (NOT B)) XOR (B OR C) gives 0. But ((A NAND (NOT B)) XOR B) OR C gives 1.</p>"
           + ways("write (NOT B) first. Then write (A NAND (NOT B)) and (B OR C). Join them with XOR.", "draw NOT and OR first. B goes to both. Then draw NAND. Last, join NAND and OR to XOR.")
           + "<p><strong>From a truth table to an expression:</strong> write one AND part for each row where X is 1. Put NOT on each input that is 0. Join the parts with OR.</p>",
  "terms": terms("Working"),
  "steps": ["Read the question twice, and look at the marks.", "Write the headings: A, B, C, P, Q, R, X.", "Fill in P from B. Then fill in Q from A and P.", "Fill in R from B and C.", "Fill in X from Q and R only.", "Check that you have 8 rows."],
  "images": [im("exam-working-columns", "s5-working"), *four("nand-not-xor-or", 3)],
  "example": {"title": "find X when A = 1, B = 0 and C = 1", "intro": "<p><strong>Question:</strong> X = (A NAND (NOT B)) XOR (B OR C). A is 1, B is 0 and C is 1. What is X?</p>", "circuit": live(THREE, work=W3),
              "explain": ["Inside brackets: NOT 0 is 1. So P = 1.", "Gate 2: 1 NAND 1 is 0. So Q = 0.", "Gate 3: 0 OR 1 is 1. So R = 1.", "Last gate: 0 XOR 1 is 1. So <strong>X = 1</strong>."]},
  "mistakes": [{"wrong": "Leave P, Q and R empty", "why": "Then you must do four gates in your head, and it is easy to make a mistake.", "right": "Fill in P, Q and R before X"},
               {"wrong": "Q = A NAND B", "why": "The inside brackets say NOT B. So NAND takes P, not B.", "right": "Q = A NAND P"}],
  "remember": REM2[53],
  "practice": [
    fill_in("Easy", "Complete the table (4 marks)", "Fill in P, Q and X for X = ((NOT A) AND C) XOR B.", "((NOT A) AND C) XOR B", "P is the opposite of A. Q is 1 when P and C are both 1.", "X is 1 when Q and B are different: rows 001, 010, 110 and 111.", work=["NOT A", "(NOT A) AND C"]),
    write_in("Medium", "Circuit to expression (4 marks)", "Write the expression for this circuit. Do not simplify it.", "(D NAND (NOT E)) AND (E OR F)", "1 mark for each gate: (NOT E), (D NAND (NOT E)), (E OR F), and AND.", circuit=plain("(D NAND (NOT E)) AND (E OR F)", unnamed=True)),
    write_in("Challenge", "Table to expression (3 marks)", "Write an expression for this truth table.", "(((NOT A) AND B) AND C) OR ((A AND (NOT B)) AND (NOT C))", "X is 1 in rows 011 and 100. Each row gets one AND part.", "OR joins the two parts.", circuit=only_table("(((NOT A) AND B) AND C) OR ((A AND (NOT B)) AND (NOT C))"))]},
 {"id": "set-b", "lesson": "exam-set-b", "title": "Exam-style questions: circuits and stories",
  "intro": "<p>A <strong>command word</strong> tells you what to do. <strong>Draw</strong> a circuit. <strong>Write</strong> an expression. <strong>Complete</strong> a truth table.</p>"
           "<p>The example here is a castle. " + BRIDGE_STORY + " E = 1 when an enemy is near, K = 1 when a knight waits, and N = 1 at night.</p>"
           "<p>\u201cA knight waits and no enemy is near\u201d is K AND (NOT E). \u201cNeither an enemy nor night\u201d is E NOR N. So X = (K AND (NOT E)) OR (E NOR N).</p>"
           "<p>P is NOT E, Q is K AND P, R is E NOR N, and X is Q OR R.</p>"
           "<p><strong>Keep the brackets in the right place.</strong> When E, K and N are all 0, (K AND (NOT E)) OR (E NOR N) gives 1. But K AND ((NOT E) OR (E NOR N)) gives 0.</p>"
           + ways("write (NOT E) first. Then write (K AND (NOT E)) and (E NOR N). Join them with OR.", "draw NOT and NOR first. E goes to both. Then draw AND, with K and NOT. Last, join AND and NOR to OR.")
           + "<p><strong>Check it against the story:</strong> when an enemy is near, E is 1. In all four of these rows, X is 0. So the bridge stays up.</p>",
  "terms": terms("Command word"),
  "steps": ["Find the command word: draw, write or complete.", "Write what 1 and 0 mean for each letter.", "Find the words that name a gate, such as \u201cneither\u201d.", "Write one part in brackets for each part of the story. Then join them.", "Draw each gate with the right inputs.", "Test one row against the story."],
  "images": [im("exam-command-words", "s5-commands"), im("exam-story-drawbridge", "s5-story"), *four("and-not-or-nor", 4)],
  "example": {"title": "find X when E = 0, K = 1 and N = 1", "intro": "<p><strong>Question:</strong> No enemy is near, a knight waits, and it is night. Does the drawbridge come down?</p>", "circuit": live(BRIDGE, work=W4, order=list("KEN")),
              "explain": ["Inside brackets: NOT 0 is 1. So P = 1.", "Gate 2: 1 AND 1 is 1. So Q = 1.", "Gate 3: 0 NOR 1 is 0. So R = 0.", "Last gate: 1 OR 0 is 1. So <strong>X = 1</strong>, and the bridge comes down."]},
  "mistakes": [{"wrong": "\u201cNo enemy\u201d is E", "why": "E = 1 means that an enemy is near. The story needs E = 0.", "right": "\u201cNo enemy\u201d is NOT E"},
               {"wrong": "Use other letters, such as A, B and C", "why": "The examiner looks for the letters in the question.", "right": "Use E, K and N"}],
  "remember": REM2[54],
  "practice": [
    write_in("Easy", "The snowman (4 marks)", "A snowman smiles when neither the heater nor the sun is on him, or when a child is there and the heater is not on. C = 1 when a child is there. H = 1 when the heater is on. S = 1 when the sun is on him. Write the expression.", "(H NOR S) OR (C AND (NOT H))", "\u201cNeither the heater nor the sun\u201d is H NOR S.", "\u201cA child is there and the heater is not on\u201d is C AND (NOT H).", work=["H NOR S", "NOT H", "C AND (NOT H)"]),
    fill_in("Medium", "Complete the table (4 marks)", "Fill in P, Q, R and X for X = (A NAND B) AND (B XOR (NOT C)).", "(A NAND B) AND (B XOR (NOT C))", "P is 0 only when A and B are both 1.", "Q is the opposite of C. R is 1 when B and Q are different.", "X is 1 when P and R are both 1.", work=["A NAND B", "NOT C", "B XOR (NOT C)"]),
    board("Challenge", "The ghost train (4 marks)", "A ghost train starts when both levers are down. It also starts when neither lever is down and a ghost is on board. G = 1 when a ghost is on board. L = 1 when the left lever is down. R = 1 when the right lever is down. Draw the circuit.",
          "(L AND R) OR ((L NOR R) AND G)", "\u201cBoth levers\u201d is L AND R. \u201cNeither lever\u201d is L NOR R.", "The ghost joins only the second part, with AND. OR joins the two parts.", most=4, order="LRG",
          steps=["1. Tap AND to add AND gate 1. Join L and R to it.", "2. Tap NOR to add a NOR gate. Join L and R to it too.", "3. Tap AND to add AND gate 2. Join the NOR gate and G to it.", "4. Tap OR to add an OR gate. Join both AND gates to it. Join it to X."])]},
]

if __name__ == "__main__":
    save_notes2(5, "Exam Practice: Notes", "Detailed notes for logic gates exam questions: how marks work, mistakes to avoid, tables, expressions, circuits and stories, with worked examples and practice tasks.", CONCEPTS)
