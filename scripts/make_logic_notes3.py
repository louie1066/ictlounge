"""Builds content/logic-course/notes-3.json (Logic Gates Basic, Section 3 Threes: the same theory in full, for revision and printing).
Key word cards, alt text and Remember points come from make_logic_section3.py. Run: python3 scripts/make_logic_notes3.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_logic_section3 import E1, E2, E3, W1, W2, W3   # noqa: E402  (first: it adds the key words of Section 3)
from make_logic_section1 import REM, live, plain   # noqa: E402
from make_logic_notes1 import terms, im, board, fill_in, write_in, save_notes   # noqa: E402

CONCEPTS = [
 {"id": "columns-p-and-q", "lesson": "three-gates", "title": "Three gates, with columns P and Q",
  "intro": "<p>A circuit with three gates has one last gate and two gates before it. The last gate gives X.</p>"
           "<p>The other two gates each get a working column. In X = (A OR B) AND (NOT C), <strong>P</strong> is A OR B and <strong>Q</strong> is NOT C. Then X is P AND Q.</p>",
  "terms": terms("Column Q"),
  "circuit": plain(E1, table=True, work=W1),
  "steps": ["Write the headings: A, B, C, P, Q, X.", "Fill in the eight input rows, from 000 to 111.", "Column P: look at A and B only. Work out all eight rows.", "Column Q: look at C only. Work out all eight rows.", "Column X: look at P and Q only. Do not look at A, B and C."],
  "images": [im("three-gates-p-q", "three-gates"), im("working-columns-p-q", "two-columns"), im("expression-parts-three-gates", "parts-three"), im("write-a-table-p-q", "write-pq")],
  "example": {"title": "find X when A = 0, B = 1 and C = 0", "intro": "<p><strong>Question:</strong> X = (A OR B) AND (NOT C). A is 0, B is 1 and C is 0. What is X?</p>", "circuit": live(E1, work=W1),
              "explain": ["P = A OR B. That is 0 OR 1, so P is 1.", "Q = NOT C. That is NOT 0, so Q is 1.", "X = P AND Q. That is 1 AND 1.", "So <strong>X = 1</strong>. Tap the switches to check it."]},
  "mistakes": [{"wrong": "Q = P AND C", "why": "Q is the output of its own gate. That gate is NOT C.", "right": "Q = NOT C"},
               {"wrong": "X = A AND C", "why": "The last gate does not use the inputs. It uses P and Q.", "right": "X = P AND Q"}],
  "remember": REM[31],
  "practice": [
    fill_in("Easy", "Fill in P, Q and X", "Fill in all three columns for X = (A OR B) AND (NOT C).", E1, "P is 0 only when A and B are both 0.", "Q is the opposite of C.", "X is 1 when P and Q are both 1.", work=W1),
    fill_in("Medium", "Another last gate", "Fill in all three columns for X = (NOT A) OR (B AND C).", "(NOT A) OR (B AND C)", "P is 1 in the first four rows, because A is 0.", "Q is 1 in the rows 011 and 111.", work=["NOT A", "B AND C"]),
    board("Challenge", "The torch", "A torch is on when the button or the timer is on, <strong>and</strong> the battery is <strong>not</strong> empty. B = 1 when the button is on. E = 1 when the battery is empty. T = 1 when the timer is on. Build the circuit.", "(B OR T) AND (NOT E)",
          "The button and the timer belong together.", "E goes through a NOT gate.", most=3, order="BTE", work=["B OR T", "NOT E"])]},
 {"id": "expression-to-circuit-notes", "lesson": "expression-to-circuit", "title": "Circuit from an expression",
  "intro": "<p>To draw a circuit from an expression, find the <strong>last gate</strong> first. It is outside the brackets, and its output is X.</p>"
           "<p>Then draw one gate for each part in brackets. Add the inputs at the end.</p>",
  "terms": terms("Last gate"),
  "circuit": plain(E2, table=True, work=W2),
  "steps": ["Find the gate word outside the brackets. This is the last gate.", "Draw the last gate and join it to X.", "Draw a gate for each part in brackets. Join them to the last gate.", "Join the inputs to their gates."],
  "images": [im("find-the-last-gate", "last-gate"), im("draw-in-three-steps", "draw-steps")],
  "example": {"title": "draw X = (NOT A) AND (B OR C)", "intro": "<p><strong>Question:</strong> Draw the circuit for X = (NOT A) AND (B OR C).</p>", "circuit": live("(NOT A) AND (B OR C)", work=["NOT A", "B OR C"]),
              "explain": ["AND is outside the brackets. So AND is the last gate.", "The brackets hold NOT A and B OR C. So draw a NOT gate and an OR gate.", "A goes into NOT. B and C go into OR.", "Tap the switches to test the circuit."]},
  "mistakes": [{"wrong": "Start with the first word of (A AND B) OR (NOT C)", "why": "AND is inside brackets, so it is not the last gate.", "right": "Start with OR"},
               {"wrong": "Two gates for (A AND B) OR (NOT C)", "why": "NOT is a gate too. Count every gate word.", "right": "Three gates: AND, OR, NOT"}],
  "remember": REM[32],
  "practice": [
    board("Easy", "Two NOT gates", "Build the circuit for X = (NOT A) OR (NOT B).", "(NOT A) OR (NOT B)", "OR is the last gate.", "Each input goes through its own NOT gate.", most=3, work=W3),
    board("Medium", "Three inputs", "Build the circuit for X = (A AND B) OR (NOT C).", E2, "OR is the last gate.", "A and B go into AND. C goes into NOT.", most=3, work=W2),
    board("Challenge", "The wrong last gate", "This circuit must do X = (NOT A) AND (B OR C). Find the wrong gate and fix it.", "(NOT A) AND (B OR C)", "The last gate was OR. The word between the brackets is AND.", start="(NOT A) OR (B OR C)", most=3, work=["NOT A", "B OR C"])]},
 {"id": "circuit-to-expression-notes", "lesson": "circuit-to-expression", "title": "Expression from a circuit",
  "intro": "<p>To write an expression from a circuit, go the other way. Start at the inputs. Write what each gate does on the wire after it.</p>"
           "<p>Put brackets around each part. Then write the last gate between the parts.</p>",
  "circuit": plain(E3, table=True, work=W3),
  "steps": ["Start with the gates next to the inputs.", "Write each part, such as NOT A, on its wire.", "Put brackets around each part.", "Write the last gate between the two parts.", "Write X = in front.", "Check it: count the gates and count the brackets."],
  "images": [im("read-from-the-inputs", "read-circuit"), im("same-output-two-ways", "same-output")],
  "example": {"title": "two expressions, one output", "intro": "<p><strong>Question:</strong> Does (NOT A) AND (NOT B) give the same output as NOT (A OR B)?</p>", "circuit": live(E3, work=W3),
              "explain": ["(NOT A) AND (NOT B) gives 1 only when A is 0 and B is 0.", "NOT (A OR B) gives 1 only when A OR B is 0. That is also when both are 0.", "So <strong>yes</strong>. Every row gives the same output."]},
  "mistakes": [{"wrong": "X = NOT A AND NOT B", "why": "It is hard to see the two parts. Brackets make it clear.", "right": "X = (NOT A) AND (NOT B)"},
               {"wrong": "(NOT A) AND (NOT B) = NOT (A AND B)", "why": "In row 01, the first gives 0 and the second gives 1.", "right": "(NOT A) AND (NOT B) = NOT (A OR B)"}],
  "remember": REM[33],
  "practice": [
    write_in("Easy", "Read the circuit", "Write the expression for this circuit.", E1, "The OR gate gives A OR B. The NOT gate gives NOT C.", "The last gate is AND.", circuit=plain(E1), work=W1),
    write_in("Medium", "No names on the gates", "Write the expression for this circuit. Look at the shapes.", "(A AND B) AND (NOT C)", "The two gates with a round front are AND gates.", "C goes through a NOT gate.", circuit=plain("(A AND B) AND (NOT C)", unnamed=True), work=W2),
    write_in("Challenge", "One NOT for two inputs", "This circuit has three gates. Write an expression that gives the same output. Can you find one with only two gates?", "(NOT A) OR (NOT B)", "NOT (A AND B) gives the same output, and it needs only two gates.",
             circuit=plain("(NOT A) OR (NOT B)"), work=W3)]},
 {"id": "problem-statements", "lesson": "story-to-circuit", "title": "Expression and circuit from a problem statement",
  "intro": "<p>A problem statement is a story that tells you what a circuit must do. First give each input a letter, and write what 1 means.</p>"
           "<p>Then look for the gate words. Some gates hide in other words. \u201cNo\u201d can mean NOT, and \u201cbut only if\u201d can mean AND.</p>",
  "terms": terms("Problem statement"),
  "circuit": plain("(B OR D) AND (NOT W)", table=True, work=["B OR D", "NOT W"]),
  "steps": ["Give each input a letter. Write what 1 means.", "Underline the gate words. Look for hidden ones.", "Put the parts that belong together in brackets.", "Write the expression. Then build the circuit."],
  "images": [im("garden-sprinkler", "sprinkler"), im("hidden-gate-words", "hidden-gates")],
  "example": {"title": "the sprinkler", "intro": "<p><strong>Story:</strong> A sprinkler is on when the button is pressed or the soil is dry. But it is not on when it rains.</p><p>B = 1 the button is pressed. D = 1 the soil is dry. W = 1 it is raining.</p>", "circuit": live("(B OR D) AND (NOT W)", work=["B OR D", "NOT W"]),
              "explain": ["\u201cButton or dry\u201d belongs together. Write (B OR D).", "\u201cNot on when it rains\u201d gives (NOT W).", "Both parts must be true, so join them with AND.", "So <strong>X = (B OR D) AND (NOT W)</strong>."]},
  "mistakes": [{"wrong": "W = rain", "why": "This does not say what 1 means.", "right": "W = 1 when it is raining"},
               {"wrong": "\u201cno rain\u201d = W", "why": "W is 1 when it rains. No rain is the opposite.", "right": "\u201cno rain\u201d = NOT W"}],
  "remember": REM[34],
  "practice": [
    write_in("Easy", "The bike light", "A bike light is on when it is dark <strong>and</strong> the bike moves, <strong>or</strong> when the switch is on. D = 1 when it is dark. M = 1 when the bike moves. S = 1 when the switch is on. Write the expression.", "(D AND M) OR S",
             "\u201cDark and moves\u201d belongs together, so it goes in brackets.", "The switch is enough on its own.", work=["D AND M"]),
    write_in("Medium", "The music room", "You can use the music room when you have a key <strong>and</strong> a booking, <strong>but not</strong> when a lesson is on. B = 1 when you have a booking. K = 1 when you have a key. L = 1 when a lesson is on. Write the expression.", "(K AND B) AND (NOT L)",
             "\u201cKey and booking\u201d gives K AND B.", "\u201cBut not\u201d gives AND (NOT L).", work=["K AND B", "NOT L"]),
    board("Challenge", "The greenhouse", "A greenhouse alarm is on when it is hot and the window is shut, or when there is <strong>no</strong> water. H = 1 when it is hot. S = 1 when the window is shut. W = 1 when there is water. Build the circuit.", "(H AND S) OR (NOT W)",
          "\u201cNo water\u201d means NOT W.", "OR joins the two parts.", most=3, work=["H AND S", "NOT W"])]},
 {"id": "testing-a-circuit", "lesson": "find-the-mistake", "title": "Testing a circuit",
  "intro": "<p>To test a circuit, compare its output with the expected output in <strong>every</strong> row. One wrong row means that there is a mistake.</p>"
           "<p>Then use P and Q in the wrong row. They show which gate gives the wrong value. Look for a wrong gate, a missing NOT or swapped wires.</p>",
  "terms": terms("Expected output"),
  "steps": ["Work out the expected output for every row.", "Set the switches to each row and look at X.", "Find a row that is different.", "Check P and Q in that row. Then fix the gate or the wire."],
  "images": [im("compare-every-row", "expected"), im("three-common-mistakes", "three-mistakes")],
  "example": {"title": "find the wrong gate", "intro": "<p><strong>Question:</strong> This circuit must do X = (A AND B) OR (NOT C). When A is 0, B is 1 and C is 1, it gives 1. What is wrong?</p>", "circuit": live("(A OR B) OR (NOT C)", work=["A OR B", "NOT C"]),
              "explain": ["P should be 0 AND 1, which is 0. Q should be NOT 1, which is 0. So X should be 0.", "In this circuit, Q is 0. That is right.", "P is 1. That is wrong, so look at the gate that makes P.", "It is an OR gate. <strong>It should be an AND gate.</strong>"]},
  "mistakes": [{"wrong": "Test only 000 and 111", "why": "The mistake can be in a row that you did not test.", "right": "Test all 8 rows"},
               {"wrong": "Change the expected output", "why": "The expected output comes from the expression. It is right.", "right": "Change the circuit"}],
  "remember": REM[35],
  "practice": [
    board("Easy", "Missing NOT", "This circuit must do X = (A AND B) OR (NOT C). One gate is missing. Fix it.", E2, "C went straight to the OR gate.", "Put a NOT gate between C and the OR gate.", start="(A AND B) OR C", most=3, work=W2),
    board("Medium", "Swapped wires", "This circuit must do X = (A OR B) AND (NOT C). Two wires are swapped. Fix them.", E1, "B went into the NOT gate, and C went into the OR gate.", "Swap the two wires.", start="(A OR C) AND (NOT B)", most=3, work=W1),
    board("Challenge", "Two mistakes", "This circuit must do X = (NOT A) AND (NOT B). It has two mistakes. Fix them both.", E3, "The last gate was OR, and it should be AND.", "B had no NOT gate.", start="(NOT A) OR B", most=3, work=W3)]},
]

if __name__ == "__main__":
    save_notes(3, "Threes: Notes", "Detailed notes on circuits with three logic gates: working columns P and Q, circuits and expressions, problem statements and testing, with practice tasks.", CONCEPTS)
