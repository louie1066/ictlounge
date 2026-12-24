"""Makes the printable worksheet and answers for a section of the Logic Gates courses (files/logic-course/section-N-worksheet.pdf and -answers.pdf, A4),
printed by Chrome with Playwright. Run: python3 scripts/make_logic_worksheets.py, or add a course folder (logic-course-2) to make only that course. The same list also makes the online
worksheet (content/logic-course/worksheet-N.json, shown on the notes page by js/logic-course.js), so all three always match."""
import json
import re
import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from playwright.sync_api import sync_playwright   # noqa: E402
from make_logic_diagrams import circuit, gate, split_circuit, tt, text   # noqa: E402
from make_logic_section1 import LC   # noqa: E402

FILES = Path(__file__).resolve().parent.parent / "files"
INK = "#111827"


ORDER = {"(NOT M) AND (B OR (NOT D))": ["M", "B", "D"], "((A AND B) OR C) AND (NOT A)": ["C", "B", "A"], "(S AND L) OR ((NOT L) AND B)": ["S", "L", "B"]}   # where the letters sit, so that wires do not cross


def pic(parts, w, h, scale=1.0):
    return f'<svg viewBox="0 0 {w} {h}" width="{w * scale:.0f}" height="{h * scale:.0f}" font-family="Arial, Helvetica, sans-serif">{"".join(p for p in parts if p)}</svg>'


def symbol(kind, name=False, a="", b="", x="", scale=1.0):
    g, ox, ys = gate(kind, 34, 50, 1.7, name=name, sw=2.5, ink=INK)
    labels = [text(20, y + 7, s, size=20, bold=True) for s, y in zip((a, b), ys)] + [text(ox + 16, 57, x, size=20, bold=True)]
    return pic(g + labels, 210, 100, scale)


def table(expr, done, work=(), outs=("X",)):
    ins = len(set(re.findall(r"\b[A-Z]\b", expr if isinstance(expr, str) else " ".join(expr))))
    n, rows, cw, rh = ins + len(work) + len(outs), 2 ** ins, *((30, 23) if len(work) > 2 else (35, 26) if len(work) > 1 else (40, 26) if work else (46, 31))
    grey = {"#bfdbfe": "#e5e7eb", "#dbeafe": "#ffffff", "#e2e8f0": "#e5e7eb", "#ddd6fe": "#e5e7eb", "#ede9fe": "#ffffff"}
    return pic([re.sub("#bfdbfe|#dbeafe|#e2e8f0|#ddd6fe|#ede9fe", lambda m: grey[m.group()], p) for p in tt(expr, 2, 2, cw=cw, rh=rh, size=18, blank=not done, work=work, outs=outs)], cw * n + 4, rh * (rows + 1) + 4)


def drawing(expr, w=212, h=100):
    """A circuit of two or more gates as an exam drawing (Section 2 on)."""
    if len(re.findall("AND|OR|NOT", expr)) > 3 or len(re.findall(r"\b[A-Z]\b", expr)) > len(set(re.findall(r"\b[A-Z]\b", expr))):   # one input goes to many gates (Section 4)
        parts, right, _, low, _, _ = split_circuit(expr, -14, 10, 0.75, sw=2.4, size=22, name=False, ink=INK, ins=ORDER.get(expr))
        return f'<svg viewBox="0 0 {right + 4:.0f} {low + 10:.0f}" width="{w}" height="{h}" font-family="Arial, Helvetica, sans-serif">{"".join(parts)}</svg>'
    n, nots = len(re.findall(r"\b[A-Z]\b", expr)), expr.count("NOT")
    parts, right, _ = circuit(expr, 12, 16 if n == 3 else 24 if nots == 2 else 30, 0.85 if n == 3 and nots else 0.95, row=32 if n == 3 and nots else 28 if n == 3 else 46 if nots == 2 else 36, gap=16, sw=2, size=17, ink=INK)
    k = max(right + 6, w)
    return f'<svg viewBox="0 0 {k:.0f} {h}" width="{w}" height="{h * w / k:.0f}" font-family="Arial, Helvetica, sans-serif">{"".join(parts)}</svg>'


