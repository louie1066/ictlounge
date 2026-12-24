"""Builds content/logic-course-2/notes-3.json (Logic Gates Advanced, Section 3 Threes: the Exam Skills. The same theory in full, for revision and printing).
Key word cards, alt text and Remember points come from make_logic2_section3.py. Run: python3 scripts/make_logic2_notes3.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_logic2_section3 as S3   # noqa: E402   (adds the cards, Remember boxes and alt text of Section 3 to the lists)
import make_logic2_notes1 as notes   # noqa: E402
from make_logic2_notes1 import fill_in, im, live, only_table, plain, save_notes2, table_html, terms   # noqa: E402
from make_logic2_notes2 import ways   # noqa: E402

REM2 = S3.REM2


def board(*args, given=False, most=3, **more):
    """given: the circuit must have the gates of the answer, in the same places."""
    task = notes.board(*args, most=most, **more)
    if given:
        task["starter"]["checks"].append({"type": "given", "label": "Is drawn as given", "fail": "The gates are not the ones in the expression, or they are in a different place."})
    return task


def write_in(*args, **more):
    """An expression to write. When the question shows a circuit, the expression must match it gate by gate."""
    task = notes.write_in(*args, **more)
    if more.get("circuit", {}).get("mode") == "plain":
        task["starter"]["write"]["given"] = True
    return task


def four(short, n):
    """The four diagrams of a circuit: its parts, its table, to the expression, to the circuit."""
    return [im(f"threes-parts-{short}", f"s3-parts-{n}"), im(f"threes-table-{short}", f"s3-table-{n}"), im(f"threes-to-expression-{short}", f"s3-expr-{n}"), im(f"threes-to-circuit-{short}", f"s3-circuit-{n}")]


CONCEPTS = [
 {"id": "table-from-circuit", "lesson": "table-from-a-circuit", "title": "Truth table from a circuit",
  "intro": "<p>A circuit with three gates needs three columns after the inputs. P is the output of gate 1. Q is the output of gate 2. X is the output of the last gate.</p>"
           "<p>In X = (A NAND B) XOR (NOT C), P is A NAND B and Q is NOT C. The last gate is XOR, so X = P XOR Q.</p>"
           "<p><strong>Brackets change the order.</strong> When A, B and C are all 0, (A NAND B) XOR (NOT C) gives 0. But A NAND (B XOR (NOT C)) gives 1.</p>"
           + ways("write each first gate in brackets: (A NAND B) and (NOT C). Then write the last gate between them.", "draw the two gates in the brackets first. Join both to an XOR gate. Join XOR to X."),
  "terms": terms("First gates"),
  "steps": ["Write the headings: A, B, C, P, Q, X.", "Write the 8 rows of inputs, from 000 to 111.", "Fill in P from A and B.", "Fill in Q from C.", "Fill in X from P and Q only."],
  "images": [im("threes-gate-columns", "gate-columns"), *four("nand-xor-not", 1)],
  "example": {"title": "find X when A = 1, B = 1 and C = 0", "intro": "<p><strong>Question:</strong> X = (A NAND B) XOR (NOT C). A is 1, B is 1 and C is 0. What is X?</p>", "circuit": live("(A NAND B) XOR (NOT C)", work=["A NAND B", "NOT C"]),
              "explain": ["Gate 1: 1 NAND 1 is 0. So P = 0.", "Gate 2: NOT 0 is 1. So Q = 1.", "Last gate: 0 XOR 1 is 1. So <strong>X = 1</strong>."]},
  "mistakes": [{"wrong": "Go straight to column X", "why": "Three gates are too many to do in your head. You also lose the marks for your working.", "right": "Fill in P, then Q, then X"},
               {"wrong": "Forget the NOT gate on C", "why": "Then every row of (A NAND B) XOR (NOT C) is wrong.", "right": "Count the gates before you start"}],
  "remember": REM2[31],
  "practice": [
    fill_in("Easy", "Read the circuit", "Fill in P, Q and X for this circuit. P is the AND gate and Q is the NOT gate.", "(A AND B) XOR (NOT C)", "P is 1 only in the last two rows.", "Q is the opposite of C.", "X is 1 when P and Q are different.", work=["A AND B", "NOT C"], circuit=plain("(A AND B) XOR (NOT C)")),
    write_in("Medium", "Now write it", "Write the expression for this circuit.", "(D NAND E) OR (NOT F)", "Gate 1 is (D NAND E). Gate 2 is (NOT F). OR joins them.", circuit=plain("(D NAND E) OR (NOT F)", unnamed=True)),
    board("Challenge", "One gate is missing", "This circuit must do X = (A NAND B) XOR (NOT C). Find what is missing, and fix it.", "(A NAND B) XOR (NOT C)", "The NOT gate was missing.", "C must go through NOT before it gets to XOR.", start="(A NAND B) XOR C", work=["A NAND B", "NOT C"])]},
 {"id": "table-from-expression", "lesson": "table-from-an-expression", "title": "Truth table from an expression",
  "intro": "<p>A long expression becomes short when you <strong>substitute</strong>. Put P in place of the first brackets, and Q in place of the second brackets:</p>"
           "<p>X = (A NOR B) XOR (NOT C) becomes X = P XOR Q.</p>"
           "<p>So each set of brackets gets a column. For column X, look at P and Q only.</p>"
           "<p><strong>Brackets change the order.</strong> When A is 1, B is 0 and C is 0, (A NOR B) XOR (NOT C) gives 1. But A NOR (B XOR (NOT C)) gives 0.</p>"
           + ways("name each gate from its symbol. Write (A NOR B) and (NOT C). Then write XOR between them.", "build NOR and NOT first. Join both to an XOR gate. Join XOR to X."),
  "terms": terms("Substitute"),
  "steps": ["Find the two brackets. Call them P and Q.", "Write the headings and the 8 rows of inputs.", "Fill in P, then Q.", "Cover the input columns with your hand.", "Fill in X from P and Q."],
  "images": [im("threes-substitute", "substitute"), *four("nor-xor-not", 2)],
  "example": {"title": "find X when A = 0, B = 0 and C = 1", "intro": "<p><strong>Question:</strong> X = (A NOR B) XOR (NOT C). A is 0, B is 0 and C is 1. What is X?</p>", "circuit": live("(A NOR B) XOR (NOT C)", work=["A NOR B", "NOT C"]),
              "explain": ["First brackets: 0 NOR 0 is 1. So P = 1.", "Second brackets: NOT 1 is 0. So Q = 0.", "Last gate: 1 XOR 0 is 1. So <strong>X = 1</strong>."]},
  "mistakes": [{"wrong": "X = P XOR C", "why": "C goes through a NOT gate first. The last gate gets Q, not C.", "right": "X = P XOR Q"},
               {"wrong": "Check only seven rows", "why": "One wrong row is still a mistake. OR and XOR differ in only one of their rows.", "right": "Check all 8 rows"}],
  "remember": REM2[32],
  "practice": [
    fill_in("Easy", "Two brackets", "Fill in P, Q and X for X = (A NOR B) OR (NOT C).", "(A NOR B) OR (NOT C)", "P is 1 only in the first two rows.", "X is 0 only when P and Q are both 0.", work=["A NOR B", "NOT C"]),
    fill_in("Medium", "NAND is last", "Fill in P, Q and X for X = (A OR B) NAND (NOT C).", "(A OR B) NAND (NOT C)", "P is 0 only in the first two rows.", "X is 0 only when P and Q are both 1.", work=["A OR B", "NOT C"]),
    board("Challenge", "From the expression", "Build the circuit for X = (A NOR B) XOR (NOT C), as given.", "(A NOR B) XOR (NOT C)", "NOR takes A and B. NOT takes C.", "XOR joins the two gates.", given=True, work=["A NOR B", "NOT C"])]},
 {"id": "circuit-from-expression", "lesson": "circuit-from-an-expression", "title": "Circuit from an expression, as given",
  "intro": "<p>Draw the circuit <strong>as given</strong>. Every gate word in the expression must be a gate in your drawing, in the same place. Do not simplify it.</p>"
           "<p>For X = (A XOR B) NAND (NOT C), draw three gates: XOR, NOT and NAND. A circuit with AND and then NOT in place of NAND gives the same output. But it is not as given, so it can lose marks.</p>"
           "<p><strong>Brackets tell you the place of each gate.</strong> When A is 1, B is 0 and C is 1, (A XOR B) NAND (NOT C) gives 1. But A XOR (B NAND (NOT C)) gives 0.</p>"
           + ways("read your drawing back from the inputs to X. You must get the same expression again.", "draw the gates in the brackets first. Then draw the last gate, and join it to X."),
  "terms": terms("As given"),
  "steps": ["Count the gate words in the expression.", "Write the input letters on the left.", "Draw the gate in each set of brackets.", "Draw the last gate, and join it to X.", "Count the gates in your drawing. Then read it back."],
  "images": [im("threes-as-given", "as-given"), *four("xor-nand-not", 3)],
  "example": {"title": "find X when A = 0, B = 1 and C = 0", "intro": "<p><strong>Question:</strong> X = (A XOR B) NAND (NOT C). A is 0, B is 1 and C is 0. What is X?</p>", "circuit": live("(A XOR B) NAND (NOT C)", work=["A XOR B", "NOT C"]),
              "explain": ["Gate 1: 0 XOR 1 is 1. So P = 1.", "Gate 2: NOT 0 is 1. So Q = 1.", "Last gate: 1 NAND 1 is 0. So <strong>X = 0</strong>."]},
  "mistakes": [{"wrong": "Draw AND, then NOT, for NAND", "why": "The output is the same, but the drawing has an extra gate.", "right": "Draw one NAND gate"},
               {"wrong": "Leave out the small circle on NAND", "why": "Without the circle, the symbol is AND.", "right": "Draw the small circle at the output"}],
  "remember": REM2[33],
  "practice": [
    board("Easy", "Three gates", "Build X = (A AND B) NOR (NOT C), as given.", "(A AND B) NOR (NOT C)", "AND takes A and B. NOT takes C.", "NOR is between the brackets, so it is the last gate.", given=True, work=["A AND B", "NOT C"]),
    board("Medium", "Two NOT gates", "Build X = (NOT A) XOR (NOT B), as given.", "(NOT A) XOR (NOT B)", "A and B each get a NOT gate.", "XOR joins the two NOT gates.", given=True, work=["NOT A", "NOT B"]),
    board("Challenge", "Too many gates", "This circuit gives the right output for X = (A OR B) NAND (NOT C), but it is not as given. Fix it.", "(A OR B) NAND (NOT C)", "AND, then NOT, did the job of NAND.", "Put one NAND gate in their place.", start="NOT ((A OR B) AND (NOT C))", given=True, work=["A OR B", "NOT C"])]},
 {"id": "expression-from-circuit", "lesson": "expression-from-a-circuit", "title": "Expression from a circuit",
  "intro": "<p>Start with the gates that are joined only to inputs. Follow each wire back to its letter.</p>"
           "<p>A dot on a wire is a <strong>junction</strong>. The same signal goes to two gates, so you write its letter twice. If two wires cross with no dot, they are not joined.</p>"
           "<p>In X = (A NOR B) NAND (A XOR C), A goes to the NOR gate and to the XOR gate.</p>"
           "<p><strong>Always write the brackets.</strong> When A, B and C are all 0, (A NOR B) NAND (A XOR C) gives 1. But A NOR (B NAND (A XOR C)) gives 0.</p>"
           + ways("write each first gate in brackets. Then write the last gate between the brackets.", "build both brackets. Join A to both gates. Then join the two gates to NAND, and NAND to X."),
  "terms": terms("Junction"),
  "steps": ["Find the gates that are joined only to inputs.", "Name each one from its symbol.", "Follow its wires back to the letters, and look for dots.", "Put each gate in brackets.", "Write the last gate between the brackets. Write X = in front."],
  "images": [im("threes-junction", "junction"), *four("nor-nand-xor", 4)],
  "example": {"title": "find X when A = 0, B = 0 and C = 1", "intro": "<p><strong>Question:</strong> X = (A NOR B) NAND (A XOR C). A is 0, B is 0 and C is 1. What is X?</p>", "circuit": live("(A NOR B) NAND (A XOR C)", work=["A NOR B", "A XOR C"]),
              "explain": ["Gate 1: 0 NOR 0 is 1. So P = 1.", "Gate 2: 0 XOR 1 is 1. So Q = 1.", "Last gate: 1 NAND 1 is 0. So <strong>X = 0</strong>."]},
  "mistakes": [{"wrong": "A dot means NOT", "why": "A dot on a wire is a junction. The small circle on a gate inverts the signal.", "right": "A dot joins wires"},
               {"wrong": "Write each letter only once", "why": "When a wire splits, the letter belongs to two gates.", "right": "Write the letter for each gate"}],
  "remember": REM2[34],
  "practice": [
    write_in("Easy", "Two brackets", "Write the expression for this circuit.", "(K OR L) XOR (NOT M)", "Gate 1 is (K OR L). Gate 2 is (NOT M). XOR joins them.", circuit=plain("(K OR L) XOR (NOT M)", unnamed=True)),
    write_in("Medium", "Find the junction", "Write the expression for this circuit. One letter is in both brackets.", "(D AND E) NOR (E XOR F)", "The junction is on E.", "Gate 1 is (D AND E). Gate 2 is (E XOR F). NOR joins them.", circuit=plain("(D AND E) NOR (E XOR F)", unnamed=True)),
    fill_in("Challenge", "Check it with a table", "Fill in P, Q and X for this circuit. P is A NAND B. Q is B OR C.", "(A NAND B) AND (B OR C)", "P is 0 only in the last two rows.", "Q is 0 only when B and C are both 0.", work=["A NAND B", "B OR C"], circuit=plain("(A NAND B) AND (B OR C)"))]},
 {"id": "expression-from-table", "lesson": "expression-from-a-truth-table", "title": "Expression, then circuit, from a truth table",
  "intro": "<p>Look only at the rows where X is 1. Write one AND expression for each row. We call it a <strong>row expression</strong>. This is our own name, not an exam word.</p>"
           "<p>If an input is 1, write its letter. If it is 0, write NOT and the letter. Then join the rows with OR.</p>"
           + table_html(("Row A, B", "Row expression"), ("0, 0", "(NOT A) AND (NOT B)"), ("0, 1", "(NOT A) AND B"), ("1, 0", "A AND (NOT B)"), ("1, 1", "A AND B"))
           + "<p>Column X 0, 1, 1, 0 has two rows with a 1. So X = ((NOT A) AND B) OR (A AND (NOT B)). This is also the XOR column, so X = A XOR B is a correct, shorter answer.</p>"
           "<p><strong>The small brackets matter.</strong> They show what NOT works on. When A and B are both 0, ((NOT A) AND B) OR (A AND (NOT B)) gives 0. But (NOT (A AND B)) OR (A AND (NOT B)) gives 1.</p>"
           "<p>With three inputs, each row needs two ANDs. For example, row 0, 0, 1 is ((NOT A) AND (NOT B)) AND C.</p>"
           + ways("start with the NOT gates, then the AND gates. OR is last, and it joins the two big brackets.", "build the NOT gates, then one AND gate for each row. Join them to an OR gate. Join OR to X."),
  "terms": terms("Row expression"),
  "steps": ["Mark each row where X is 1.", "Write one AND for each marked row.", "Put NOT on every input that is 0 in that row.", "Join the row expressions with OR.", "Test it: column X must be the same as in the question."],
  "images": [im("threes-rows-to-expression", "s3-rows-5"), *four("rows", 5), im("threes-rows-three-inputs", "s3-rows-three")],
  "example": {"title": "find X when A = 0 and B = 1", "intro": "<p><strong>Question:</strong> X = ((NOT A) AND B) OR (A AND (NOT B)). A is 0 and B is 1. What is X?</p>", "circuit": live(S3.ROWS, work=["(NOT A) AND B", "A AND (NOT B)"]),
              "explain": ["Small brackets: NOT 0 is 1, and NOT 1 is 0.", "First big brackets: 1 AND 1 is 1. So P = 1.", "Second big brackets: 0 AND 0 is 0. So Q = 0.", "Last gate: 1 OR 0 is 1. So <strong>X = 1</strong>."]},
  "mistakes": [{"wrong": "Join the rows with AND", "why": "An input cannot be 0 and 1 at the same time. So X is always 0.", "right": "Join the rows with OR"},
               {"wrong": "Write an AND for the rows that give 0", "why": "The method uses only the rows where X is 1.", "right": "Use the rows that give 1"}],
  "remember": REM2[35],
  "practice": [
    write_in("Easy", "One row", "Write an expression for this truth table.", "A AND (NOT B)", "X is 1 only in row 1, 0.", "B is 0, so it gets NOT.", circuit=only_table("A AND (NOT B)")),
    write_in("Medium", "Two rows", "Write an expression for this truth table. Write one row at a time.", "((NOT A) AND (NOT B)) OR (A AND B)", "Row 0, 0 is (NOT A) AND (NOT B). Row 1, 1 is A AND B.", "NOT (A XOR B) is also right.", circuit=only_table("((NOT A) AND (NOT B)) OR (A AND B)")),
    board("Challenge", "Table to circuit", "Build a circuit with this truth table. Only one row gives 1.", "((NOT A) AND B) AND C", "The row is 0, 1, 1. So only A gets NOT.", "Join NOT A and B with AND. Then add C with another AND.", circuit=only_table("((NOT A) AND B) AND C"), work=["NOT A", "(NOT A) AND B"])]},
 {"id": "expression-from-problem", "lesson": "expression-from-a-problem-statement", "title": "Expression from a problem statement",
  "intro": "<p>A <strong>problem statement</strong> tells you in words when the output is 1. For example: \u201cThe alarm sounds when the filter is not on, or when the lid is closed and the water is too warm.\u201d</p>"
           "<p>First, write what 1 and 0 mean:</p>"
           + table_html(("Letter", "1 means", "0 means"), ("F", "The filter is on", "The filter is not on"), ("L", "The lid is closed", "The lid is open"), ("T", "The water is too warm", "The water is not too warm"))
           + "<p>\u201cThe filter is not on\u201d is F = 0. So write NOT F. \u201cThe lid is closed and the water is too warm\u201d is L AND T. \u201cOr\u201d joins the parts: X = (NOT F) OR (L AND T).</p>"
           "<p><strong>Brackets keep each part together.</strong> When F, L and T are all 0, (NOT F) OR (L AND T) gives 1. But ((NOT F) OR L) AND T gives 0.</p>"
           + ways("write (NOT F) and (L AND T). Then write OR between them. Compare it with the story.", "build NOT and AND first. Join both to an OR gate. Join OR to X."),
  "terms": terms("Problem statement"),
  "steps": ["Write what 1 and 0 mean for each letter.", "Split the story into parts.", "Change each part. If the story needs a 0, use NOT.", "Put each part in brackets.", "Join the parts with the last gate."],
  "images": [im("threes-story-to-expression", "story-letters"), *four("not-or-and", 6)],
  "example": {"title": "does the alarm sound?", "intro": "<p><strong>Question:</strong> The filter is on, the lid is closed and the water is too warm. X = (NOT F) OR (L AND T). What is X?</p>", "circuit": live("(NOT F) OR (L AND T)", work=["NOT F", "L AND T"]),
              "explain": ["F, L and T are all 1.", "Gate 1: NOT 1 is 0. So P = 0.", "Gate 2: 1 AND 1 is 1. So Q = 1.", "Last gate: 0 OR 1 is 1. So <strong>X = 1</strong>, and the alarm sounds."]},
  "mistakes": [{"wrong": "\u201cThe filter is not on\u201d = F", "why": "F = 1 means that the filter is on.", "right": "\u201cThe filter is not on\u201d = NOT F"},
               {"wrong": "Choose your own letters", "why": "The question gives you the letters. The examiner looks for them.", "right": "Use the letters in the question"}],
  "remember": REM2[36],
  "practice": [
    write_in("Easy", "The raincoat robot", "A robot takes its raincoat when it rains and the bus is not here. B = 1 when the bus is here. R = 1 when it rains. X = 1 when it takes the raincoat. Write the expression.", "R AND (NOT B)", "\u201cNot here\u201d is NOT B. \u201cAnd\u201d joins the parts."),
    write_in("Medium", "The popcorn machine", "A popcorn machine stops when the bowl is full, or when the lid is not closed and the machine is hot. B = 1 when the bowl is full. H = 1 when the machine is hot. L = 1 when the lid is closed. X = 1 when it stops. Write the expression.", "B OR ((NOT L) AND H)", "\u201cNot closed\u201d is NOT L. AND joins it with H.", "\u201cOr\u201d is the last gate."),
    board("Challenge", "The moon base", "A moon base door opens when the air is good, and the visitor has a pass or is not an alien. G = 1 when the air is good. K = 1 when the visitor has a pass. N = 1 when the visitor is an alien. X = 1 when the door opens. Build the circuit.", "G AND (K OR (NOT N))", "\u201cNot an alien\u201d is NOT N. OR joins it with K.", "G goes straight to the last gate, AND.", work=["NOT N", "K OR (NOT N)"])]},
 {"id": "circuit-from-problem", "lesson": "circuit-from-a-problem-statement", "title": "Circuit and truth table from a problem statement",
  "intro": "<p>A <strong>signal word</strong> tells you which gate to use. This is our own name, not an exam word.</p>"
           + table_html(("Words in the story", "Gate"), ("both A and B", "AND"), ("A or B, or both", "OR"), ("not A", "NOT"), ("not both A and B", "NAND"), ("neither A nor B", "NOR"), ("only one of A and B", "XOR"))
           + "<p>Example: \u201cA robot vacuum cleans when neither the cat nor the dog is asleep, or when nobody is home.\u201d C = 1 when the cat is asleep. D = 1 when the dog is asleep. H = 1 when someone is home. So X = (C NOR D) OR (NOT H).</p>"
           "<p><strong>Brackets change the order.</strong> When C is 1, D is 0 and H is 0, (C NOR D) OR (NOT H) gives 1. But C NOR (D OR (NOT H)) gives 0.</p>"
           + ways("write (C NOR D) and (NOT H). Then write OR between them. You can hear the story again.", "build NOR and NOT first. Join both to an OR gate. Join OR to X."),
  "terms": terms("Signal word"),
  "steps": ["Write what 1 and 0 mean for each letter.", "Underline the signal words, and choose a gate for each one.", "Write the expression.", "Draw the circuit.", "Fill in P, Q and X. Check two or three rows against the story."],
  "images": [im("threes-signal-words", "signal-words"), *four("nor-or-not", 7)],
  "example": {"title": "does the vacuum clean?", "intro": "<p><strong>Question:</strong> The cat is awake, the dog is asleep and someone is home. X = (C NOR D) OR (NOT H). What is X?</p>", "circuit": live("(C NOR D) OR (NOT H)", work=["C NOR D", "NOT H"]),
              "explain": ["C is 0, D is 1 and H is 1.", "Gate 1: 0 NOR 1 is 0. So P = 0.", "Gate 2: NOT 1 is 0. So Q = 0.", "Last gate: 0 OR 0 is 0. So <strong>X = 0</strong>, and the vacuum waits."]},
  "mistakes": [{"wrong": "\u201cNot both\u201d means NOR", "why": "NOR gives 0 when one of them is 1. But \u201cnot both\u201d is still true then.", "right": "\u201cNot both\u201d means NAND"},
               {"wrong": "\u201cNobody is home\u201d = H", "why": "H = 1 means that someone is home. Look at your table of letters.", "right": "\u201cNobody is home\u201d = NOT H"}],
  "remember": REM2[37],
  "practice": [
    fill_in("Easy", "The seesaw", "A seesaw is stuck when neither Ana nor Ben is on it, or when it is not oiled. A = 1 when Ana is on it. B = 1 when Ben is on it. C = 1 when it is oiled. P is A NOR B and Q is NOT C. Fill in P, Q and X.", "(A NOR B) OR (NOT C)", "P is 1 only when A and B are both 0.", "X is 0 only when P and Q are both 0.", work=["A NOR B", "NOT C"]),
    write_in("Medium", "The band", "A band can play when the drums and the trumpet are not both broken, and the singer is not ill. D = 1 when the drums are broken. S = 1 when the singer is ill. T = 1 when the trumpet is broken. X = 1 when the band can play. Write the expression.", "(D NAND T) AND (NOT S)", "\u201cNot both\u201d is D NAND T. \u201cNot ill\u201d is NOT S. AND joins them."),
    board("Challenge", "The treasure map", "A map glows when only one of two torches is lit, or when neither the moon nor torch A is out. A = 1 when torch A is lit. B = 1 when torch B is lit. M = 1 when the moon is out. X = 1 when the map glows. Build the circuit.", "(A XOR B) OR (A NOR M)", "\u201cOnly one of two\u201d is A XOR B. \u201cNeither\u201d is A NOR M.", "A goes to two gates.", work=["A XOR B", "A NOR M"])]},
 {"id": "two-key-safe", "lesson": "two-key-safe", "title": "The two-key safe",
  "intro": "<p>This project uses every skill in the section. A safe has two keys, A and B, and a safety switch, S. A light warns when only one key is turned and the safety switch is off.</p>"
           "<p>\u201cOnly one key\u201d is A XOR B. \u201cThe switch is off\u201d is S = 0, so it is NOT S. \u201cAnd\u201d joins them: X = (A XOR B) AND (NOT S).</p>"
           "<p>Column X is 0, 0, 1, 0, 1, 0, 0, 0. The light warns only in rows 010 and 100.</p>"
           "<p>If you use OR in place of XOR, only row 110 is wrong. So test every row.</p>"
           + ways("write (A XOR B) and (NOT S). Then write AND between them.", "build XOR and NOT first. Join both to an AND gate. Join AND to X."),
  "steps": ["Letters: write what 1 and 0 mean.", "Expression: find the signal words, and write the parts in brackets.", "Table: fill in P, then Q, then X.", "Circuit: build it as given.", "Test every row before you submit."],
  "images": [im("two-key-safe", "two-key-safe"), *four("xor-and-not", 8)],
  "example": {"title": "does the light warn?", "intro": "<p><strong>Question:</strong> Key A is turned, key B is not turned and the safety switch is off. X = (A XOR B) AND (NOT S). What is X?</p>", "circuit": live("(A XOR B) AND (NOT S)", work=["A XOR B", "NOT S"]),
              "explain": ["A is 1, B is 0 and S is 0.", "Gate 1: 1 XOR 0 is 1. So P = 1.", "Gate 2: NOT 0 is 1. So Q = 1.", "Last gate: 1 AND 1 is 1. So <strong>X = 1</strong>, and the light warns."]},
  "mistakes": [{"wrong": "\u201cOnly one key\u201d means OR", "why": "OR also gives 1 when both keys are turned.", "right": "\u201cOnly one key\u201d means XOR"}],
  "remember": REM2[38],
  "practice": [
    fill_in("Easy", "Open the door", "The safe door opens when both keys are turned and the safety switch is off. Fill in P, Q and X for X = (A AND B) AND (NOT S).", "(A AND B) AND (NOT S)", "P is 1 only when both keys are turned.", "X is 1 in only one row: 110.", work=["A AND B", "NOT S"]),
    write_in("Medium", "A quiet night", "A green light shows that nobody is at the safe. It is on when neither key is turned and the safety switch is on. A = 1 when key A is turned. B = 1 when key B is turned. S = 1 when the switch is on. Write the expression.", "(A NOR B) AND S", "\u201cNeither key\u201d is A NOR B. \u201cOn\u201d is S = 1, so S does not need NOT."),
    board("Challenge", "Glitch again", "This circuit must do X = (A XOR B) AND (NOT S). Only row 110 is wrong. Find Glitch\u2019s gate, and fix it.", "(A XOR B) AND (NOT S)", "Glitch put OR in place of XOR.", "1 OR 1 is 1, but 1 XOR 1 is 0.", start="(A OR B) AND (NOT S)", given=True, work=["A XOR B", "NOT S"])]},
]

if __name__ == "__main__":
    save_notes2(3, "Threes, the Exam Skills: Notes", "Detailed notes on circuits with three logic gates: go between circuits, logic expressions, truth tables and problem statements, with worked examples and practice tasks.", CONCEPTS)
