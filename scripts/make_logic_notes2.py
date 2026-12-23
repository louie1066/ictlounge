"""Builds content/logic-course/notes-2.json (Logic Gates Basic, Section 2 Pairs: the same theory in full, for revision and printing).
Key word cards, alt text and Remember points come from make_logic_section2.py. Run: python3 scripts/make_logic_notes2.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_logic_section2   # noqa: E402,F401  (first: it adds the key words of Section 2)
from make_logic_section1 import REM, live, plain, only_table   # noqa: E402
from make_logic_notes1 import terms, im, board, fill_in, write_in, save_notes   # noqa: E402

AB = ["A AND B"]
CONCEPTS = [
 {"id": "two-gates", "lesson": "join-two-gates", "title": "Two gates and column P",
  "intro": "<p>The output of one gate can be the input of the next gate. In X = NOT (A AND B), the AND gate comes first. Its output goes into the NOT gate.</p>"
           "<p>We call the wire in the middle <strong>P</strong>. In the truth table, P gets its own column.</p>",
  "terms": terms("Working column"),
  "circuit": plain("NOT (A AND B)", table=True, work=AB),
  "steps": ["Write the inputs in binary order.", "Find the first gate. Fill in column P for every row.", "Use P as the input of the next gate.", "Write the answer in column X."],
  "images": [im("car-door-beep", "car-doors"), im("join-two-gates", "two-gates"), im("working-column", "work-column")],
  "example": {"title": "find X when A = 1 and B = 0", "intro": "<p><strong>Question:</strong> X = NOT (A AND B). A is 1 and B is 0. What is X?</p>", "circuit": live("NOT (A AND B)", work=AB),
              "explain": ["P = A AND B. That is 1 AND 0, so P is 0.", "X = NOT P. That is NOT 0.", "So <strong>X = 1</strong>. Tap the switches to check it."]},
  "mistakes": [{"wrong": "X = 0, 0, 0, 1", "why": "This is column P. The NOT gate is still to come.", "right": "X = 1, 1, 1, 0"},
               {"wrong": "X = A AND B NOT", "why": "NOT goes before the part that it changes.", "right": "X = NOT (A AND B)"}],
  "remember": REM[21],
  "practice": [
    fill_in("Easy", "Fill in P and X", "Fill in both columns for X = NOT (A AND B).", "NOT (A AND B)", "P is 1 only in the last row.", "X is the opposite of P.", work=AB),
    board("Medium", "The lunch box", "A warning is on when the lunch and the water are <strong>not both</strong> packed. L = 1 when the lunch is packed. W = 1 when the water is packed. Build the circuit.", "NOT (L AND W)",
          "The AND gate checks that both are packed.", "The NOT gate gives the opposite.", most=2, work=["L AND W"]),
    board("Challenge", "One gate too many", "This circuit must do X = NOT (A AND B). It has two NOT gates at the end. Fix it and use only two gates.", "NOT (A AND B)",
          "The second NOT turned the signal back again.", "Delete one NOT gate and join the wires.", start="NOT (NOT (A AND B))", most=2, work=AB)]},
 {"id": "brackets", "lesson": "where-the-not-goes", "title": "Brackets and the place of NOT",
  "intro": "<p>Brackets show which part to work out first. That part is the gate nearest to the inputs.</p>"
           "<p>NOT (A AND B) puts the NOT gate <strong>after</strong> the AND gate. (NOT A) AND B puts the NOT gate on input A, <strong>before</strong> the AND gate.</p>",
  "terms": terms("Brackets"),
  "circuit": plain("(NOT A) AND B", table=True, work=["NOT A"]),
  "steps": ["Find the brackets.", "Work out the part inside them. This is P.", "Put P in place of the brackets.", "Work out the last gate. This is X."],
  "images": [im("brackets-first", "brackets"), im("not-in-two-places", "not-place")],
  "example": {"title": "find X when A = 0 and B = 1", "intro": "<p><strong>Question:</strong> X = (NOT A) AND B. A is 0 and B is 1. What is X?</p>", "circuit": live("(NOT A) AND B", work=["NOT A"]),
              "explain": ["The brackets hold NOT A. That is NOT 0, so P is 1.", "X = P AND B. That is 1 AND 1.", "So <strong>X = 1</strong>. Tap the switches to check it."]},
  "mistakes": [{"wrong": "(NOT A) AND B = NOT (A AND B)", "why": "They use the same gates, but they give different outputs.", "right": "They are two different circuits"},
               {"wrong": "NOT A AND B", "why": "Without brackets, it is hard to see what comes first.", "right": "(NOT A) AND B"}],
  "remember": REM[22],
  "practice": [
    fill_in("Easy", "NOT on one input", "Fill in both columns for X = (NOT A) AND B.", "(NOT A) AND B", "P is the opposite of A.", "X is 1 only when P and B are both 1.", work=["NOT A"]),
    board("Medium", "The night bus", "A bus light is on when it is <strong>not</strong> day <strong>and</strong> the bus moves. D = 1 when it is day. M = 1 when the bus moves. Build the circuit.", "(NOT D) AND M",
          "The word \u201cnot\u201d is about the day only.", "So only D goes through a NOT gate.", most=2, work=["NOT D"]),
    board("Challenge", "From table to circuit", "Build a circuit with this truth table. Use one NOT gate and one AND gate.", "A AND (NOT B)", "X is 1 only when A is 1 and B is 0.", "So the NOT gate goes on B.",
          most=2, circuit=only_table("A AND (NOT B)"), work=["NOT B"])]},
 {"id": "or-and-not", "lesson": "or-with-not", "title": "OR with NOT",
  "intro": "<p>NOT (A OR B) gives 1 only when both inputs are 0. The OR gate comes first, and NOT gives the opposite.</p>"
           "<p>A OR (NOT B) is different. The NOT gate changes B only. A goes straight to the OR gate.</p>",
  "circuit": plain("A OR (NOT B)", table=True, work=["NOT B"]),
  "steps": ["Look at the brackets. Is it OR or NOT inside?", "Fill in column P for that part.", "Then work out the other gate.", "Check the row 00. It is easy to get wrong."],
  "images": [im("hotel-free-sign", "hotel-sign"), im("not-on-one-input", "not-one")],
  "example": {"title": "find X when A = 0 and B = 0", "intro": "<p><strong>Question:</strong> X = NOT (A OR B). A is 0 and B is 0. What is X?</p>", "circuit": live("NOT (A OR B)", work=["A OR B"]),
              "explain": ["P = A OR B. That is 0 OR 0, so P is 0.", "X = NOT P. That is NOT 0.", "So <strong>X = 1</strong>. This is the only row that gives 1."]},
  "mistakes": [{"wrong": "NOT (0 OR 0) = 0", "why": "0 OR 0 is 0. Then NOT changes it to 1.", "right": "NOT (0 OR 0) = 1"},
               {"wrong": "0 OR (NOT 0) = 0", "why": "NOT 0 is 1. Then 0 OR 1 is 1.", "right": "0 OR (NOT 0) = 1"}],
  "remember": REM[23],
  "practice": [
    fill_in("Easy", "NOT after OR", "Fill in both columns for X = NOT (A OR B).", "NOT (A OR B)", "P is 0 only in the first row.", "So X is 1 only in the first row.", work=["A OR B"]),
    board("Medium", "The porch light", "A porch light is on when the button is pressed <strong>or</strong> it is <strong>not</strong> day. B = 1 when the button is pressed. D = 1 when it is day. Build the circuit.", "B OR (NOT D)",
          "The word \u201cnot\u201d is about the day only.", "The button goes straight to the OR gate.", most=2, work=["NOT D"]),
    board("Challenge", "The quiet room", "A \u201cQuiet\u201d sign is on when there is no music and no talking. M = 1 when there is music. T = 1 when someone talks. Use an OR gate and a NOT gate.", "NOT (M OR T)",
          "First ask: is there music or talking?", "Then NOT gives the opposite.", gates=("OR", "NOT"), most=2, work=["M OR T"])]},
 {"id": "three-inputs-eight-rows", "lesson": "three-inputs", "title": "Three inputs and eight rows",
  "intro": "<p>Three inputs can be set in eight ways, so the truth table has <strong>8 rows</strong>. Each new input doubles the number of rows: 2, 4, 8.</p>"
           "<p>In this course, AND and OR gates have two inputs. So three inputs need two gates. (A AND B) AND C gives 1 only when all three inputs are 1.</p>",
  "terms": terms("Binary order"),
  "circuit": plain("(A AND B) AND C", table=True, work=AB),
  "steps": ["Column A: write 0 four times, then 1 four times.", "Column B: write 0, 0, 1, 1. Then do it again.", "Column C: write 0, 1, 0, 1. Then do it again.", "Check that the last row is 111."],
  "images": [im("coaster-three-checks", "coaster"), im("eight-rows", "eight-rows"), im("rows-double", "doubling")],
  "example": {"title": "find X when A = 1, B = 1 and C = 0", "intro": "<p><strong>Question:</strong> X = (A AND B) AND C. A is 1, B is 1 and C is 0. What is X?</p>", "circuit": live("(A AND B) AND C", work=AB),
              "explain": ["P = A AND B. That is 1 AND 1, so P is 1.", "X = P AND C. That is 1 AND 0.", "So <strong>X = 0</strong>. Tap the switches to check it."]},
  "mistakes": [{"wrong": "3 inputs = 6 rows", "why": "The rows double each time. They do not go up by 2.", "right": "3 inputs = 8 rows"},
               {"wrong": "000, 001, 011, 010", "why": "Count in binary. 2 is 010 and 3 is 011.", "right": "000, 001, 010, 011"}],
  "remember": REM[24],
  "practice": [
    fill_in("Easy", "All three", "Fill in both columns for X = (A AND B) AND C.", "(A AND B) AND C", "P is 1 in the last two rows.", "X is 1 only in the last row.", work=AB),
    board("Medium", "Any window", "An alarm is on when window A, window B <strong>or</strong> window C is open. 1 means open. Build the circuit with two gates.", "(A OR B) OR C", "One open window is enough.", "Three inputs need two OR gates.", most=2, work=["A OR B"]),
    board("Challenge", "The wrong gate", "This circuit must give 1 only when all three inputs are 1. Find the wrong gate and fix it.", "(A AND B) AND C", "The first gate was OR. Rows 011 and 101 were wrong.", start="(A OR B) AND C", most=2, work=AB)]},
 {"id": "and-with-or-notes", "lesson": "and-with-or", "title": "AND with OR",
  "intro": "<p>When a circuit mixes AND and OR, the brackets matter. (A AND B) OR C does AND first. A AND (B OR C) does OR first.</p>"
           "<p>They use the same letters and the same gates. But their outputs are different.</p>",
  "circuit": plain("(A AND B) OR C", table=True, work=AB),
  "steps": ["Find the part in brackets and fill in column P.", "Cross out the brackets and write P in their place.", "Use P and the letter that is left to fill in X.", "In a story, put the part that belongs together in brackets."],
  "images": [im("move-the-brackets", "move"), im("story-with-brackets", "story-brackets")],
  "example": {"title": "the same inputs, other brackets", "intro": "<p><strong>Question:</strong> X = A AND (B OR C). A is 0, B is 1 and C is 1. What is X?</p>", "circuit": live("A AND (B OR C)", work=["B OR C"]),
              "explain": ["P = B OR C. That is 1 OR 1, so P is 1.", "X = A AND P. That is 0 AND 1.", "So <strong>X = 0</strong>. With (A AND B) OR C, the answer is 1."]},
  "mistakes": [{"wrong": "(A AND B) OR C = A AND (B OR C)", "why": "In row 001, the first gives 1 and the second gives 0.", "right": "They are two different circuits"},
               {"wrong": "A AND B OR C", "why": "Without brackets, a reader can choose the wrong gate first.", "right": "(A AND B) OR C"}],
  "remember": REM[25],
  "practice": [
    fill_in("Easy", "AND first", "Fill in both columns for X = (A AND B) OR C.", "(A AND B) OR C", "P is 1 in the last two rows.", "X is 1 when P is 1, when C is 1, or both.", work=AB),
    board("Medium", "The pet door", "A pet door opens for the cat <strong>or</strong> the dog. It works only when it is day. C = 1 for the cat. D = 1 for the dog. L = 1 when it is day. Build the circuit.", "(C OR D) AND L",
          "The cat and the dog belong together, so they go in brackets.", "Then AND joins them with L.", most=2, work=["C OR D"]),
    board("Challenge", "From table to circuit", "Build a circuit with this truth table. Use one AND gate and one OR gate.", "(A OR B) AND C", "X can be 1 only when C is 1. So C goes into the AND gate.", "A or B is enough for the other part.",
          most=2, circuit=only_table("(A OR B) AND C"), work=["A OR B"])]},
 {"id": "write-two-gates", "lesson": "and-with-or", "title": "Write expressions and tables for two gates",
  "intro": "<p><strong>To write an expression with two gates</strong>, start at the gate next to the inputs. Write it in brackets. Then add the next gate. For example, A and B go into an OR gate: (A OR B). Then AND joins it with C: X = (A OR B) AND C.</p>"
           "<p><strong>To write its truth table</strong>, use the headings A, B, C, P and X. P is the part in brackets. Finish one column before you start the next. For P, look at the inputs. For X, look at P and the input that is left.</p>",
  "steps": ["Write the first gate and its inputs: A OR B", "Put brackets around it: (A OR B)", "Add the next gate and its other input: (A OR B) AND C", "Write the output in front: X = (A OR B) AND C", "For the table, fill in the inputs, then P, then X."],
  "images": [im("expression-parts-two-gates", "parts-two"), im("write-a-table-p", "write-p"), im("write-eight-rows", "write-eight"), im("write-a-table-eight", "write-eight-x")],
  "example": {"title": "from a circuit to an expression", "intro": "<p><strong>Question:</strong> Write the expression for this circuit.</p>", "circuit": plain("A AND (NOT B)", table=True, work=["NOT B"]),
              "explain": ["B goes into the NOT gate first. Write (NOT B).", "A and (NOT B) go into the AND gate. Write A AND (NOT B).", "So the answer is <strong>X = A AND (NOT B)</strong>.", "In the table, P is NOT B. Then X is A AND P."]},
  "mistakes": [{"wrong": "X = NOT A AND B", "why": "A reader cannot see what NOT changes. Use brackets.", "right": "X = (NOT A) AND B, or X = NOT (A AND B)"},
               {"wrong": "Headings: A, B, X, P", "why": "You need P before you can work out X.", "right": "Headings: A, B, P, X"}],
  "remember": REM[25],
  "practice": [
    write_in("Easy", "NOT at the end", "Write the expression for this circuit.", "NOT (A OR B)", "The OR gate is first, so A OR B goes in brackets.", "NOT changes the whole part.", circuit=plain("NOT (A OR B)"), work=["A OR B"]),
    write_in("Medium", "Three inputs", "Write the expression for this circuit.", "(A AND B) OR C", "The AND gate is first, so A AND B goes in brackets.", circuit=plain("(A AND B) OR C"), work=AB),
    fill_in("Challenge", "The whole table", "Write columns P and X for X = A OR (B AND C). P is B AND C.", "A OR (B AND C)", "P is 1 only when B and C are both 1.", "X is 1 when A is 1, when P is 1, or both.", work=["B AND C"])]},
]

if __name__ == "__main__":
    save_notes(2, "Pairs: Notes", "Detailed notes on joining two logic gates, working columns, brackets and three-input truth tables, with worked examples and practice tasks.", CONCEPTS)