def line(answer, done, width="100%"):
    return f'<span class="line" style="width:{width}">{escape(answer) if done else "&nbsp;"}</span>'


# The questions of each worksheet. The PDF files and the online worksheet on the notes page (content/logic-course/worksheet-N.json) both use this list.
# A table with "outputs" ["C", "S"] has a list of expressions (Advanced Section 4). In "words" and "mistake" the right answer comes first in the options.
SHEETS = {1: {
    "names": ["OR", "NOT", "AND"],
    "outputs": [["NOT 1", 0], ["1 AND 0", 0], ["0 OR 1", 1], ["1 AND 1", 1], ["0 OR 0", 0], ["1 OR 1", 1]],
    "tables": ["NOT A", "A AND B", "A OR B"],
    "words": [["A signal that goes into a circuit is the", ".", ["input", "output", "lamp"]],
              ["A table that lists every possible input is a", ".", ["truth table", "symbol", "logic gate"]],
              ["X = NOT A is a logic", ".", ["expression", "symbol", "table"]],
              ["A truth table with two inputs has", "rows.", ["4", "2", "3"]]],
    "stories": [["A gate opens when a car is near and the ticket is paid.", ["C = 1 when a car is near.", "T = 1 when the ticket is paid."], "C AND T"],
                ["A tent light is on when the sun is not up.", ["S = 1 when the sun is up."], "NOT S"],
                ["A bus stops when someone rings the bell or someone waits at the stop.", ["B = 1 when the bell rings.", "W = 1 when someone waits."], "B OR W"]],
    "mistake": {"text": "Sam writes: \u201c1 OR 1 = 0, because OR means one or the other, but not both.\u201d What is wrong?",
                "options": ["OR also gives 1 when both inputs are 1. So 1 OR 1 = 1.", "OR adds the inputs. So 1 OR 1 = 2.", "OR needs both inputs to be 0. So 0 OR 0 = 1.", "Nothing is wrong. 1 OR 1 = 0."]}},
          2: {
    "match": [["(NOT A) AND B", "NOT (A AND B)", "A AND (NOT B)"], ["NOT (A OR B)", "(NOT A) OR B", "A OR (NOT B)"], ["A AND (B OR C)", "(A AND B) OR C", "(A OR B) AND C"]],
    "outputs": [["NOT (1 AND 0)", 1], ["(NOT 1) AND 1", 0], ["NOT (0 OR 0)", 1], ["0 OR (NOT 1)", 0], ["(1 AND 0) OR 1", 1], ["0 AND (1 OR 1)", 0]],
    "tables": [{"expr": "NOT (A OR B)", "work": ["A OR B"]}, {"expr": "A AND (NOT B)", "work": ["NOT B"]}, {"expr": "(A AND B) OR C", "work": ["A AND B"]}],
    "words": [["The output of a gate in the middle goes in a", "column.", ["working", "input", "final"]],
              ["The part of an expression to work out first is in", ".", ["brackets", "column X", "the last row"]],
              ["A truth table with three inputs has", "rows.", ["8", "4", "6"]],
              ["In binary order, the row after 011 is", ".", ["100", "101", "010"]]],
    "stories": [["A phone screen is on when the phone is not locked and someone holds it.", ["H = 1 when someone holds it.", "L = 1 when it is locked."], "H AND (NOT L)"],
                ["A freezer beeps when the lid and the drawer are not both closed.", ["D = 1 when the drawer is closed.", "L = 1 when the lid is closed."], "NOT (D AND L)"],
                ["A school gate opens with a card or a code, but only on a school day.", ["C = 1 when the card is right.", "N = 1 when the code number is right.", "S = 1 when it is a school day."], "(C OR N) AND S"]],
    "mistake": {"text": "Mia writes: \u201c(A AND B) OR C and A AND (B OR C) are the same, because they use the same gates.\u201d What is wrong?",
                "options": ["The brackets change the order. When only C is 1, the first gives 1 and the second gives 0.", "The brackets change the letters. The second circuit does not use A.",
                            "The gates are different. The second circuit has two OR gates.", "Nothing is wrong. They give the same output in every row."]}},
          3: {
    "write": ["(A OR B) AND (NOT C)", "(NOT A) OR (NOT B)", "(A AND B) OR (NOT C)"],
    "outputs": [["(1 OR 0) AND (NOT 0)", 1], ["(1 AND 0) OR (NOT 1)", 0], ["(NOT 0) AND (NOT 0)", 1], ["(NOT 1) OR (NOT 0)", 1], ["(1 AND 1) AND (NOT 1)", 0], ["(NOT 0) AND (0 OR 0)", 0]],
    "tables": [{"expr": "(NOT A) AND (NOT B)", "work": ["NOT A", "NOT B"]}, {"expr": "(A AND B) OR (NOT C)", "work": ["A AND B", "NOT C"]}, {"expr": "(NOT A) AND (B OR C)", "work": ["NOT A", "B OR C"]}],
    "words": [["The gate that gives X is the", "gate.", ["last", "first", "NOT"]],
              ["A circuit with three gates needs", "working columns.", ["2", "1", "8"]],
              ["The output that a circuit should give is the", "output.", ["expected", "working", "wrong"]],
              ["The words \u201cbut only if\u201d can mean", ".", ["AND", "OR", "NOT"]]],
    "stories": [["A shop door opens when the shop is open and someone is near. But it does not open when the door is locked.", ["L = 1 when the door is locked.", "N = 1 when someone is near.", "S = 1 when the shop is open."], "(S AND N) AND (NOT L)"],
                ["A fish tank alarm is on when the heater or the light is broken. It is also on when the pump is not working.", ["G = 1 when the light is broken.", "H = 1 when the heater is broken.", "W = 1 when the pump works."], "(H OR G) OR (NOT W)"],
                ["A \u201cFree\u201d sign is on when there is no car in the space and no cone in the space.", ["C = 1 when a car is in the space.", "N = 1 when a cone is in the space."], "(NOT C) AND (NOT N)"]],
    "mistake": {"text": "Leo tests a circuit with 8 rows. He writes: \u201cSeven rows are right and one row is wrong. So my circuit is correct.\u201d What is wrong?",
                "options": ["Every row must be right. One wrong row means that the circuit has a mistake.", "He needs only four rows, because the circuit has three inputs.",
                            "He must change the expected output in the wrong row.", "Nothing is wrong. Most of the rows are right."]}},
          4: {
    "write": ["(A OR B) AND (NOT (A AND B))", "(A AND B) OR (B AND C)", "((A AND B) OR C) AND (NOT A)"],
    "outputs": [["(1 OR 0) AND (NOT (1 AND 0))", 1], ["(1 OR 1) AND (NOT (1 AND 1))", 0], ["((0 OR 1) AND 1) OR (NOT 1)", 1], ["(0 AND (NOT 1)) OR (1 AND 0)", 0], ["(NOT 1) AND (1 OR (NOT 0))", 0], ["((0 AND 1) OR 1) AND (NOT 0)", 1]],
    "tables": [{"expr": "(A AND B) OR (NOT (A OR B))", "work": ["A AND B", "A OR B", "NOT (A OR B)"]}, {"expr": "(A AND B) OR (B AND C)", "work": ["A AND B", "B AND C"]}, {"expr": "((A AND B) OR C) AND (NOT A)", "work": ["A AND B", "(A AND B) OR C", "NOT A"]}],
    "words": [["A dot where one wire splits is a", ".", ["junction", "lamp", "gate"]],
              ["A small circuit inside a bigger circuit is a", ".", ["sub-circuit", "truth table", "symbol"]],
              ["Circuits that give the same output in every row are", ".", ["equivalent", "broken", "opposite"]],
              ["Two of three votes is a", ".", ["majority", "junction", "column"]]],
    "stories": [["A night light turns on when the main light is not on, and the baby cries or the door is not closed.", ["B = 1 when the baby cries.", "D = 1 when the door is closed.", "M = 1 when the main light is on."], "(NOT M) AND (B OR (NOT D))"],
                ["Two friends play \u201cdo not laugh\u201d. There is a winner when one of them laughs, but not both.", ["J = 1 when Jo laughs.", "K = 1 when Kai laughs."], "(J OR K) AND (NOT (J AND K))"],
                ["A toy machine works with a coin and a red token, or with a coin and a green token. Can you do it with only two gates?", ["C = 1 when there is a coin.", "G = 1 when there is a green token.", "R = 1 when there is a red token."], "C AND (G OR R)"]],
    "mistake": {"text": "Zara has two circuits. She writes: \u201cThey have different gates, so they cannot be equivalent.\u201d What is wrong?",
                "options": ["Different gates can give the same output. She must compare every row of the two truth tables.", "Equivalent circuits must have the same number of gates. She must count them.",
                            "Only circuits with a NOT gate can be equivalent. She must add one.", "Nothing is wrong. Different gates always give different outputs."]}}}


