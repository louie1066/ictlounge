"""Builds content/logic-course/notes-1.json (Logic Gates Basic, Section 1 notes: the same theory in full, for revision and printing).
Key word cards, alt text and Remember points come from make_logic_section1.py. Run: python3 scripts/make_logic_notes1.py
Later sections: from make_logic_notes1 import terms, im, board, fill_in, save_notes."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_logic_section1 import T, ALT, REM, LC, live, plain, only_table, build   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], "say": T[n]["say"], "eg": T[n]["eg"], **({"mark": T[n]["mark"]} if "mark" in T[n] else {})} for n in names]


def im(name, key):
    return {"src": f"logic-course/{name}.svg", "alt": ALT[key]}


def points(*explain):
    return '<ul class="pc-points">' + "".join(f"<li>{e}</li>" for e in explain) + "</ul>"


def board(level, title, text, answer, *explain, **more):
    """A circuit to build on the notes page. The solution is the circuit as an exam drawing, with its truth table."""
    b = build("", "", answer, "", **{k: v for k, v in more.items() if k in ("gates", "start", "most", "order", "outputs", "steps")}, **({"work": more["work"]} if more.get("outputs") and more.get("work") else {}))
    start = {"logic": b["logic"], "checks": b["checks"]}
    if more.get("circuit"):
        start["circuit"] = more["circuit"]
    return {"level": level, "title": title, "task": f"<p>{text}</p>", "starter": start, "solution": plain(answer, table=True, **{k: more[k] for k in ("outputs", "work") if more.get(k)}), "explain": points(*explain)}


def fill_in(level, title, text, expr, *explain, **more):
    work = {k: more[k] for k in ("outputs", "work") if more.get(k)}
    start = {"table": {"expr": expr, **work}}
    if more.get("circuit"):
        start["circuit"] = more["circuit"]
    return {"level": level, "title": title, "task": f"<p>{text}</p>", "starter": start, "solution": only_table(expr, **work), "explain": points(*explain)}


def write_in(level, title, text, expr, *explain, **more):
    """An expression to write (Section 3 on). The solution is the circuit with its truth table."""
    start, out = {"write": {"expr": expr, **({"output": more["output"]} if more.get("output") else {})}}, more.get("output", "X")   # output: "C" for lamp C
    if more.get("circuit"):
        start["circuit"] = more["circuit"]
    return {"level": level, "title": title, "task": f"<p>{text}</p>", "starter": start, "solution": plain(expr, table=True, **({"outputs": [out]} if out != "X" else {}), **({"work": more["work"]} if more.get("work") else {})), "explain": points(f"{out} = {expr}", *explain)}


def table_html(heads, *rows):
    return ('<div class="table-wrap"><table class="lesson-table"><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in heads) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


def save_notes(number, title, summary, concepts, folder=LC):
    (folder / f"notes-{number}.json").write_text(json.dumps({"title": title, "summary": summary, "concepts": concepts}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"notes {number}: {len(concepts)} parts, {sum(len(c['practice']) for c in concepts)} practice tasks")


CONCEPTS = [
 {"id": "inputs-and-outputs", "lesson": "on-and-off", "title": "1, 0, inputs and outputs",
  "intro": "<p>A computer works with two values only. We write <strong>1</strong> for on and <strong>0</strong> for off. A signal is a 1 or a 0 that moves along a wire.</p>"
           "<p>An <strong>input</strong> goes into a circuit. An <strong>output</strong> comes out. We name inputs A, B and C, and we name the output X.</p>",
  "terms": terms("Input", "Output", "Logic gate"),
  "steps": ["Find the thing you change. This is the input.", "Find the thing that happens. This is the output.", "Give each one a letter.", "Write what 1 means and what 0 means for each letter."],
  "images": [im("switch-on-off", "on-off"), im("input-circuit-output", "in-out"), im("logic-gate-steps", "gate-box")],
  "example": {"title": "a switch and a lamp", "intro": "<p>Tap A. The wire carries the signal to X.</p>", "circuit": live("A", table=False),
              "explain": ["A is the input, because you change it.", "X is the output, because it shows what happens.", "When A is 1, the wire carries a 1, so X is 1."]},
  "mistakes": [{"wrong": "The bell is the input", "why": "The bell is what happens. You press the button, so the button is the input.", "right": "The bell is the output"},
               {"wrong": "X = 2", "why": "A signal is only 1 or 0.", "right": "X = 1"}],
  "remember": REM[1],
  "practice": [
    board("Easy", "One wire", "Join switch A to lamp X. Then tap A to test it.", "A", "One wire is enough. It passes the signal on.", gates=()),
    fill_in("Medium", "The wire's table", "A wire joins A to X. Fill in the table.", "A", "A wire does not change the signal. X is always the same as A."),
    board("Challenge", "Other letters", "The input can have any letter. Join door switch D to lamp X.", "D", "The letter is only a name. It helps you remember what the input is.", gates=())]},
 {"id": "not-gate", "lesson": "the-not-gate", "title": "The NOT gate",
  "intro": "<p>A <strong>NOT gate</strong> gives the opposite of its input. It changes 0 to 1 and 1 to 0. It is the only gate with one input.</p>"
           "<p>The <strong>logic expression</strong> is X = NOT A. X is the output, = means \u201cis\u201d, NOT is the gate and A is the input. Say: \u201cX is NOT A\u201d.</p>"
           "<p>The <strong>truth table</strong> has two rows, because A can be 0 or 1. Row 1 says: when A is 0, X is 1. Row 2 says: when A is 1, X is 0.</p><p>The symbol is a triangle with a small circle. The circle means \u201cthe opposite\u201d.</p>",
  "terms": terms("NOT gate", "Logic expression", "Truth table"),
  "circuit": plain("NOT A", table=True),
  "steps": ["Read the input.", "Change it to the opposite.", "Write the answer in column X."],
  "images": [im("not-fridge", "not-story"), im("not-gate-symbol", "not-symbol"), im("truth-table-parts", "table-parts")],
  "example": {"title": "find X when A = 1", "intro": "<p><strong>Question:</strong> X = NOT A. A is 1. What is X?</p>", "circuit": live("NOT A"),
              "explain": ["A is 1.", "NOT gives the opposite.", "The opposite of 1 is 0, so <strong>X = 0</strong>. Tap A to check it."]},
  "mistakes": [{"wrong": "NOT 0 = 0", "why": "NOT never keeps the input the same.", "right": "NOT 0 = 1"},
               {"wrong": "X = A NOT B", "why": "NOT has only one input, and it goes before the letter.", "right": "X = NOT A"},
               {"wrong": "A triangle with no circle", "why": "The small circle is part of the symbol. Without it, the drawing does not mean NOT.", "right": "A triangle with a small circle"}],
  "remember": REM[2],
  "practice": [
    fill_in("Easy", "The NOT table", "Fill in the truth table for X = NOT A.", "NOT A", "X is always the opposite of A."),
    board("Medium", "The quiet light", "A light is on when a room is <strong>not</strong> noisy. N = 1 when it is noisy. Build the circuit.", "NOT N", "The light is the opposite of N, so use NOT."),
    board("Challenge", "Three NOT gates", "This circuit has three NOT gates. It does the same job as one. Make it with only one NOT gate.", "NOT A",
          "Two NOT gates turn the signal back to how it was.", "So three NOT gates do the same as one.", start="NOT (NOT (NOT A))")]},
 {"id": "and-gate", "lesson": "the-and-gate", "title": "The AND gate",
  "intro": "<p>An <strong>AND gate</strong> gives 1 only when both inputs are 1. If one input is 0, the output is 0.</p>"
           "<p>The logic expression is X = A AND B. The gate word goes between the two inputs.</p><p>The truth table has four rows. Only the last row gives 1. It says: when A is 1 and B is 1, X is 1.</p><p>The symbol has a flat back and a round front.</p>",
  "terms": terms("AND gate"),
  "circuit": plain("A AND B", table=True),
  "steps": ["Write the inputs in order: 00, 01, 10, 11.", "Look at one row at a time.", "Ask: are both inputs 1?", "Write 1 for yes and 0 for no."],
  "images": [im("and-microwave", "and-story"), im("four-rows", "four-rows")],
  "example": {"title": "find X when A = 0 and B = 1", "intro": "<p><strong>Question:</strong> X = A AND B. A is 0 and B is 1. What is X?</p>", "circuit": live("A AND B"),
              "explain": ["A is 0 and B is 1.", "AND needs both inputs to be 1.", "A is not 1, so <strong>X = 0</strong>. Tap the switches to check it."]},
  "mistakes": [{"wrong": "1 AND 0 = 1", "why": "One input is not enough. Both must be 1.", "right": "1 AND 0 = 0"},
               {"wrong": "Rows: 00, 01, 11", "why": "Row 10 is missing. Two inputs always make 4 rows.", "right": "Rows: 00, 01, 10, 11"}],
  "remember": REM[3],
  "practice": [
    fill_in("Easy", "The AND table", "Fill in the truth table for X = A AND B.", "A AND B", "Only row 11 gives 1."),
    board("Medium", "The bike light", "A bike light is on when it is dark <strong>and</strong> the bike moves. D = 1 when it is dark. M = 1 when the bike moves. Build the circuit.", "D AND M", "Both must be true, so use AND."),
    board("Challenge", "Take one gate away", "This circuit must do X = A AND B. Every row is wrong. Fix it and use only one gate.", "A AND B",
          "The NOT gate changed every output to the opposite.", "Delete it and join the AND gate to X.", start="NOT (A AND B)")]},
 {"id": "or-gate", "lesson": "the-or-gate", "title": "The OR gate",
  "intro": "<p>An <strong>OR gate</strong> gives 1 when one input is 1, or both are. It gives 0 only when both inputs are 0.</p>"
           "<p>The logic expression is X = A OR B. It means that X is 1 when A is 1, when B is 1, or both.</p><p>The truth table has four rows. Only the first row gives 0. It says: when A is 0 and B is 0, X is 0.</p><p>The symbol has a curved back and a pointed front.</p>",
  "terms": terms("OR gate"),
  "circuit": plain("A OR B", table=True),
  "steps": ["Write the inputs in order: 00, 01, 10, 11.", "Look at one row at a time.", "Ask: is there a 1 in this row?", "Write 1 for yes and 0 for no."],
  "images": [im("or-doorbell", "or-story"), im("and-or-tables", "and-or")],
  "example": {"title": "find X when A = 1 and B = 1", "intro": "<p><strong>Question:</strong> X = A OR B. A is 1 and B is 1. What is X?</p>", "circuit": live("A OR B"),
              "explain": ["A is 1 and B is 1.", "OR gives 1 when one input is 1, or both are.", "Both are 1, so <strong>X = 1</strong>. Tap the switches to check it."]},
  "mistakes": [{"wrong": "1 OR 1 = 0", "why": "OR also gives 1 when both inputs are 1.", "right": "1 OR 1 = 1"},
               {"wrong": "1 OR 1 = 2", "why": "OR does not add numbers. The output is only 1 or 0.", "right": "1 OR 1 = 1"}],
  "remember": REM[4],
  "practice": [
    fill_in("Easy", "The OR table", "Fill in the truth table for X = A OR B.", "A OR B", "Every row with a 1 in it gives 1."),
    board("Medium", "The phone", "A phone buzzes when there is a call <strong>or</strong> a message. C = 1 for a call. M = 1 for a message. Build the circuit.", "C OR M", "One of them is enough, so use OR."),
    board("Challenge", "The wrong gate", "This circuit must do X = A OR B. Test it, find the mistake and fix it.", "A OR B", "The gate was AND. Rows 01 and 10 were wrong.", start="A AND B")]},
 {"id": "logic-expressions", "lesson": "write-a-logic-expression", "title": "Logic expressions",
  "intro": "<p>A <strong>logic expression</strong> says what a circuit does in one short line. For example: X = A AND B.</p>"
           + table_html(("Part", "Name", "What it tells you"), ("X", "Output", "The answer. It comes first."), ("=", "Equals", "Say \u201cis\u201d. The rule for X comes next."), ("A, B", "Inputs", "Letters. Each one stands for 1 or 0."), ("AND", "Gate", "The rule, in capital letters."))
           + "<p>AND and OR go between two inputs. NOT goes in front of one input.</p><p>To use an expression, put 1 or 0 in place of each letter. When A is 1 and B is 0, X = 1 AND 0. So X = 0.</p>",
  "steps": ["Write the output and an equals sign: X =", "Write the first input: X = A", "Write the gate word: X = A AND", "Write the second input: X = A AND B", "For NOT, write the gate word first, then the input: X = NOT A"],
  "images": [im("three-ways", "three-ways"), im("expression-parts-not", "parts-not"), im("expression-parts-and", "parts-and")],
  "example": {"title": "write an expression from a circuit", "intro": "<p><strong>Question:</strong> Write the expression for this circuit.</p>", "circuit": plain("D AND M", unnamed=True),
              "explain": ["The output is X, so write X =", "A flat back and a round front mean AND.", "The inputs are D and M. The gate word goes between them.", "So the answer is <strong>X = D AND M</strong>."]},
  "mistakes": [{"wrong": "X = AND A B", "why": "AND goes between its two inputs.", "right": "X = A AND B"}, {"wrong": "X = A NOT", "why": "NOT goes in front of its input.", "right": "X = NOT A"},
               {"wrong": "X = A B", "why": "There is no gate, so there is no rule.", "right": "X = A OR B"}],
  "remember": REM[15],
  "practice": [
    write_in("Easy", "Read the symbol", "Write the expression for this circuit.", "A OR B", "The curved back and the pointed front mean OR.", circuit=plain("A OR B", unnamed=True)),
    write_in("Medium", "The gym door", "A gym door opens when a card is right <strong>and</strong> the gym is open. C = 1 when the card is right. G = 1 when the gym is open. Write the expression.", "C AND G", "The word \u201cand\u201d is the gate. It goes between C and G."),
    board("Challenge", "From expression to circuit", "Read X = N OR W. Build its circuit.", "N OR W", "The gate word is OR. Its inputs are N and W.")]},
 {"id": "truth-tables", "lesson": "read-and-write-truth-tables", "title": "Truth tables",
  "intro": "<p>A <strong>truth table</strong> tests a circuit with every possible input. The inputs are on the left. The output X is on the right. Each row is one test.</p>"
           "<p><strong>To read a row</strong>, start with \u201cwhen\u201d and end with X. The row 1, 0, 1 says: when A is 1 and B is 0, X is 1.</p>"
           "<p><strong>To find one answer</strong>, look at the input columns first. Find the row with your inputs. Then look across to column X.</p>"
           "<p><strong>To write a table</strong>, use the steps below.</p>",
  "terms": terms("Row", "Column"),
  "steps": ["Count the inputs. One input makes 2 rows. Two inputs make 4 rows.", "Write the headings. Inputs first, then X.", "Fill in column A: 0, 0, 1, 1.", "Fill in column B: 0, 1, 0, 1.", "Work out X, one row at a time. Put the inputs into the expression."],
  "images": [im("truth-table-map", "table-map"), im("write-a-table-not", "write-not"), im("write-a-table-and", "write-and")],
  "example": {"title": "write the table for X = A OR B", "intro": "<p><strong>Question:</strong> Write the truth table for X = A OR B.</p>", "circuit": only_table("A OR B"),
              "explain": ["There are two inputs, so there are 4 rows: 00, 01, 10, 11.", "Row 1 is 0 OR 0. There is no 1, so X = 0.", "Row 2 is 0 OR 1. There is a 1, so X = 1.", "Row 3 is 1 OR 0. There is a 1, so X = 1.", "Row 4 is 1 OR 1. There is a 1, so X = 1."]},
  "mistakes": [{"wrong": "Rows: 00, 01, 11", "why": "Row 10 is missing. Two inputs always make 4 rows.", "right": "Rows: 00, 01, 10, 11"},
               {"wrong": "Headings: X, A, B", "why": "The output goes last, on the right.", "right": "Headings: A, B, X"}],
  "remember": REM[16],
  "practice": [
    fill_in("Easy", "One input", "Write column X for X = NOT S.", "NOT S", "There is one input, so there are 2 rows.", "X is the opposite of S."),
    fill_in("Medium", "Two inputs", "Write column X for X = H OR L. Work out one row at a time.", "H OR L", "Only the first row has no 1 in it. So only the first row gives 0."),
    board("Challenge", "Read the table", "Read this truth table. Build a circuit that gives the same output.", "A AND B", "X is 1 in only one row. It says: when A is 1 and B is 1, X is 1.", circuit=only_table("A AND B"))]},
 {"id": "choose-the-gate", "lesson": "which-gate-is-it", "title": "Choose the right gate",
  "intro": "<p>You can recognise a gate in three ways: from its <strong>symbol</strong>, from its <strong>truth table</strong>, or from a <strong>story</strong>.</p>"
           "<p>In a story, look for the words \u201cand\u201d, \u201cor\u201d and \u201cnot\u201d.</p>",
  "terms": terms("Symbol"),
  "steps": ["For a symbol, look at the back first: flat is AND, curved is OR, and a triangle is NOT.", "For a table, count the inputs. One input means NOT.", "Then read column X: 0, 0, 0, 1 is AND, and 0, 1, 1, 1 is OR.",
            "For a story, underline the key word. Then write what 1 means for each input."],
  "images": [im("three-symbols", "symbols"), im("story-to-circuit", "read-story")],
  "example": {"title": "a story", "intro": "<p><strong>Question:</strong> A tap runs when a hand is near or the lever is pushed. H = 1 when a hand is near. L = 1 when the lever is pushed. Draw the circuit.</p>", "circuit": live("H OR L"),
              "explain": ["The key word is \u201cor\u201d.", "The inputs are H and L. The output is X, the tap.", "\u201cOr\u201d means the OR gate, so <strong>X = H OR L</strong>."]},
  "mistakes": [{"wrong": "Flat back = OR", "why": "OR has a curved back. A flat back is AND.", "right": "Flat back = AND"},
               {"wrong": "\u201cnot closed\u201d: X = C", "why": "C = 1 means closed. The word \u201cnot\u201d needs a NOT gate.", "right": "\u201cnot closed\u201d: X = NOT C"}],
  "remember": REM[5],
  "practice": [
    fill_in("Easy", "Read the symbol", "Look at the symbol. Fill in its truth table.", "A AND B", "A flat back means AND.", circuit=plain("A AND B", unnamed=True)),
    board("Medium", "From table to circuit", "Build a circuit with this truth table. Use one gate.", "A OR B", "Column X is 0, 1, 1, 1. This is OR.", circuit=only_table("A OR B")),
    board("Challenge", "A safe machine", "A machine runs when the cover is down <strong>and</strong> the key is turned. C = 1 when the cover is down. K = 1 when the key is turned. Build the circuit.", "C AND K", "Both must be true, so use AND.")]},
]

if __name__ == "__main__":
    save_notes(1, "One Gate at a Time: Notes", "Detailed notes on inputs and outputs, and on the NOT, AND and OR gates, with symbols, truth tables, worked examples and practice tasks.", CONCEPTS)
