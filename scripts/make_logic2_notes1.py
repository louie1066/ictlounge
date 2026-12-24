"""Builds content/logic-course-2/notes-1.json (Logic Gates Advanced, Section 1 notes: the same theory in full, for revision and printing).
Key word cards, alt text and Remember points come from make_logic2_section1.py. Run: python3 scripts/make_logic2_notes1.py
Later sections: from make_logic2_notes1 import terms, im, board, fill_in, write_in, save_notes2."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_logic_notes1 as basic   # noqa: E402
from make_logic_notes1 import fill_in, save_notes, table_html   # noqa: E402,F401
from make_logic2_section1 import ALT2, LC2, OR_XOR, REM2, SIX, T2, live, only_table, plain   # noqa: E402,F401


def terms(*names):
    return [{"term": T2[n]["word"], "say": T2[n]["say"], "eg": T2[n]["eg"], **({"mark": T2[n]["mark"]} if "mark" in T2[n] else {})} for n in names]


def im(name, key):
    return {"src": f"logic-course-2/{name}.svg", "alt": ALT2[key]}


def board(*args, gates=SIX, **more):
    return basic.board(*args, gates=gates, **more)


def write_in(*args, gates=SIX, **more):
    task = basic.write_in(*args, **more)
    task["starter"]["write"]["gates"] = list(gates)
    return task


def save_notes2(number, title, summary, concepts):
    save_notes(number, title, summary, concepts, folder=LC2)


CONCEPTS = [
 {"id": "small-circle", "lesson": "the-small-circle", "title": "Invert and the small circle",
  "intro": "<p>To <strong>invert</strong> a signal is to change it to its opposite. 0 becomes 1, and 1 becomes 0. A NOT gate does this.</p>"
           "<p>A <strong>small circle</strong> at the output of a symbol means that the output is inverted. NOT, NAND and NOR have one.</p>"
           "<p>You can invert the output of any gate. The expression X = NOT (A AND B) means: X is the opposite of A AND B.</p>"
           "<p><strong>Brackets:</strong> the gate in the brackets works first. We call its output P. Then the other gate works on P. If you move the brackets, you get a different circuit.</p>"
           "<p><strong>From circuit to expression:</strong> start at the inputs. Write gate 1 and put it in brackets. Then write gate 2. End with the output: X = NOT (A AND B).</p>"
           "<p><strong>From expression to circuit:</strong> count the gates. Build the gate in the brackets first. Join it to the last gate. Then join the last gate to X.</p>",
  "terms": terms("Invert", "Small circle"),
  "steps": ["Write the headings: A, B, P, X.", "Write the inputs in order: 00, 01, 10, 11.", "Do the brackets first. Write the result in column P.", "Invert P. Write the result in column X.", "Read a row to check it: when A is 1 and B is 0, X is 1."],
  "images": [im("invert-a-signal", "invert"), im("small-circle", "circle"), im("expression-parts-not-and", "parts-two"), im("circuit-to-expression", "to-expression"), im("expression-to-circuit", "to-circuit")],
  "example": {"title": "find X when A = 1 and B = 1", "intro": "<p><strong>Question:</strong> X = NOT (A AND B). A is 1 and B is 1. What is X?</p>", "circuit": live("NOT (A AND B)", work=["A AND B"]),
              "explain": ["Brackets first: 1 AND 1 is 1. So P = 1.", "Invert P: NOT 1 is 0. So <strong>X = 0</strong>.", "Tap both switches to check it."]},
  "mistakes": [{"wrong": "NOT (0 OR 1) = 1", "why": "0 OR 1 is 1. Then NOT inverts it.", "right": "NOT (0 OR 1) = 0"},
               {"wrong": "The small circle is only for decoration", "why": "It inverts the output. Without it, the symbol is a different gate.", "right": "Always draw the small circle"}],
  "remember": REM2[1],
  "practice": [
    fill_in("Easy", "Invert OR", "Fill in P and X for X = NOT (A OR B).", "NOT (A OR B)", "P is A OR B: 0, 1, 1, 1.", "X is the opposite of P: 1, 0, 0, 0.", work=["A OR B"]),
    write_in("Medium", "Read the circuit", "Write the expression for this circuit.", "NOT (D AND S)", "The last gate is NOT. The AND gate goes in brackets.", circuit=plain("NOT (D AND S)", unnamed=True)),
    board("Challenge", "Two gates", "Build the circuit for X = NOT (A OR B). Use an OR gate and a NOT gate.", "NOT (A OR B)", "Join A and B to the OR gate.", "Join the OR gate to the NOT gate, and the NOT gate to X.", gates=("AND", "OR", "NOT"), most=2, work=["A OR B"])]},
 {"id": "nand-gate", "lesson": "the-nand-gate", "title": "The NAND gate",
  "intro": "<p>A <strong>NAND gate</strong> gives 0 only when both inputs are 1. In every other row it gives 1. NAND is short for NOT AND.</p>"
           "<p>The logic expression is X = A NAND B. Say: \u201cX is A NAND B\u201d. It means that X is 0 only when A and B are both 1.</p>"
           "<p>The truth table has one 0, in the last row. It says: when A is 1 and B is 1, X is 0.</p><p>The symbol is the AND shape with a small circle.</p>",
  "terms": terms("NAND gate"),
  "circuit": plain("A NAND B", table=True),
  "steps": ["Write the headings A, B and X. You can add P as a helper.", "Write the inputs in order: 00, 01, 10, 11.", "Work out A AND B for each row. This is P.", "Invert P. This is X."],
  "images": [im("nand-car-park", "car-park"), im("nand-symbol", "nand-symbol"), im("expression-parts-nand", "parts-nand"), im("write-a-table-nand", "write-nand")],
  "example": {"title": "find X when A = 1 and B = 0", "intro": "<p><strong>Question:</strong> X = A NAND B. A is 1 and B is 0. What is X?</p>", "circuit": live("A NAND B"),
              "explain": ["Put in the numbers: X = 1 NAND 0.", "1 AND 0 is 0.", "Invert it: <strong>X = 1</strong>. Tap A to check it."]},
  "mistakes": [{"wrong": "0 NAND 0 = 0", "why": "0 AND 0 is 0. Then the small circle inverts it.", "right": "0 NAND 0 = 1"},
               {"wrong": "X = NAND A B", "why": "The gate word goes between its two inputs.", "right": "X = A NAND B"},
               {"wrong": "The AND shape with no circle", "why": "That is AND. NAND needs the small circle.", "right": "The AND shape with a small circle"}],
  "remember": REM2[2],
  "practice": [
    fill_in("Easy", "The NAND table", "Fill in the truth table for X = A NAND B.", "A NAND B", "Only row 11 gives 0."),
    write_in("Medium", "The lift", "A \u201cPlease wait\u201d light is on unless both lift doors are closed. L = 1 when the left door is closed. R = 1 when the right door is closed. Write the expression with one gate.", "L NAND R", "The light goes off in only one row: when L and R are both 1."),
    board("Challenge", "Two gates to one", "This circuit uses AND and NOT. Build one that gives the same output with only one gate.", "A NAND B", "AND, then NOT is NAND.", start="NOT (A AND B)")]},
 {"id": "nor-gate", "lesson": "the-nor-gate", "title": "The NOR gate",
  "intro": "<p>A <strong>NOR gate</strong> gives 1 only when both inputs are 0. In every other row it gives 0. NOR is short for NOT OR.</p>"
           "<p>The logic expression is X = A NOR B. Say: \u201cX is A NOR B\u201d. It means that X is 1 only when A and B are both 0.</p>"
           "<p>The truth table has one 1, in the first row. It says: when A is 0 and B is 0, X is 1.</p><p>The symbol is the OR shape with a small circle.</p>",
  "terms": terms("NOR gate"),
  "circuit": plain("A NOR B", table=True),
  "steps": ["Write the headings A, B and X. You can add P as a helper.", "Write the inputs in order: 00, 01, 10, 11.", "Work out A OR B for each row. This is P.", "Invert P. This is X."],
  "images": [im("nor-bus", "bus"), im("nor-symbol", "nor-symbol"), im("expression-parts-nor", "parts-nor"), im("write-a-table-nor", "write-nor")],
  "example": {"title": "find X when A = 0 and B = 1", "intro": "<p><strong>Question:</strong> X = A NOR B. A is 0 and B is 1. What is X?</p>", "circuit": live("A NOR B"),
              "explain": ["Put in the numbers: X = 0 NOR 1.", "0 OR 1 is 1.", "Invert it: <strong>X = 0</strong>. Tap B to check it."]},
  "mistakes": [{"wrong": "0 NOR 1 = 1", "why": "That is the NAND answer. NOR gives 1 only for 00.", "right": "0 NOR 1 = 0"},
               {"wrong": "Column X: 1, 1, 1, 0", "why": "This is column X for NAND.", "right": "Column X: 1, 0, 0, 0"}],
  "remember": REM2[3],
  "practice": [
    fill_in("Easy", "The NOR table", "Fill in the truth table for X = A NOR B.", "A NOR B", "Only row 00 gives 1."),
    write_in("Medium", "The quiet library", "A green light is on only when nobody talks and no phone rings. P = 1 when a phone rings. T = 1 when someone talks. Write the expression with one gate.", "P NOR T", "The light is on in only one row: when P and T are both 0."),
    board("Challenge", "Glitch was here", "This circuit must do X = A NOR B. Test it, find the mistake and fix it.", "A NOR B", "The gate was NAND. Rows 01 and 10 were wrong.", start="A NAND B")]},
 {"id": "xor-gate", "lesson": "the-xor-gate", "title": "The XOR gate",
  "intro": "<p>An <strong>XOR gate</strong> gives 1 only when its inputs are different. When they are the same, it gives 0. Say \u201cex-or\u201d.</p>"
           "<p>The logic expression is X = A XOR B. It means that X is 1 only when A and B are different.</p>"
           "<p>The truth table gives 1 in the two middle rows. Row 3 says: when A is 1 and B is 0, X is 1.</p><p>The symbol is the OR shape with an extra curved line at the back. It has no small circle.</p>",
  "terms": terms("XOR gate"),
  "circuit": plain("A XOR B", table=True),
  "steps": ["Write the headings: A, B, X.", "Write the inputs in order: 00, 01, 10, 11.", "Ask in each row: are A and B different?", "Write 1 for different. Write 0 for the same."],
  "images": [im("four-gates-or-one", "one-gate"), im("xor-symbol", "xor-symbol"), im("expression-parts-xor", "parts-xor"), im("write-a-table-xor", "write-xor")],
  "example": {"title": "find X when A = 1 and B = 1", "intro": "<p><strong>Question:</strong> X = A XOR B. A is 1 and B is 1. What is X?</p>", "circuit": live("A XOR B"),
              "explain": ["Put in the numbers: X = 1 XOR 1.", "The inputs are the same.", "So <strong>X = 0</strong>. Tap both switches to check it."]},
  "mistakes": [{"wrong": "1 XOR 1 = 1", "why": "The inputs are the same, so there is no difference.", "right": "1 XOR 1 = 0"},
               {"wrong": "1 XOR 1 = 2", "why": "A gate gives only 1 or 0.", "right": "1 XOR 1 = 0"}],
  "remember": REM2[4],
  "practice": [
    fill_in("Easy", "The XOR table", "Fill in the truth table for X = A XOR B.", "A XOR B", "Rows 01 and 10 have different inputs, so they give 1."),
    write_in("Medium", "Odd socks", "A light is on when your two socks do not match. L = 1 when the left sock is red. R = 1 when the right sock is red. Each sock is red or blue. Write the expression.", "L XOR R", "The light looks for a difference. That is XOR."),
    board("Challenge", "One gate is enough", "This circuit does the job of XOR with four gates. Build it with only one gate.", "A XOR B", "Both circuits give 0, 1, 1, 0.", start="(A OR B) AND (NOT (A AND B))")]},
 {"id": "xor-or-or", "lesson": "xor-and-or", "title": "XOR or OR?",
  "intro": "<p><strong>OR</strong> means one, or both. <strong>XOR</strong> means one, but not both. This is what \u201cexclusive\u201d means.</p>"
           "<p>The two tables are different in only one row: 11. There, OR gives 1 and XOR gives 0.</p>"
           + table_html(("Words in the story", "Gate"), ("A or B, or both", "OR"), ("at least one", "OR"), ("A or B, but not both", "XOR"), ("only one of them", "XOR"), ("they are different", "XOR"))
           + "<p>If the story says only \u201cor\u201d, use OR.</p><p>To fill in the tables, ask one question for each gate, row by row:</p>" + OR_XOR,
  "terms": terms("Exclusive"),
  "steps": ["Find the word \u201cor\u201d in the story.", "Ask: is it fine when both are 1?", "Yes: use OR. No: use XOR.", "Write the gate word between the two inputs."],
  "images": [im("tea-or-coffee", "drinks"), im("or-and-xor-tables", "or-xor")],
  "example": {"title": "a story with \u201cnot both\u201d", "intro": "<p><strong>Question:</strong> A toy moves when lever L or lever R is pulled, but not both. Write the expression.</p>", "circuit": live("L XOR R"),
              "explain": ["L = 1 when lever L is pulled. R = 1 when lever R is pulled.", "\u201cBut not both\u201d means XOR.", "So the answer is <strong>X = L XOR R</strong>."]},
  "mistakes": [{"wrong": "\u201cor both\u201d means XOR", "why": "XOR gives 0 when both inputs are 1.", "right": "\u201cor both\u201d means OR"},
               {"wrong": "Test only rows 01 and 10", "why": "OR and XOR are the same there. Only row 11 shows the difference.", "right": "Always test row 11"}],
  "remember": REM2[5],
  "practice": [
    write_in("Easy", "Or both", "A door bell rings when button B or button F is pressed, or both. Write the expression.", "B OR F", "\u201cOr both\u201d means OR."),
    fill_in("Medium", "One, but not both", "You win a point when you or your friend is right, but not both. F = 1 when your friend is right. Y = 1 when you are right. X = F XOR Y. Fill in the table.", "F XOR Y", "Rows 01 and 10 give 1. Row 11 gives 0, because both are right."),
    board("Challenge", "One wrong row", "This circuit must do X = A XOR B. Only one row is wrong. Find it and fix the circuit.", "A XOR B", "Row 11 was wrong. OR gives 1 there, but XOR gives 0.", start="A OR B")]},
 {"id": "six-gates", "lesson": "name-the-gate", "title": "Name all six gates",
  "intro": "<p>You can name a gate from its <strong>symbol</strong>, its <strong>truth table</strong> or a <strong>description</strong>. In an exam, the symbols have no names on them.</p>"
           + table_html(("Gate", "Symbol", "Rule", "Column X"), ("AND", "Flat back", "1 only when both inputs are 1", "0001"), ("OR", "Curved back", "1 when one input is 1, or both are", "0111"), ("NAND", "Flat back, circle", "0 only when both inputs are 1", "1110"),
                        ("NOR", "Curved back, circle", "1 only when both inputs are 0", "1000"), ("XOR", "Curved back, extra line", "1 only when the inputs are different", "0110"), ("NOT", "Triangle, circle", "The opposite of its one input", "10"))
           + "<p>Column X is read from top to bottom, for the rows 00, 01, 10, 11.</p><p>To name a hidden gate with two inputs, three tests are enough: 00, 01 and 11.</p>",
  "steps": ["For a symbol, look at the back first: flat, curved, extra line or triangle.", "Then look for a small circle at the output.", "For a table, look at row 00. A 1 there means NAND or NOR.", "Then look at rows 01 and 11 to choose the gate."],
  "images": [im("six-gate-symbols", "six"), im("name-a-symbol", "name-steps")],
  "example": {"title": "name the gate from its table", "intro": "<p><strong>Question:</strong> Which gate has this truth table?</p>", "circuit": only_table("A NAND B"),
              "explain": ["Row 00 gives 1. So the gate is NAND or NOR.", "Row 01 gives 1. NOR gives 0 there.", "So the gate is <strong>NAND</strong>."]},
  "mistakes": [{"wrong": "Curved back and circle = NAND", "why": "NAND has a flat back, like AND.", "right": "Curved back and circle = NOR"},
               {"wrong": "The extra line is an input", "why": "It is part of the XOR symbol.", "right": "Extra line = XOR"}],
  "remember": REM2[6] + REM2[7],
  "practice": [
    fill_in("Easy", "Read the symbol", "Look at the symbol. Fill in its truth table.", "A NOR B", "A curved back and a small circle mean NOR.", circuit=plain("A NOR B", unnamed=True)),
    write_in("Medium", "From symbol to expression", "Write the expression for this circuit.", "M XOR T", "The extra curved line means XOR.", circuit=plain("M XOR T", unnamed=True)),
    board("Challenge", "From table to circuit", "Build a circuit with this truth table. Use one gate.", "A NAND B", "Column X is 1, 1, 1, 0. This is NAND.", circuit=only_table("A NAND B"))]},
]

if __name__ == "__main__":
    save_notes2(1, "Six Gates, One at a Time: Notes", "Detailed notes on the six logic gates AND, OR, NOT, NAND, NOR and XOR, with symbols, expressions, truth tables, worked examples and practice tasks.", CONCEPTS)