# Logic Gates Advanced. "gates": all six, for the answers to choose from and the buttons on the boards
SHEETS2 = {1: {
    "gates": ["AND", "OR", "NOT", "NAND", "NOR", "XOR"],
    "names": ["XOR", "NAND", "NOR"],
    "outputs": [["1 NAND 0", 1], ["0 NOR 1", 0], ["1 XOR 1", 0], ["0 NOR 0", 1], ["1 NAND 1", 0], ["0 XOR 1", 1]],
    "tables": ["A NAND B", "A NOR B", "A XOR B"],
    "words": [["To change a signal to its opposite is to", "it.", ["invert", "join", "test"]],
              ["A small circle on a symbol is at the", ".", ["output", "input", "back"]],
              ["OR and XOR are different in only one row:", ".", ["11", "00", "01"]],
              ["An extra curved line at the back means", ".", ["XOR", "NOR", "NAND"]]],
    "stories": [["A \u201cBring a jacket\u201d light is on unless it is both warm and dry.", ["D = 1 when it is dry.", "W = 1 when it is warm."], "D NAND W"],
                ["A robot cleaner starts only when there is no person and no pet in the room.", ["H = 1 when a person is there.", "P = 1 when a pet is there."], "H NOR P"],
                ["A quiz light comes on when the red team or the blue team presses, but not both.", ["B = 1 when the blue team presses.", "R = 1 when the red team presses."], "B XOR R"]],
    "mistake": {"text": "Ben writes: \u201cNAND and NOR both have a small circle. So they have the same truth table.\u201d What is wrong?",
                "options": ["The circle inverts two different gates. NAND inverts AND, and NOR inverts OR.", "Only NAND has a small circle. NOR has an extra curved line.",
                            "The circle inverts the inputs. So both gates give 0 in every row.", "Nothing is wrong. NAND and NOR give the same output in every row."]}},
           2: {
    "gates": ["AND", "OR", "NOT", "NAND", "NOR", "XOR"],
    "match": [["(NOT A) NAND B", "NOT (A NAND B)", "A NAND (NOT B)"], ["(A XOR B) NAND C", "A XOR (B NAND C)", "(A NAND B) XOR C"], ["A NOR (B AND C)", "(A NOR B) AND C", "A AND (B NOR C)"]],
    "outputs": [["NOT (1 NAND 1)", 1], ["(NOT 0) NAND 1", 0], ["(0 NOR 0) XOR 1", 0], ["(1 XOR 0) NAND 0", 1], ["(1 AND 0) NOR 0", 1], ["1 NAND (1 NAND 0)", 0]],
    "tables": [{"expr": "(NOT A) NOR B", "work": ["NOT A"]}, {"expr": "(A XOR B) NOR C", "work": ["A XOR B"]}, {"expr": "(A OR B) NAND C", "work": ["A OR B"]}],
    "words": [["NOT after NAND gives the same output as", ".", ["AND", "OR", "NOR"]],
              ["XOR with 1 will", "a signal.", ["invert", "keep", "remove"]],
              ["The gate outside the brackets is the", "gate.", ["last", "first", "NOT"]],
              ["Circuits with the same output in every row are", ".", ["equivalent", "exclusive", "inverted"]]],
    "stories": [["A \u201cPlease wait\u201d light is on unless the lift is here and the doors are not closed.", ["D = 1 when the doors are closed.", "L = 1 when the lift is here."], "(NOT D) NAND L"],
                ["A field is ready only when neither of these is true: it rains, or both teams are late.", ["A = 1 when team A is late.", "B = 1 when team B is late.", "R = 1 when it rains."], "(A AND B) NOR R"],
                ["Two switches change a stairs light. The light is on when they are different. A party button, B, makes the light do the opposite.", ["B = 1 when the party button is on.", "D = 1 when the downstairs switch is on.", "U = 1 when the upstairs switch is on."], "(D XOR U) XOR B"]],
    "mistake": {"text": "Ela writes: \u201cI can move the brackets in (A AND B) AND C, and nothing changes. So I can move them in (A NAND B) NAND C too.\u201d What is wrong?",
                "options": ["With NAND, moving the brackets changes the output in some rows. So the two circuits are not equivalent.", "You cannot move the brackets with AND. The output changes in every row.",
                            "NAND gates never need brackets. The order is always from left to right.", "Nothing is wrong. All gates work in the same way."]}},
           3: {
    "gates": ["AND", "OR", "NOT", "NAND", "NOR", "XOR"],
    "write": ["(A NOR B) OR (NOT C)", "(A NAND B) AND (NOT C)", "(A XOR B) NOR (A AND C)"],
    "outputs": [["(1 NAND 1) XOR (NOT 0)", 1], ["(0 NOR 1) OR (NOT 1)", 0], ["(1 XOR 0) NAND (NOT 0)", 0], ["(NOT 1) NOR (1 AND 0)", 1], ["((NOT 0) AND 1) OR (0 AND 1)", 1], ["(0 NOR 0) AND (1 XOR 1)", 0]],
    "tables": [{"expr": "(A OR B) XOR (NOT C)", "work": ["A OR B", "NOT C"]}, {"expr": "(A NAND B) NOR (NOT C)", "work": ["A NAND B", "NOT C"]}, {"expr": "(A NOR B) OR (A AND C)", "work": ["A NOR B", "A AND C"]}],
    "words": [["To draw every gate in the expression, and not simplify it, is to draw it", ".", ["as given", "as a table", "in binary"]],
              ["X is 1 only in the row A = 0, B = 1. One expression for X is", ".", ["(NOT A) AND B", "A AND (NOT B)", "(NOT A) OR B"]],
              ["\u201cNeither A nor B\u201d means", ".", ["A NOR B", "A NAND B", "A XOR B"]],
              ["When a truth table has two rows with X = 1, join the two ANDs with", ".", ["OR", "AND", "NOR"]]],
    "stories": [["A robot goalkeeper dives when only one of two players runs at the goal, and the ball is not in the net.", ["B = 1 when the ball is in the net.", "J = 1 when Jo runs at the goal.", "K = 1 when Kai runs at the goal."], "(J XOR K) AND (NOT B)"],
                ["A museum robot rests when neither the east room nor the west room is dirty, or when its battery is not charged.", ["C = 1 when the battery is charged.", "E = 1 when the east room is dirty.", "W = 1 when the west room is dirty."], "(E NOR W) OR (NOT C)"],
                ["A magic hat makes a rabbit when the wand and the hat are not both broken, and it is not raining.", ["H = 1 when the hat is broken.", "R = 1 when it is raining.", "W = 1 when the wand is broken."], "(H NAND W) AND (NOT R)"]],
    "mistake": {"text": "The question says: draw the circuit for X = (A OR B) NAND (NOT C), and do not simplify it. Max draws an AND gate and a NOT gate in place of the NAND gate. He writes: \u201cEvery row is right, so I get full marks.\u201d What is wrong?",
                "options": ["The circuit is not as given. The expression has a NAND gate, so he must draw a NAND gate.", "The output is not the same. AND and then NOT gives a different output from NAND.",
                            "He must take out the NOT gate on C. A circuit can have only two gates.", "Nothing is wrong. Only the truth table gets marks."]}},
           4: {
    "gates": ["AND", "OR", "NOT", "NAND", "NOR", "XOR"],
    "write": ["((A NAND B) XOR C) OR (NOT A)", "((A XOR B) NOR C) OR (NOT B)", "(A NAND A) NAND (B NAND B)"],
    "outputs": [["((1 XOR 0) NAND 1) OR (NOT 1)", 0], ["((0 NOR 0) AND 1) XOR (NOT 0)", 0], ["((1 AND 1) NOR 0) OR (NOT 0)", 1], ["(1 NAND 1) NAND (0 NAND 0)", 1], ["(1 NAND 0) NAND (1 NAND 0)", 0], ["(1 AND 0) OR (1 AND (1 XOR 0))", 1]],
    "tables": [{"expr": "((A XOR B) OR C) AND (NOT A)", "work": ["A XOR B", "(A XOR B) OR C", "NOT A"]}, {"expr": "(A NAND A) NAND B", "work": ["A NAND A"]}, {"expr": ["A AND B", "A XOR B"], "outputs": ["C", "S"]}],
    "words": [["To trace a wrong row, check column", "first.", ["P", "Q", "X"]],
              ["NAND can make all the other gates, so it is a", "gate.", ["universal", "middle", "broken"]],
              ["The number of NAND gates that you need for XOR is", ".", ["4", "2", "3"]],
              ["In a half adder, the carry comes from", ".", ["AND", "XOR", "NOR"]]],
    "stories": [["A garden light is on when it is dark, and only one of these is true: someone moves, or the party switch is on.", ["D = 1 when it is dark.", "M = 1 when someone moves.", "S = 1 when the party switch is on."], "D AND (M XOR S)"],
                ["A bell rings when only one of two children sits on a see-saw. It also rings when Kim sits on it and does not wear a helmet.", ["H = 1 when Kim wears a helmet.", "K = 1 when Kim sits on it.", "L = 1 when Leo sits on it."], "(K XOR L) OR (K AND (NOT H))"],
                ["A museum light turns red when neither guard is there, or when guard A is there and the alarm is not on.", ["A = 1 when guard A is there.", "B = 1 when guard B is there.", "S = 1 when the alarm is on."], "(A NOR B) OR (A AND (NOT S))"]],
    "mistake": {"text": "A circuit must do X = ((A XOR B) OR C) NAND (NOT A). In a wrong row, P is right, Q is wrong and R is right. Nina writes: \u201cX is wrong, so I must change the last gate.\u201d What is wrong?",
                "options": ["Q is the first wrong column. So she must check the OR gate and its wires.", "P comes before Q. So she must check the XOR gate and its wires.",
                            "R is next to X in the table. So she must check the NOT gate and its wire.", "Nothing is wrong. A wrong X always means that the last gate is wrong."]}},
           5: {
    "gates": ["AND", "OR", "NOT", "NAND", "NOR", "XOR"],
    "write": ["(A AND (B NOR C)) XOR (NOT C)", "(A XOR (NOT B)) NAND (B AND C)", "(A NAND B) OR (B NOR C)"],
    "outputs": [["((NOT 1) OR 1) NAND 1", 0], ["(1 NOR 0) XOR (NOT 0)", 1], ["(1 NAND (NOT 1)) AND 1", 1], ["((0 XOR 1) AND 1) NOR 0", 0], ["(0 NAND 0) XOR (1 AND 1)", 0], ["(NOT 0) AND (0 NOR 0)", 1]],
    "tables": [{"expr": "((NOT B) AND C) NOR A", "work": ["NOT B", "(NOT B) AND C"]}, {"expr": "(A XOR B) NAND (B OR C)", "work": ["A XOR B", "B OR C"]}, {"expr": "((A NOR B) XOR C) AND (NOT A)", "work": ["A NOR B", "(A NOR B) XOR C", "NOT A"]}],
    "words": [["The question says \u201cComplete\u201d. So you fill in a", ".", ["truth table", "circuit", "story"]],
              ["The list of what earns each mark is the", ".", ["mark scheme", "working", "command word"]],
              ["A table with 6 correct outputs of 8 gets", "of 4 marks.", ["3", "2", "4"]],
              ["\u201cDo not simplify\u201d means: draw every gate", ".", ["as given", "as NAND", "in signs"]]],
    "stories": [["A classroom robot dances when music plays, and neither the head teacher nor the teacher is in the room.", ["H = 1 when the head teacher is there.", "M = 1 when music plays.", "T = 1 when the teacher is there."], "(H NOR T) AND M"],
                ["An alarm on a boat sounds when there is water inside and the motor pump is not on, or when the boat is too heavy.", ["H = 1 when the boat is too heavy.", "M = 1 when the motor pump is on.", "W = 1 when there is water inside."], "(W AND (NOT M)) OR H"],
                ["A music box plays when its spring is wound and its lid is open, or when its lid is not open and a child presses the button.", ["B = 1 when a child presses the button.", "L = 1 when the lid is open.", "S = 1 when the spring is wound."], "(S AND L) OR ((NOT L) AND B)"]],
    "mistake": {"text": "Tom must complete a truth table. He leaves columns P, Q and R empty. He writes: \u201cOnly column X gets the marks, so working is a waste of time.\u201d What is wrong?",
                "options": ["The working helps him to get column X right. So he must fill in P, Q and R first.", "Columns P, Q and R get more marks than column X. So he can leave column X empty.",
                            "He must fill in column X first. Then he can work out P, Q and R from it.", "Nothing is wrong. It is easy to do four gates in your head."]}}}
COURSES = [("logic-course", "Logic Gates Basic", SHEETS, ((1, "One Gate at a Time"), (2, "Pairs"), (3, "Threes"), (4, "Bigger Circuits"))),
           ("logic-course-2", "Logic Gates Advanced", SHEETS2, ((1, "Six Gates, One at a Time"), (2, "Pairs"), (3, "Threes: the Exam Skills"), (4, "Bigger Circuits"), (5, "Exam Practice")))]


def sheet_html(q, done):
    cells = lambda items: "".join(f'<div class="cell"><b>{"abcdef"[k]}</b>{x}</div>' for k, x in enumerate(items))
    if q.get("write"):   # the expression for each drawing
        first, names = "<h2>1. Write the expression for each circuit</h2>", cells(drawing(e) + "X =" + (f'<span style="font-size:12.5px;white-space:nowrap">{line(e, done, "86%")}</span>' if done and 20 < len(e) < 25 else line(e, done, "86%")) for e in q["write"])
    elif q.get("match"):   # circle the expression that matches the circuit (the answers show it in a box)
        first = "<h2>1. Circle the expression that matches the circuit</h2>"
        names = cells(drawing(m[0]) + "".join(f'<div class="opt{" yes" if done and o == m[0] else ""}">{o}</div>' for o in sorted(m)) for m in q["match"])
    else:
        first, names = "<h2>1. Name each gate</h2>", cells(symbol(k) + line(k, done, "70%") for k in q["names"])
    working = max(len(e.get("work", [])) if isinstance(e, dict) else 0 for e in q["tables"])
    tables = cells("".join(f" {o} = {t}<br>" for o, t in zip(e["outputs"], e["expr"])) + table(e["expr"], done, outs=e["outputs"]) if "outputs" in e else f" X = {e['expr']}<br>{", ".join(f"{n} = {w}" for n, w in zip("PQR", e["work"]))}<br>{table(e['expr'], done, e['work'])}" if isinstance(e, dict) else f" X = {e}<br>{table(e, done)}" for e in q["tables"])
    sums = "".join(f'<li>{e} = {line(str(a), done, "3rem")}</li>' for e, a in q["outputs"])
    words = "".join(f'<li>{a} {line(o[0], done, f"{max(4, len(o[0]) * .8):.0f}rem")}{" " if b[0].isalpha() else ""}{b}</li>' for a, b, o in q["words"])
    stories = ""
    for k, (story, means, expr) in enumerate(q["stories"]):
        kind = next(g for g in ("AND", "OR", "NOT", "NAND", "NOR", "XOR") if g in expr.split() or "(" in expr)
        ins = [x for x in expr.split() if x != kind]
        drawn = drawing(expr, 250) if "(" in expr else symbol(kind, True, *(ins + [""])[:2], "X")
        stories += (f'<div class="story"><p><b>{"abc"[k]}</b> {story} {" ".join(m.replace(" = ", "&nbsp;=&nbsp;") for m in means)}</p><div class="two"><div>Expression: {line("X = " + expr, done, "15.5rem" if len(expr) > 17 else "11rem")}</div>'
                    f'<div class="draw">{drawn if done else "<small>Draw the circuit here.</small>"}</div></div></div>')
    return f'''{first}<div class="three">{names}</div>
<h2>2. Work out the output</h2><ol class="cols{" cols--two" if len(q["outputs"][0][0]) > 16 else ""}" type="a">{sums}</ol>
<h2>3. Fill in {"the empty columns" if any("outputs" in e for e in q["tables"]) else "the working columns and column X" if working > 2 else "columns P, Q and X" if working > 1 else "columns P and X" if working else "column X"}</h2><div class="three">{tables}</div>
<h2>4. Finish the sentences</h2><ol type="a">{words}</ol>
<h2 class="new">5. Read the story. Write the expression and draw the circuit</h2>{stories}
<h2>6. Find the mistake</h2><p>{q["mistake"]["text"]}</p>{line(q["mistake"]["options"][0] if done else "", done)}{"" if done else line("", False)}'''


CSS = '''@page{size:A4;margin:14mm 15mm}body{font:15px/1.45 Arial,Helvetica,sans-serif;color:#111827;margin:0}h1{font-size:23px;margin:0 0 2px}h2{font-size:17px;margin:17px 0 7px;padding-top:9px;border-top:1.5px solid #9ca3af;break-after:avoid}
.new{break-before:page;border-top:0;padding-top:0}.top{display:flex;justify-content:space-between;gap:24px;margin:6px 0 0}.line{display:inline-block;border-bottom:1.5px solid #374151;min-height:1.35em;padding:0 6px;font-weight:700;box-sizing:border-box}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.cell svg{display:block;margin:5px 0}.opt{width:max-content;padding:1px 8px;margin:0 0 2px;border:2px solid transparent;border-radius:12px}.yes{border-color:#111827;font-weight:700}.cols{columns:3}.cols--two{columns:2}li{margin:0 0 8px;break-inside:avoid}ol{margin:0;padding-left:22px}.story{break-inside:avoid;margin:0 0 14px}.story p{margin:0 0 6px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:start}.draw{border:1.5px solid #9ca3af;border-radius:6px;height:112px;padding:6px}small{color:#4b5563;font-size:13px}.foot{margin-top:18px;font-size:13px;color:#4b5563}'''


def page(number, title, body, done, course="Logic Gates Basic"):
    name = "" if done else '<div class="top"><div>Name: <span class="line" style="width:16rem">&nbsp;</span></div><div>Date: <span class="line" style="width:9rem">&nbsp;</span></div></div>'
    kind = "Answers" if done else "Worksheet"
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{course}, Section {number}: {title}. {kind}</title><style>{CSS}</style></head><body>'
            f'<h1>Section {number}: {title}. {kind}</h1><div>{course}</div>{name}{body}<p class="foot">Compute Lounge, computelounge.com</p></body></html>')


if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        g = b.new_page()
        for folder, course, sheets, sections in COURSES:
            if len(sys.argv) > 1 and folder not in sys.argv[1:]:
                continue
            (FILES / folder).mkdir(parents=True, exist_ok=True)
            for number, title in sections:
                (LC.parent / folder / f"worksheet-{number}.json").write_text(json.dumps(sheets[number], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
                for done, end in ((False, "worksheet"), (True, "answers")):
                    g.set_content(page(number, title, sheet_html(sheets[number], done), done, course))
                    g.pdf(path=str(FILES / folder / f"section-{number}-{end}.pdf"), prefer_css_page_size=True, print_background=True, tagged=True)
                    print("wrote", folder, f"section-{number}-{end}.pdf")
        b.close()
