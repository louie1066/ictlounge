# Source of content/logo-course-2/section-3.json. Edit the JSON directly for small changes.
"""Writes content/logo-course-2/section-3.json (Logo Course 2, Section 3: Decisions and Logic).
Reading level about 11 to 12 years. Cambridge IGCSE pseudocode sits beside the Logo where it helps (approved for Sections 1, 3, 4 and 8):
IF ... THEN ... ELSE ... ENDIF, AND / OR / NOT, FUNCTION ... RETURNS ... ENDFUNCTION, and the turtle as procedures (CALL Forward(100), XCor).
Engine facts used here (probed, see the PR 3 handover):
  - AND / OR work between two questions (IF :a > 1 AND :a < 5 [ ... ]); NOT covers the whole question after it (NOT :x = 3 means NOT (:x = 3));
  - IFELSE needs two [ ] lists; OUTPUT inside either list ends the function; IF has no ELSE (use IFELSE);
  - SETH accepts any number: SETH 360 - HEADING and SETH 180 - HEADING mirror the heading (negative results wrap round);
  - a function can give back a word: SETPC LIGHT :t works when LIGHT outputs a colour name."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content" / "logo-course-2"


def img(name, alt):
    return {"src": f"logo-course-2/{name}", "alt": alt, "width": 640, "height": 480}


VALID = {"type": "valid", "label": "Runs with no mistakes", "fail": "Logo found a mistake. Read the yellow Fix this box under the drawing."}


def shape(label="Draws the picture you were asked for", fail="Your drawing is not the same as the one asked for yet. Check your numbers and the order of your steps. Press Show outline to see the target."):
    return {"type": "shape", "label": label, "fail": fail}


def has(pattern, label, fail, n=None):
    c = {"type": "code_has", "pattern": pattern, "label": label, "fail": fail}
    if n:
        c["min"] = n
    return c


def lacks(pattern, label, fail):
    return {"type": "code_lacks", "pattern": pattern, "label": label, "fail": fail}


def proc(name, label, fail, inputs=None, used=None):
    c = {"type": "proc", "name": name, "label": label, "fail": fail}
    if inputs is not None:
        c["inputs"] = inputs
    if used:
        c["used"] = used
    return c


def out(lines, label, fail):
    return {"type": "output", "lines": lines, "label": label, "fail": fail}


def reports(name, cases, label, fail):
    return {"type": "reports", "name": name, "cases": cases, "label": label, "fail": fail}


def ends_at(x, y, label, fail):
    return {"type": "ends_at", "x": x, "y": y, "label": label, "fail": fail}


def colour(name, label, fail):
    return {"type": "colours", "colour": name, "label": label, "fail": fail}


def task(step, outline="off"):
    """A code task with a dotted target: the outline starts hidden (Show outline brings it back), or showing on project parts."""
    step["outline"] = outline
    return step


def grownup(text):
    return f'<aside class="lc-grownup"><p class="lc-grownup-title">Grown-up corner</p>{text}</aside>'


PREDICT = "Predict what happens. Choose your answer, then run the code to check."

MAX_FN = ["TO MAX :a :b", "  IFELSE :a > :b [OUTPUT :a] [OUTPUT :b]", "END"]
BIGGER = ["TO BIGGER :a :b", "  IF :a > :b [OUTPUT \"first]", "  IF :a < :b [OUTPUT \"second]", "  OUTPUT \"same", "END"]
LIGHT = ["TO LIGHT :t", "  IF :t < 30 [OUTPUT \"green]", "  IF :t < 40 [OUTPUT \"yellow]", "  OUTPUT \"red", "END"]

# ---------------------------------------------------------------- Lesson 1: Comparing
L1 = {
    "id": "comparing",
    "title": "Comparing: Questions With a Yes or No Answer",
    "summary": "Ask yes or no questions with the six comparison signs, see the answers true and false, and make a program decide with IF.",
    "steps": [
        {"type": "learn", "title": "A question with a yes or no answer",
         "html": "<p>A program often has to make a <strong>decision</strong>. To decide, it asks a question that can only be answered with yes or no. In Logo the two answers are <code>true</code> and <code>false</code>.</p>"
                 "<p>Look at the picture. <code>PRINT 5 &gt; 3</code> asks: <em>Is 5 more than 3?</em> The answer is yes, so Logo prints <code>true</code>. A question like this is called a <strong>condition</strong>.</p><!--term-->"
                 "<p>The answer to a condition is always one of two values. A value that can only be true or false is called a <strong>Boolean</strong>. The word comes from George Boole, an English mathematician.</p><!--term-->",
         "image": img("logo2-true-false.svg", "Three conditions and their answers. PRINT 5 > 3 asks if 5 is more than 3 and shows true. PRINT 2 > 8 asks if 2 is more than 8 and shows false. PRINT 4 = 4 asks if 4 is equal to 4 and shows true. The answer is always true or false, and a value that is only true or false is a Boolean."),
         "code": ["PRINT 5 > 3", "PRINT 2 > 8", "PRINT 4 = 4"],
         "after": "<ul><li>Try it. The Output panel shows three answers: <code>true</code>, <code>false</code> and <code>true</code>.</li><li>Logo has not drawn anything. It only worked out each question and printed the answer.</li></ul>",
         "terms": [{"word": "Condition", "say": "A question that is answered with true or false.", "eg": "5 > 3"},
                   {"word": "Boolean", "say": "A value that can only be true or false.", "eg": "true"}],
         "cheat": [{"code": "PRINT 5 > 3", "say": "Ask a question. Logo shows true or false."}]},
        {"type": "learn", "title": "The six comparison signs",
         "html": "<p>You make a condition by <strong>comparing</strong> two values. The signs you use to compare are called <strong>comparison operators</strong>. There are six. The picture shows what each one means.</p><!--term-->"
                 "<p>Take care with these:</p>"
                 "<ul><li><code>=</code> asks <em>are they equal?</em> It does not store anything. <code>MAKE</code> is the command that stores a value.</li>"
                 "<li><code>&lt;&gt;</code> means <em>not equal</em>. It is true when the two values are different.</li>"
                 "<li><code>&lt;=</code> and <code>&gt;=</code> are also true when the two values are equal.</li></ul>",
         "image": img("logo2-comparison-signs.svg", "A table of the six comparison signs. = is equal to, for example 4 = 4 is true. <> is not equal to, for example 4 <> 5 is true. < is less than, for example 3 < 2 is false. > is more than, for example 3 > 2 is true. <= is less than or equal to, for example 5 <= 5 is true. >= is more than or equal to, for example 4 >= 6 is false."),
         "code": ["MAKE \"age 12", "PRINT :age >= 13", "PRINT :age <> 10", "PRINT :age <= 12"],
         "pseudo": ["Age ← 12", "OUTPUT Age >= 13", "OUTPUT Age <> 10", "OUTPUT Age <= 12"],
         "after": "<ul><li>Try it. The answers are <code>false</code>, <code>true</code> and <code>true</code>.</li><li>12 is not 13 or more, so the first answer is false.</li><li>12 is different from 10, so the second is true. 12 is equal to 12, so the third is true.</li><li>The pseudocode uses the same six signs. It shows a value with <code>OUTPUT</code>, where Logo uses <code>PRINT</code>.</li></ul>",
         "terms": [{"word": "Comparison operator", "say": "A sign that compares two values: = <> < > <= >=", "eg": ":age >= 13", "mark": ">="}],
         "cheat": [{"code": "= <> < > <= >=", "say": "The six comparison signs. Each makes a condition."}, {"code": ":age <> 10", "say": "True when :age is not 10."}]},
        {"type": "learn", "title": "Making the program decide with IF",
         "html": "<p>You have used <code>IF</code> before. Now you can see how it works. <code>IF</code> asks a condition. If the answer is <code>true</code>, Logo runs the list in square brackets. If it is <code>false</code>, Logo skips the list and carries on.</p>"
                 "<p>In the example, the size is 80. The condition <code>:size &gt; 50</code> is true, so the pen turns red before the square is drawn.</p>",
         "image": img("logo2-if-question.svg", "A flowchart for IF. The decision diamond asks :size > 50. If the answer is yes, SETPC red runs and then FD :size. If the answer is no, Logo skips SETPC red and goes straight to FD :size. The code is IF :size > 50 [SETPC red]."),
         "code": ["MAKE \"size 80", "IF :size > 50 [SETPC red]", "REPEAT 4 [FD :size RT 90]"],
         "pseudo": ["Size ← 80", "IF Size > 50", "  THEN", "    CALL PenColour(\"red\")", "  ENDIF", "FOR Side ← 1 TO 4", "  CALL Forward(Size)", "  CALL Right(90)", "NEXT Side"],
         "after": "<ul><li>Try it. The square is red.</li><li>Change <code>80</code> to <code>30</code> and run it again. Now the condition is false, so Logo skips <code>SETPC red</code> and the square stays black.</li><li>In pseudocode, an <code>IF</code> ends with <code>ENDIF</code>.</li></ul>",
         "cheat": [{"code": "IF :size > 50 [SETPC red]", "say": "Run the list only when the condition is true."}, {"code": "IF Size > 50 ... ENDIF", "say": "Pseudocode for IF. It ends with ENDIF."}],
         "remember": ["A <strong>condition</strong> is a question. Its answer is a <strong>Boolean</strong>: <code>true</code> or <code>false</code>.",
                      "The six comparison signs are <code>=</code>, <code>&lt;&gt;</code>, <code>&lt;</code>, <code>&gt;</code>, <code>&lt;=</code> and <code>&gt;=</code>.",
                      "<code>=</code> asks if two values are equal. <code>MAKE</code> stores a value.",
                      "<code>IF</code> runs its list only when the condition is true."]},
        {"type": "quiz", "ask": "Which sign means is not equal to?", "options": ["<>", "=", "<=", ">="], "answer": 0,
         "explain": "<> means not equal. = asks if two values are equal, <= means less than or equal to, and >= means more than or equal to."},
        {"type": "quiz", "ask": "What does PRINT 7 <= 7 show?", "options": ["true", "false", "7", "a mistake"], "answer": 0,
         "explain": "The sign <= is true when the values are less than or equal. 7 is equal to 7, so the answer is true."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"n 5", "PRINT :n > 5", "PRINT :n >= 5", "PRINT :n <> 5"],
         "options": ["false, true, false", "true, true, false", "false, false, true", "true, true, true"], "answer": 0,
         "explain": "5 is not more than 5, so the first answer is false. 5 is more than or equal to 5, so the second is true. 5 is not different from 5, so the third is false."},
        {"type": "quiz", "ask": "The condition 3 <> 3 is true.", "options": ["True", "False"], "answer": 1,
         "explain": "False. <> means not equal. 3 is equal to 3, so the condition is false."},
        {"type": "fill", "ask": "Finish the code so the pen turns blue only when :side is less than 50.",
         "code": ["MAKE \"side 40", "IF :side [[<]] 50 [SETPC [[blue]] ]", "REPEAT 4 [FD :side RT 90]"], "extra": [">", "red"],
         "explain": "The sign < asks if :side is less than 50. 40 is less than 50, so the condition is true and the pen turns blue."},
        {"type": "code", "title": "Spot the bug: the wrong sign",
         "html": "<p>This program should draw a <strong>blue</strong> square when the size is <strong>more than</strong> 50. The size is 80, so the square should be blue.</p>"
                 "<p>Press ▶ Run and look at the colour. Then fix the bug.</p>",
         "starter": ["MAKE \"size 80", "IF :size < 50 [SETPC blue]", "REPEAT 4 [FD :size RT 90]"],
         "trace": ["SETPC blue", "REPEAT 4 [FD 80 RT 90]"],
         "hint": "The question asks if :size is less than 50. It should ask if :size is more than 50.",
         "checks": [VALID, colour("blue", "Draws in blue", "The square should be blue. 80 is more than 50, so the condition should be true."),
                    shape("Draws a square with sides of 80", "Your drawing is not a square with sides of 80 yet.")],
         "solution": ["MAKE \"size 80", "IF :size > 50 [SETPC blue]", "REPEAT 4 [FD :size RT 90]"]},
        task({"type": "code", "title": "Your turn: red from 100 upwards",
              "html": "<p>The size is stored in <code>:size</code> and is <strong>100</strong>. Draw a square with sides of <code>:size</code>. The pen must be <strong>red</strong> when the size is <strong>100 or more</strong>.</p>"
                      "<p>Think about which sign to use. 100 is exactly on the edge!</p>",
              "starter": ["MAKE \"size 100", "; Turn the pen red when :size is 100 or more", "; Draw the square"],
              "trace": ["SETPC red", "REPEAT 4 [FD 100 RT 90]"],
              "hint": "IF :size >= 100 [SETPC red], then REPEAT 4 [FD :size RT 90]. The sign >= is true when the values are equal.",
              "checks": [VALID, colour("red", "Draws in red", "The square should be red. Is 100 more than or equal to 100?"),
                         shape("Draws a square with sides of 100", "Your drawing is not a square with sides of 100 yet."),
                         has(r">=", "Uses the sign >=", "Use the sign >= so that exactly 100 counts.")],
              "solution": ["MAKE \"size 100", "IF :size >= 100 [SETPC red]", "REPEAT 4 [FD :size RT 90]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 2: AND, OR, NOT
L2 = {
    "id": "and-or-not",
    "title": "AND, OR and NOT",
    "summary": "Join two conditions with AND and OR, flip a condition with NOT, and read truth tables.",
    "steps": [
        {"type": "learn", "title": "AND: both must be true",
         "html": "<p>Sometimes one question is not enough. A fairground ride might say: <em>you must be over 100 cm tall <strong>and</strong> under 150 cm tall</em>. Both must be true.</p>"
                 "<p>In Logo you join two conditions with <code>AND</code>. The result is true only when <strong>both</strong> conditions are true. The picture shows the number line for a height <code>:h</code>. Only the middle part, from 100 to 150, is in both bands.</p><!--term-->",
         "image": img("logo2-and-numberline.svg", "A number line from 80 to 180 for the condition :h > 100 AND :h < 150. The band for :h > 100 covers everything above 100. The band for :h < 150 covers everything below 150. Only the overlap, between 100 and 150, is true for both. :h = 120 gives true and :h = 170 gives false."),
         "code": ["MAKE \"h 120", "PRINT :h > 100 AND :h < 150", "PRINT :h > 100 AND :h < 110"],
         "pseudo": ["H ← 120", "OUTPUT H > 100 AND H < 150", "OUTPUT H > 100 AND H < 110"],
         "after": "<ul><li>Try it. The answers are <code>true</code> and <code>false</code>.</li><li>120 is more than 100 and less than 150, so both parts are true.</li><li>120 is not less than 110, so the second line has one false part, and AND gives false.</li></ul>",
         "terms": [{"word": "AND", "say": "True only when both conditions are true.", "eg": ":h > 100 AND :h < 150", "mark": "AND"}],
         "cheat": [{"code": ":a > 1 AND :a < 5", "say": "True only when both conditions are true."}]},
        {"type": "learn", "title": "OR: at least one must be true",
         "html": "<p>Now think about a turtle that must turn round when it goes too far left <strong>or</strong> too far right. It only needs <strong>one</strong> of the two to be true.</p>"
                 "<p><code>OR</code> gives true when <strong>at least one</strong> condition is true. It gives false only when both are false. On the number line for <code>:x</code>, the two outer bands are true and the middle is false.</p><!--term-->",
         "image": img("logo2-or-numberline.svg", "A number line from -150 to 150 for the condition :x < -100 OR :x > 100. The band for :x < -100 is on the left and the band for :x > 100 is on the right. Either band makes the result true. The middle, between -100 and 100, is neither, so it is false. :x = 130 gives true and :x = 0 gives false."),
         "code": ["MAKE \"x 130", "PRINT :x < -100 OR :x > 100", "MAKE \"x 0", "PRINT :x < -100 OR :x > 100"],
         "pseudo": ["X ← 130", "OUTPUT X < -100 OR X > 100", "X ← 0", "OUTPUT X < -100 OR X > 100"],
         "after": "<ul><li>Try it. The answers are <code>true</code> and <code>false</code>.</li><li>130 is more than 100, so one part is true and OR gives true.</li><li>0 is not less than -100 and not more than 100, so both parts are false.</li></ul>",
         "terms": [{"word": "OR", "say": "True when at least one condition is true.", "eg": ":x < -100 OR :x > 100", "mark": "OR"}],
         "cheat": [{"code": ":x < -100 OR :x > 100", "say": "True when at least one condition is true."}]},
        {"type": "learn", "title": "NOT: flip the answer",
         "html": "<p><code>NOT</code> turns true into false and false into true. It is useful when it is easier to ask the question the other way round.</p><!--term-->"
                 "<p>Take care: <code>NOT</code> covers the whole condition after it. <code>NOT :x = 3</code> means <em>not (x equals 3)</em>. This is the same as <code>:x &lt;&gt; 3</code>.</p>",
         "image": img("logo2-not-flip.svg", "NOT flips an answer. 3 = 4 is false, so NOT 3 = 4 is true. 3 < 4 is true, so NOT 3 < 4 is false. NOT :x = 3 covers the whole question after it and means the same as :x <> 3."),
         "code": ["PRINT NOT 3 = 4", "PRINT NOT 3 < 4", "MAKE \"x 5", "PRINT NOT :x = 3"],
         "pseudo": ["OUTPUT NOT (3 = 4)", "OUTPUT NOT (3 < 4)", "X ← 5", "OUTPUT NOT (X = 3)"],
         "after": "<ul><li>Try it. The answers are <code>true</code>, <code>false</code> and <code>true</code>.</li><li>3 = 4 is false, so NOT flips it to true. 3 &lt; 4 is true, so NOT flips it to false.</li><li>In pseudocode, put brackets round the condition after <code>NOT</code>.</li></ul>",
         "terms": [{"word": "NOT", "say": "Flips a condition: true becomes false and false becomes true.", "eg": "NOT :x = 3", "mark": "NOT"}],
         "cheat": [{"code": "NOT :x = 3", "say": "True when :x is not 3."}]},
        {"type": "learn", "title": "Truth tables",
         "html": "<p>A <strong>truth table</strong> lists every possible combination of true and false, and the result for each one. Programmers use truth tables to check that their conditions do what they want.</p>"
                 "<p>Call the two conditions A and B. Look at the tables in the picture:</p>"
                 "<ul><li><strong>AND</strong> is true in only one row: when A and B are both true.</li><li><strong>OR</strong> is false in only one row: when A and B are both false.</li><li><strong>NOT</strong> has just one input, so its table has two rows.</li></ul><!--term-->",
         "image": img("logo2-truth-tables.svg", "Truth tables. A AND B is true only when A and B are both true. A OR B is false only when A and B are both false. NOT A is the opposite of A: true gives false and false gives true."),
         "terms": [{"word": "Truth table", "say": "A table that shows the result for every combination of true and false.", "eg": "true AND false = false"}],
         "cheat": [{"code": "AND: true only if both are true", "say": "Truth table rule for AND."}, {"code": "OR: false only if both are false", "say": "Truth table rule for OR."}],
         "remember": ["<code>AND</code> is true only when <strong>both</strong> conditions are true.", "<code>OR</code> is true when <strong>at least one</strong> condition is true.",
                      "<code>NOT</code> flips the answer, and covers the whole condition after it.", "A <strong>truth table</strong> shows the result for every combination."]},
        {"type": "quiz", "ask": "AND gives true only when...", "options": ["both conditions are true", "at least one condition is true", "both conditions are false", "the conditions are different"], "answer": 0,
         "explain": "AND needs both conditions to be true. OR is the one that needs at least one."},
        {"type": "quiz", "ask": "What does PRINT NOT 2 > 5 show?", "options": ["true", "false", "2", "5"], "answer": 0,
         "explain": "2 > 5 is false. NOT flips false into true, so the answer is true."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"n 7", "PRINT :n > 5 AND :n < 7", "PRINT :n > 5 OR :n < 7", "PRINT NOT :n > 9"],
         "options": ["false, true, true", "true, true, true", "false, true, false", "false, false, true"], "answer": 0,
         "explain": "7 > 5 is true but 7 < 7 is false, so AND gives false and OR gives true. 7 > 9 is false, so NOT flips it to true."},
        {"type": "quiz", "ask": "OR is true when at least one of the conditions is true.", "options": ["True", "False"], "answer": 0,
         "explain": "True. OR is false only when both conditions are false."},
        {"type": "fill", "ask": "Finish the code so Logo prints Outside when :x is less than -100 or more than 100.",
         "code": ["MAKE \"x 130", "IF :x < -100 [[OR]] :x > 100 [PRINT [Outside]]"], "extra": ["AND", "NOT"],
         "explain": "The turtle is outside if it is too far left or too far right. Only one of the two has to be true, so the word is OR."},
        {"type": "code", "title": "Spot the bug: AND or OR?",
         "html": "<p>This program should print <strong>Inside</strong> only when <code>:x</code> is between -100 and 100. Here <code>:x</code> is 300, so it should print <strong>Outside</strong>.</p>"
                 "<p>Press ▶ Run and read the Output panel. Then fix the bug.</p>",
         "starter": ["MAKE \"x 300", "IFELSE :x > -100 OR :x < 100 [PRINT [Inside]] [PRINT [Outside]]"],
         "hint": "To be inside, :x must be more than -100 and less than 100 at the same time. Which word means both?",
         "checks": [VALID, out(["Outside"], "Prints Outside", "The Output panel should show Outside, because 300 is not between -100 and 100."),
                    has(r"\bAND\b", "Uses AND", "Between two numbers means both conditions are true, so use AND.")],
         "solution": ["MAKE \"x 300", "IFELSE :x > -100 AND :x < 100 [PRINT [Inside]] [PRINT [Outside]]"]},
        task({"type": "code", "title": "Your turn: red only in the middle",
              "html": "<p>The size is stored in <code>:size</code> and is <strong>80</strong>. Draw a square with sides of <code>:size</code>. The pen must be <strong>red</strong> when the size is <strong>from 50 to 100</strong>, including 50 and 100.</p>"
                      "<p>You need two conditions joined with <code>AND</code>.</p>",
              "starter": ["MAKE \"size 80", "; Red pen when :size is from 50 to 100", "; Draw the square"],
              "trace": ["SETPC red", "REPEAT 4 [FD 80 RT 90]"],
              "pseudo": ["Size ← 80", "IF Size >= 50 AND Size <= 100", "  THEN", "    CALL PenColour(\"red\")", "  ENDIF", "FOR Side ← 1 TO 4", "  CALL Forward(Size)", "  CALL Right(90)", "NEXT Side"],
              "hint": "IF :size >= 50 AND :size <= 100 [SETPC red]. Then REPEAT 4 [FD :size RT 90].",
              "checks": [VALID, colour("red", "Draws in red", "The square should be red. 80 is from 50 to 100."),
                         shape("Draws a square with sides of 80", "Your drawing is not a square with sides of 80 yet."),
                         has(r"\bAND\b", "Uses AND to join the two conditions", "Join the two conditions with AND.")],
              "solution": ["MAKE \"size 80", "IF :size >= 50 AND :size <= 100 [SETPC red]", "REPEAT 4 [FD :size RT 90]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 3: IFELSE in functions
L3 = {
    "id": "ifelse-in-functions",
    "title": "IFELSE in Functions",
    "summary": "Choose between two actions with IFELSE, write functions that decide (MAX, MIN and BIGGER), and see how OUTPUT ends a function early.",
    "steps": [
        {"type": "learn", "title": "IFELSE: choose one of two",
         "html": "<p>Sometimes one thing should happen when a condition is true and a <em>different</em> thing when it is false. Choosing what to run is called <strong>selection</strong>. You already know <code>IF</code>, which gives one choice: run the list or skip it.</p><!--term-->"
                 "<p><code>IFELSE</code> gives <strong>two</strong> choices. It has a condition and two lists. The first list runs when the condition is true. The second runs when it is false. Exactly one of the two lists runs, never both.</p><!--term-->",
         "image": img("logo2-ifelse-paths.svg", "A flowchart for IFELSE. The decision asks :size > 50. If it is true, SETPC red runs. If it is false, SETPC blue runs. Then both paths join and REPEAT 4 [FD :size RT 90] draws the square. Only one of the two lists runs."),
         "code": ["MAKE \"size 70", "IFELSE :size > 50 [SETPC red] [SETPC blue]", "REPEAT 4 [FD :size RT 90]"],
         "pseudo": ["Size ← 70", "IF Size > 50", "  THEN", "    CALL PenColour(\"red\")", "  ELSE", "    CALL PenColour(\"blue\")", "ENDIF", "FOR Side ← 1 TO 4", "  CALL Forward(Size)", "  CALL Right(90)", "NEXT Side"],
         "after": "<ul><li>Try it. The square is red, because 70 is more than 50.</li><li>Change <code>70</code> to <code>20</code> and run it again. Now the condition is false, so the second list runs and the square is blue.</li><li>In pseudocode, the second list comes after <code>ELSE</code>.</li></ul>",
         "terms": [{"word": "Selection", "say": "Choosing which code to run by asking a condition.", "eg": "IF and IFELSE"},
                   {"word": "IFELSE", "say": "Asks a condition, then runs one of two lists.", "eg": "IFELSE :size > 50 [ ... ] [ ... ]", "mark": "IFELSE"}],
         "cheat": [{"code": "IFELSE :size > 50 [SETPC red] [SETPC blue]", "say": "Run the first list if true, the second if false."}, {"code": "IF ... THEN ... ELSE ... ENDIF", "say": "Pseudocode for IFELSE."}]},
        {"type": "learn", "title": "A function that makes a decision",
         "html": "<p>In Section 2 you wrote functions that work out a sum. A function can also <strong>make a decision</strong>. Here is <code>MAX</code>. It gives back the bigger of two numbers.</p>"
                 "<p>It asks <code>:a &gt; :b</code>. If that is true, the first list gives back <code>:a</code>. If it is false, the second list gives back <code>:b</code>. Look at the picture to follow <code>MAX 3 9</code>.</p><!--term-->",
         "image": img("logo2-max-function.svg", "The function MAX 3 9. The input :a is 3 and :b is 9. Inside, IFELSE :a > :b [OUTPUT :a] [OUTPUT :b] asks if 3 > 9, which is false, so the second list runs. OUTPUT :b gives back 9, so PRINT MAX 3 9 shows 9."),
         "code": MAX_FN + ["PRINT MAX 3 9", "PRINT MAX 9 3", "PRINT MAX 4 4"],
         "pseudo": ["FUNCTION Max(A : INTEGER, B : INTEGER) RETURNS INTEGER", "  IF A > B", "    THEN", "      RETURN A", "    ELSE", "      RETURN B", "  ENDIF", "ENDFUNCTION", "", "OUTPUT Max(3, 9)"],
         "after": "<ul><li>Try it. The Output panel shows <code>9</code>, <code>9</code> and <code>4</code>.</li><li>For <code>MAX 4 4</code> neither number is bigger, so the condition is false and the second list gives back 4. That is fine, because both are 4.</li><li>In pseudocode, a function starts with <code>FUNCTION</code> and ends with <code>ENDFUNCTION</code>. It gives its answer back with <code>RETURN</code>, where Logo uses <code>OUTPUT</code>.</li></ul>",
         "terms": [{"word": "MAX", "say": "A function that gives back the bigger of two numbers.", "eg": "PRINT MAX 3 9", "mark": "MAX"}],
         "cheat": [{"code": "IFELSE :a > :b [OUTPUT :a] [OUTPUT :b]", "say": "Give back the bigger of two numbers."}, {"code": "RETURN A", "say": "Pseudocode for OUTPUT in a function."}]},
        {"type": "learn", "title": "OUTPUT ends the function",
         "html": "<p>There is another way to write a function that decides. <code>OUTPUT</code> <strong>ends the function at once</strong>, so nothing after it is read. This means you can use a row of <code>IF</code> lines, with no <code>IFELSE</code> at all.</p>"
                 "<p><code>BIGGER</code> gives back a word: <code>first</code>, <code>second</code> or <code>same</code>. Logo reads the lines from the top, and the first <code>OUTPUT</code> that runs ends the function.</p>"
                 "<p>The last line is the <strong>default answer</strong>. It is used when none of the <code>IF</code> lines matched.</p><!--term-->",
         "image": img("logo2-early-output.svg", "The function BIGGER with three outcomes. The first OUTPUT that runs ends the function. BIGGER 9 3 stops at line 2 and gives first. BIGGER 3 9 stops at line 3 and gives second. BIGGER 4 4 reaches the last line and gives same."),
         "code": BIGGER + ["PRINT BIGGER 9 3", "PRINT BIGGER 3 9", "PRINT BIGGER 4 4"],
         "pseudo": ["FUNCTION Bigger(A : INTEGER, B : INTEGER) RETURNS STRING", "  IF A > B", "    THEN", "      RETURN \"first\"", "  ENDIF", "  IF A < B", "    THEN", "      RETURN \"second\"", "  ENDIF", "  RETURN \"same\"", "ENDFUNCTION"],
         "after": "<ul><li>Try it. The Output panel shows <code>first</code>, <code>second</code> and <code>same</code>.</li><li>For <code>BIGGER 9 3</code>, the first test is true, so the function ends at line 2. The other lines are never read.</li><li>For <code>BIGGER 4 4</code>, neither test is true, so Logo reaches the default answer, <code>same</code>.</li></ul>",
         "terms": [{"word": "Default answer", "say": "The answer used when none of the tests matched.", "eg": "OUTPUT \"same"}],
         "cheat": [{"code": "IF :a > :b [OUTPUT \"first]", "say": "Give back an answer and end the function when the condition is true."}, {"code": "OUTPUT \"same", "say": "The last line: the default answer."}],
         "remember": ["<strong>Selection</strong> means choosing what to run. <code>IF</code> gives one choice and <code>IFELSE</code> gives two.", "<code>IFELSE</code> needs a condition and <strong>two</strong> lists. Only one of them runs.",
                      "A function can use <code>OUTPUT</code> inside <code>IFELSE</code> to give back one of two answers.", "<code>OUTPUT</code> ends the function at once. The last line can be the <strong>default answer</strong>."]},
        {"type": "quiz", "ask": "What does IFELSE need after its condition?", "options": ["Two lists: one for true and one for false", "One list for true only", "A number", "The word THEN"], "answer": 0,
         "explain": "IFELSE has two lists. The first runs when the condition is true, and the second runs when it is false. THEN belongs to pseudocode, not Logo."},
        {"type": "quiz", "ask": "MAX gives back :a when :a > :b, and :b if not. What does PRINT MAX 6 2 show?", "options": ["6", "2", "8", "4"], "answer": 0,
         "explain": "6 > 2 is true, so the first list runs and OUTPUT :a gives back 6."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": BIGGER + ["PRINT BIGGER 3 9", "PRINT BIGGER 9 3", "PRINT BIGGER 4 4"],
         "options": ["second, first, same", "first, second, same", "second, second, same", "same, same, same"], "answer": 0,
         "explain": "3 is less than 9, so the second test is true and BIGGER gives second. 9 is more than 3, so the first test gives first. 4 and 4 match neither test, so the default answer, same, is used."},
        {"type": "quiz", "ask": "A function stops as soon as it runs an OUTPUT.", "options": ["True", "False"], "answer": 0,
         "explain": "True. OUTPUT gives the answer back and ends the function. Any lines after it are not read."},
        {"type": "fill", "ask": "Finish the function so MIN gives back the smaller of two numbers. PRINT MIN 8 5 should show 5.",
         "code": ["TO MIN :a :b", "  [[IFELSE]] :a [[<]] :b [OUTPUT :a] [OUTPUT :b]", "END", "PRINT MIN 8 5"], "extra": ["IF", ">"],
         "explain": "If :a is less than :b, then :a is the smaller number, so the first list gives it back. If not, :b is smaller. 8 is not less than 5, so MIN 8 5 gives 5."},
        {"type": "code", "title": "Spot the bug: the wrong answer",
         "html": "<p>This function should give back the <strong>smaller</strong> number. <code>MIN 8 5</code> should be <strong>5</strong> and <code>MIN 2 9</code> should be <strong>2</strong>.</p>"
                 "<p>Press ▶ Run and compare the Output panel with the expected answers. Then fix the function.</p>",
         "starter": ["TO MIN :a :b", "  IFELSE :a > :b [OUTPUT :a] [OUTPUT :b]", "END", "PRINT MIN 8 5", "PRINT MIN 2 9"],
         "hint": "The function gives back the bigger number. It should give back :a when :a is less than :b.",
         "checks": [VALID, reports("MIN", [[[8, 5], 5], [[2, 9], 2], [[4, 4], 4]], "MIN gives the right answers", "MIN 8 5 should give 5. Which list gives back the smaller number?"),
                    out(["5", "2"], "Prints 5, then 2", "The Output panel should show 5, and then 2.")],
         "solution": ["TO MIN :a :b", "  IFELSE :a < :b [OUTPUT :a] [OUTPUT :b]", "END", "PRINT MIN 8 5", "PRINT MIN 2 9"]},
        task({"type": "code", "title": "Your turn: a pass colour",
              "html": "<p>Write the function <code>PASS.COLOUR :score</code>. It gives back <code>green</code> when the score is <strong>50 or more</strong>, and <code>red</code> when it is less than 50.</p>"
                      "<p>The last two lines are done for you. They use your function to choose the pen colour for a score of 72, and draw a square.</p>",
              "starter": ["; Write TO PASS.COLOUR :score here", "", "SETPC PASS.COLOUR 72", "REPEAT 4 [FD 60 RT 90]"],
              "trace": ["SETPC green", "REPEAT 4 [FD 60 RT 90]"],
              "hint": "TO PASS.COLOUR :score, then IFELSE :score >= 50 [OUTPUT \"green] [OUTPUT \"red], then END.",
              "checks": [VALID, proc("PASS.COLOUR", "Has a function PASS.COLOUR that is used", "Write TO PASS.COLOUR :score ... END, and let SETPC use it.", inputs=1, used=1),
                         reports("PASS.COLOUR", [[[72], "green"], [[50], "green"], [[49], "red"], [[0], "red"]], "PASS.COLOUR gives the right colours", "PASS.COLOUR 50 should give green. Is 50 on the edge?"),
                         colour("green", "Draws in green", "The square should be green, because 72 is 50 or more.")],
              "solution": ["TO PASS.COLOUR :score", "  IFELSE :score >= 50 [OUTPUT \"green] [OUTPUT \"red]", "END", "SETPC PASS.COLOUR 72", "REPEAT 4 [FD 60 RT 90]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 4: Nested decisions
L4 = {
    "id": "nested-decisions",
    "title": "Nested Decisions",
    "summary": "Put one decision inside another to choose between three answers, order your tests, and test the boundary values.",
    "steps": [
        {"type": "learn", "title": "A decision inside a decision",
         "html": "<p>What if there are <strong>three</strong> possible answers? An <code>IFELSE</code> only chooses between two. But a list inside an <code>IFELSE</code> can hold another <code>IFELSE</code>. A decision inside a decision is called <strong>nested selection</strong>.</p><!--term-->"
                 "<p>A traffic light is a good example. For the first 30 seconds the light is green. Until 40 seconds it is yellow. After that it is red. Look at the picture. The second question is asked only when the first answer is no.</p>",
         "image": img("logo2-nested-tree.svg", "A decision tree for a traffic light. The first question is :t < 30. If yes, the answer is green. If no, a second question is asked, :t < 40. If yes, the answer is yellow. If no, the answer is red."),
         "code": ["MAKE \"t 35", "IFELSE :t < 30 [SETPC green] [IFELSE :t < 40 [SETPC yellow] [SETPC red]]", "REPEAT 4 [FD 50 RT 90]"],
         "pseudo": ["T ← 35", "IF T < 30", "  THEN", "    CALL PenColour(\"green\")", "  ELSE", "    IF T < 40", "      THEN", "        CALL PenColour(\"yellow\")", "      ELSE", "        CALL PenColour(\"red\")", "    ENDIF", "ENDIF", "FOR Side ← 1 TO 4", "  CALL Forward(50)", "  CALL Right(90)", "NEXT Side"],
         "after": "<ul><li>Try it. The square is yellow.</li><li>35 is not less than 30, so the first answer is no. The second list runs, and it asks again. 35 is less than 40, so the pen turns yellow.</li><li>In pseudocode, each <code>IF</code> has its own <code>ENDIF</code>. The inner one goes first.</li></ul>",
         "terms": [{"word": "Nested selection", "say": "A decision inside another decision.", "eg": "IFELSE ... [IFELSE ... ]", "mark": "[IFELSE"}],
         "cheat": [{"code": "IFELSE :t < 30 [...] [IFELSE :t < 40 [...] [...]]", "say": "A nested decision: three answers."}]},
        {"type": "learn", "title": "Ranges and the order of the tests",
         "html": "<p>Each colour covers a <strong>range</strong> of values: a band with a lowest and a highest value. The picture shows the ranges on a number line.</p><!--term-->"
                 "<p>You can write the same decision as a function with a row of <code>IF</code> lines. Remember that <code>OUTPUT</code> ends the function, so the <strong>order of the tests matters</strong>. Go from the smallest range to the largest. The first test that is true wins.</p>",
         "image": img("logo2-ranges-line.svg", "Ranges on a number line from 0 to 60. Under 30 is green, 30 to 39 is yellow and 40 or more is red. The function tests in order: IF :t < 30 gives green, IF :t < 40 gives yellow, and the last line gives red."),
         "code": LIGHT + ["PRINT LIGHT 10", "PRINT LIGHT 35", "PRINT LIGHT 90"],
         "pseudo": ["FUNCTION Light(T : INTEGER) RETURNS STRING", "  IF T < 30", "    THEN", "      RETURN \"green\"", "  ENDIF", "  IF T < 40", "    THEN", "      RETURN \"yellow\"", "  ENDIF", "  RETURN \"red\"", "ENDFUNCTION", "", "OUTPUT Light(35)"],
         "after": "<ul><li>Try it. The Output panel shows <code>green</code>, <code>yellow</code> and <code>red</code>.</li><li>For 35, the first test is false, and the second is true, so the function gives yellow and ends.</li><li>For 10, the first test is true, so the function gives green and ends. The test <code>:t &lt; 40</code> is also true for 10, but it is never reached.</li></ul>",
         "terms": [{"word": "Range", "say": "A band of values with a lowest and a highest.", "eg": "30 to 39"}],
         "cheat": [{"code": "IF :t < 30 [OUTPUT \"green]", "say": "Test the smallest range first."}]},
        {"type": "learn", "title": "Test the edges",
         "html": "<p>Most mistakes in decisions happen <strong>on the edges</strong>. Is 30 green or yellow? Is 40 yellow or red? A value that sits on the edge of a range is called a <strong>boundary value</strong>.</p><!--term-->"
                 "<p>A good test checks the values on either side of each edge. For <code>LIGHT</code>, test 29 and 30 for the first edge, and 39 and 40 for the second. The picture shows what <code>LIGHT</code> should give. You met test tables in Section 2.</p>",
         "image": img("logo2-boundary-values.svg", "A test table for LIGHT. LIGHT 29 should give green and LIGHT 30 should give yellow, either side of the first edge. LIGHT 39 should give yellow and LIGHT 40 should give red, either side of the second edge. All four got the expected answers."),
         "code": LIGHT + ["PRINT LIGHT 29", "PRINT LIGHT 30", "PRINT LIGHT 39", "PRINT LIGHT 40"],
         "after": "<ul><li>Try it. The answers are <code>green</code>, <code>yellow</code>, <code>yellow</code> and <code>red</code>. They match the table.</li><li>If the first test had been <code>:t &lt;= 30</code>, then <code>LIGHT 30</code> would have given green. Only a boundary test would show it.</li></ul>",
         "terms": [{"word": "Boundary value", "say": "A value on the edge of a range. Test it, and the values next to it.", "eg": "LIGHT 30"}],
         "cheat": [{"code": "PRINT LIGHT 30", "say": "Test a boundary value."}],
         "remember": ["<strong>Nested selection</strong> is a decision inside another decision. It lets you choose between three or more answers.", "A <strong>range</strong> is a band of values. With a row of <code>IF</code> lines, test the smallest range first.",
                      "A <strong>boundary value</strong> is on the edge of a range. Always test it, and the values next to it."]},
        {"type": "quiz", "ask": "Where does the second IFELSE go in a nested decision?", "options": ["Inside one of the two lists of the first IFELSE", "Before the first IFELSE", "In place of the condition", "After the END line"], "answer": 0,
         "explain": "A nested decision is a decision inside a list of another decision. The second question is only asked when that list runs."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": LIGHT + ["PRINT LIGHT 30", "PRINT LIGHT 40", "PRINT LIGHT 5"],
         "options": ["yellow, red, green", "green, yellow, green", "yellow, yellow, green", "red, red, green"], "answer": 0,
         "explain": "30 is not less than 30, but it is less than 40, so it gives yellow. 40 is not less than 40, so it gives red. 5 is less than 30, so it gives green."},
        {"type": "quiz", "ask": "LIGHT changes from green to yellow at 30. Which input is the best test of that edge?", "options": ["30", "5", "75", "1000"], "answer": 0,
         "explain": "A boundary value is on the edge of a range. 30 is the first value that is not green. Testing 29 as well shows both sides of the edge."},
        {"type": "quiz", "ask": "In a row of IF lines that each OUTPUT, the order of the tests does not matter.", "options": ["True", "False"], "answer": 1,
         "explain": "False. The first test that is true ends the function. If a wider range is tested first, it can hide a smaller one."},
        {"type": "fill", "ask": "Finish the nested decision so Logo prints Get ready when :t is 35.",
         "code": ["MAKE \"t 35", "IFELSE :t < 30 [PRINT [Go]] [ [[IFELSE]] :t < 40 [PRINT [Get ready]] [PRINT [Stop]] ]"], "extra": ["IF", "REPEAT"],
         "explain": "35 is not less than 30, so the second list runs. It needs a second question, so it starts with IFELSE. 35 is less than 40, so Logo prints Get ready."},
        {"type": "code", "title": "Spot the bug: the wrong order",
         "html": "<p>This <code>LIGHT</code> function should give <strong>green</strong> for 10, <strong>yellow</strong> for 35 and <strong>red</strong> for 50. Press ▶ Run and read the Output panel.</p>"
                 "<p>Something is in the wrong order. Fix the function.</p>",
         "starter": ["TO LIGHT :t", "  IF :t < 40 [OUTPUT \"yellow]", "  IF :t < 30 [OUTPUT \"green]", "  OUTPUT \"red", "END", "PRINT LIGHT 10", "PRINT LIGHT 35", "PRINT LIGHT 50"],
         "hint": "10 is less than 40, so the first test catches it before the green test is reached. Swap the two IF lines.",
         "checks": [VALID, reports("LIGHT", [[[10], "green"], [[29], "green"], [[30], "yellow"], [[35], "yellow"], [[39], "yellow"], [[40], "red"], [[50], "red"]], "LIGHT gives the right colours", "LIGHT 10 should give green. Test the smallest range first."),
                    out(["green", "yellow", "red"], "Prints green, yellow, red", "The Output panel should show green, yellow and red.")],
         "solution": ["TO LIGHT :t", "  IF :t < 30 [OUTPUT \"green]", "  IF :t < 40 [OUTPUT \"yellow]", "  OUTPUT \"red", "END", "PRINT LIGHT 10", "PRINT LIGHT 35", "PRINT LIGHT 50"]},
        {"type": "code", "title": "Your turn: grade bands",
         "html": "<p>Write the function <code>GRADE.BAND :mark</code>. It gives back one letter:</p>"
                 "<ul><li><code>A</code> for 80 or more</li><li><code>B</code> for 60 to 79</li><li><code>C</code> for 40 to 59</li><li><code>U</code> (ungraded) for less than 40</li></ul>"
                 "<p>Then print <code>GRADE.BAND</code> for 85, 65, 45 and 10, one after the other.</p>",
         "starter": ["; Write TO GRADE.BAND :mark here", "", "; Print the band for 85, 65, 45 and 10", ""],
         "hint": "Use a row of IF lines, from the highest band down: IF :mark >= 80 [OUTPUT \"A], and so on. The last line, OUTPUT \"U, is the default answer.",
         "checks": [VALID, proc("GRADE.BAND", "Has a function GRADE.BAND that is used", "Write TO GRADE.BAND :mark ... END, and use it four times.", inputs=1, used=4),
                    reports("GRADE.BAND", [[[85], "A"], [[80], "A"], [[79], "B"], [[60], "B"], [[59], "C"], [[40], "C"], [[39], "U"], [[0], "U"]], "GRADE.BAND gives the right letters", "Check the boundary values: 80 should give A, 79 should give B, 40 should give C and 39 should give U."),
                    out(["A", "B", "C", "U"], "Prints A, B, C, U", "The Output panel should show A, B, C and U, one per line.")],
         "solution": ["TO GRADE.BAND :mark", "  IF :mark >= 80 [OUTPUT \"A]", "  IF :mark >= 60 [OUTPUT \"B]", "  IF :mark >= 40 [OUTPUT \"C]", "  OUTPUT \"U", "END", "PRINT GRADE.BAND 85", "PRINT GRADE.BAND 65", "PRINT GRADE.BAND 45", "PRINT GRADE.BAND 10"]},
    ],
}

# ---------------------------------------------------------------- Lesson 5: Staying on the screen
L5 = {
    "id": "staying-on-the-screen",
    "title": "Staying on the Screen",
    "summary": "Use XCOR and YCOR to find where the turtle is, test before moving, and look ahead so the turtle never crosses a wall.",
    "steps": [
        {"type": "learn", "title": "Where is the turtle?",
         "html": "<p>To keep the turtle on the screen, the program must know where it is. <code>XCOR</code> reports the turtle's <strong>x</strong> position, from left to right. <code>YCOR</code> reports its <strong>y</strong> position, from bottom to top. Together they are the turtle's <strong>coordinates</strong>.</p><!--term-->"
                 "<p>The middle of the screen is <code>0 0</code>. In this lesson we pretend there are <strong>walls</strong> at 150 and -150 on each side. They are shown in red in the picture. A wall is a <strong>limit</strong>: a number that the turtle must not go past.</p><!--term-->",
         "image": img("logo2-screen-limits.svg", "The screen with the middle at 0 0 and red walls at x = 150, x = -150, y = 150 and y = -150. The turtle is inside the walls at XCOR 30 and YCOR 70. XCOR and YCOR tell you where the turtle is."),
         "code": ["FD 100", "RT 90", "FD 60", "PRINT XCOR", "PRINT YCOR"],
         "pseudo": ["CALL Forward(100)", "CALL Right(90)", "CALL Forward(60)", "OUTPUT XCor", "OUTPUT YCor"],
         "after": "<ul><li>Try it. The Output panel shows <code>60</code> and then <code>100</code>.</li><li>The turtle went up 100, turned right and went 60 along. So it is 60 to the right of the middle and 100 above it.</li></ul>",
         "terms": [{"word": "Coordinates", "say": "Two numbers that give a place on the screen: x then y.", "eg": "PRINT XCOR"},
                   {"word": "Limit", "say": "A number that the turtle must not go past.", "eg": "150"}],
         "cheat": [{"code": "PRINT XCOR", "say": "Show how far right (or left) of the middle the turtle is."}, {"code": "PRINT YCOR", "say": "Show how far above (or below) the middle the turtle is."}]},
        {"type": "learn", "title": "Test before you move",
         "html": "<p>To stop the turtle going past a wall, the program must <strong>check before it moves</strong>. A decision that tests where the turtle is, to keep it inside its limits, is an <strong>edge check</strong>.</p><!--term-->"
                 "<p>This turtle faces right and moves 40 steps at a time. It moves only while <code>XCOR &lt; 100</code>. There is a wall at 100. Look at the picture to see what goes wrong.</p>",
         "image": img("logo2-test-before-move.svg", "Testing before moving can overshoot. The turtle starts at 0 and moves 40 each time while XCOR < 100. At 80 the test is true, so it moves 40 and lands on 120, past the wall at x = 100."),
         "code": ["SETH 90", "REPEAT 6 [IF XCOR < 100 [FD 40]]", "PRINT XCOR"],
         "pseudo": ["CALL Right(90)", "FOR Move ← 1 TO 6", "  IF XCor < 100", "    THEN", "      CALL Forward(40)", "  ENDIF", "NEXT Move", "OUTPUT XCor"],
         "after": "<ul><li>Try it. The Output panel shows <code>120</code>. That is past the wall at 100!</li><li>The turtle moved from 0 to 40, then 80. At 80 the test <code>XCOR &lt; 100</code> is true, so the turtle moved 40 more.</li><li>The test only looked at where the turtle <em>is</em>. It did not look at where it <em>will be</em>.</li></ul>",
         "terms": [{"word": "Edge check", "say": "A decision that tests where the turtle is, to keep it inside its limits.", "eg": "IF XCOR < 100 [FD 40]"}],
         "cheat": [{"code": "IF XCOR < 100 [FD 40]", "say": "Test before moving. It can overshoot the wall."}]},
        {"type": "learn", "title": "Look ahead",
         "html": "<p>The fix is to <strong>look ahead</strong>. Work out where the turtle <em>will be</em> after the move, and test that instead. Add the step to <code>XCOR</code> first: <code>XCOR + 40</code>.</p><!--term-->"
                 "<p>Now the test is <code>XCOR + 40 &lt;= 100</code>. At 80, that is 120, which is more than 100. The test is false, so the turtle stays put.</p>"
                 "<p>With two walls, join two conditions with <code>OR</code>. The turtle is outside if <code>XCOR &gt; 150 OR XCOR &lt; -150</code>.</p>"
                 + grownup("<p>There is a shortcut for two walls. <code>ABS</code> gives a number without its minus sign, so <code>ABS -5</code> is 5. Then <code>ABS XCOR &gt; 150</code> asks about the left and right walls in one question.</p>"),
         "image": img("logo2-look-ahead.svg", "Looking ahead keeps the turtle inside the wall. At 80 the test XCOR + 40 <= 100 asks about 120, which is more than 100, so it is false and the turtle stays at 80. The rule: work out where it will land, then test that."),
         "code": ["SETH 90", "REPEAT 6 [IF XCOR + 40 <= 100 [FD 40]]", "PRINT XCOR", "PRINT XCOR > 150 OR XCOR < -150"],
         "pseudo": ["CALL Right(90)", "FOR Move ← 1 TO 6", "  IF XCor + 40 <= 100", "    THEN", "      CALL Forward(40)", "  ENDIF", "NEXT Move", "OUTPUT XCor", "OUTPUT XCor > 150 OR XCor < -150"],
         "after": "<ul><li>Try it. The Output panel shows <code>80</code> and then <code>false</code>.</li><li>The turtle stopped at 80, inside the wall. The test looked ahead, so it never crossed 100.</li><li>The last line asks if the turtle is outside the walls at 150 and -150. It is not, so the answer is <code>false</code>.</li></ul>",
         "terms": [{"word": "Look ahead", "say": "Test where the turtle will be after a move, not where it is now.", "eg": "XCOR + 40 <= 100", "mark": "XCOR + 40"}],
         "cheat": [{"code": "IF XCOR + 40 <= 100 [FD 40]", "say": "Look ahead: only move if the turtle will still be inside."}, {"code": "XCOR > 150 OR XCOR < -150", "say": "True when the turtle is outside the left or right wall."}],
         "remember": ["<code>XCOR</code> and <code>YCOR</code> are the turtle's <strong>coordinates</strong>. The middle of the screen is <code>0 0</code>.", "A <strong>limit</strong> is a number the turtle must not go past.",
                      "Testing <em>before</em> a move can still overshoot a wall.", "<strong>Look ahead</strong>: add the step first, then test where the turtle will be."]},
        {"type": "quiz", "ask": "Which pair of reporters tells you where the turtle is?", "options": ["XCOR and YCOR", "FD and BK", "PU and PD", "SETH and RT"], "answer": 0,
         "explain": "XCOR reports the x position and YCOR reports the y position. FD, BK, PU, PD, SETH and RT are commands that do something."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["SETH 90", "REPEAT 5 [IF XCOR < 50 [FD 30]]", "PRINT XCOR"],
         "options": ["60", "50", "30", "150"], "answer": 0,
         "explain": "The turtle moves from 0 to 30. 30 is less than 50, so it moves again, to 60. 60 is not less than 50, so it stops. The test did not look ahead, so it ended past 50."},
        {"type": "quiz", "ask": "Checking XCOR < 100 before FD 40 always stops the turtle at or before the wall at 100.", "options": ["True", "False"], "answer": 1,
         "explain": "False. At 80 the test is true, so the turtle moves 40 more and lands on 120. To stay inside, look ahead with XCOR + 40 <= 100."},
        {"type": "quiz", "ask": "The wall is at y = 100 and the turtle is at y = 70, facing up. It wants to move 40. Which test keeps it inside?", "options": ["IF YCOR + 40 <= 100", "IF YCOR < 100", "IF YCOR >= 100", "IF YCOR = 70"], "answer": 0,
         "explain": "Look ahead. After the move the turtle would be at 70 + 40 = 110, which is past the wall. The test YCOR + 40 <= 100 is false, so the turtle stays at 70."},
        {"type": "fill", "ask": "Finish the code so the turtle never goes past x = 100. It should stop at 80.",
         "code": ["SETH 90", "REPEAT 8 [IF XCOR + 40 [[<=]] 100 [FD 40]]", "PRINT XCOR"], "extra": [">", "<"],
         "explain": "The test looks ahead. The turtle moves only if it will still be at 100 or less. It goes 0, 40, 80. Then 80 + 40 is 120, which is more than 100, so it stops."},
        {"type": "code", "title": "Spot the bug: past the wall",
         "html": "<p>This turtle faces up and moves 40 at a time. There is a wall at <strong>y = 100</strong>. The turtle should stop at <strong>80</strong>, inside the wall.</p>"
                 "<p>Press ▶ Run and read the Output panel. Then fix the bug.</p>",
         "starter": ["REPEAT 10 [IF YCOR < 100 [FD 40]]", "PRINT YCOR"],
         "hint": "The test only looks at where the turtle is now. Look ahead: add 40 to YCOR, and test that it is 100 or less.",
         "checks": [VALID, out(["80"], "Prints 80", "The Output panel should show 80. The turtle must stop before the wall at 100."), ends_at(0, 80, "Stops at y = 80", "The turtle should end at y = 80, inside the wall at 100.")],
         "solution": ["REPEAT 10 [IF YCOR + 40 <= 100 [FD 40]]", "PRINT YCOR"]},
        {"type": "code", "title": "Your turn: stop at the wall",
         "html": "<p>The turtle faces right and takes steps of <strong>25</strong>. There is a wall at <strong>x = 100</strong>. It must never go past it.</p>"
                 "<p>Use <code>REPEAT 10</code> and look ahead. The last line prints the x position, which should be <strong>100</strong>.</p>",
         "starter": ["SETH 90", "; Move in steps of 25, but never past x = 100", "; Use REPEAT 10 and look ahead", "PRINT XCOR"],
         "pseudo": ["CALL Right(90)", "FOR Move ← 1 TO 10", "  IF XCor + 25 <= 100", "    THEN", "      CALL Forward(25)", "  ENDIF", "NEXT Move", "OUTPUT XCor"],
         "hint": "REPEAT 10 [IF XCOR + 25 <= 100 [FD 25]]. The turtle goes 25, 50, 75, 100, and then stops.",
         "checks": [VALID, out(["100"], "Prints 100", "The Output panel should show 100. The turtle should reach the wall but not cross it."), ends_at(100, 0, "Stops at x = 100", "The turtle should end at x = 100."),
                    has(r"\bXCOR\s*\+", "Looks ahead by adding to XCOR", "Look ahead: add the step to XCOR in the test, like XCOR + 25 <= 100.")],
         "solution": ["SETH 90", "REPEAT 10 [IF XCOR + 25 <= 100 [FD 25]]", "PRINT XCOR"]},
    ],
}

# ---------------------------------------------------------------- Lesson 6: quiz and Wall bouncer project
WALLS = ["TO WALLS", "  PU SETXY -150 -150 SETH 0 PD", "  REPEAT 4 [FD 300 RT 90]", "  PU HOME PD", "END"]
BOUNCE1 = "REPEAT 25 [FD 10 IF XCOR > 150 OR XCOR < -150 [SETH 360 - HEADING]]"
BOUNCE2 = ["MAKE \"bounces 0", "SETH 60", "REPEAT 100 [", "  FD 10",
           "  IF XCOR > 150 OR XCOR < -150 [SETH 360 - HEADING MAKE \"bounces :bounces + 1]",
           "  IF YCOR > 150 OR YCOR < -150 [SETH 180 - HEADING MAKE \"bounces :bounces + 1]", "]",
           "PRINT SE [Bounces:] :bounces"]
L6 = {
    "id": "section-3-quiz-and-project",
    "title": "Section 3 Quiz and Project: Wall Bouncer",
    "summary": "Check what you know about conditions, AND, OR, NOT, IFELSE and edge checks. Then build a turtle that bounces off the walls of a box and counts its bounces.",
    "steps": [
        {"type": "quiz", "ask": "What does PRINT NOT 5 = 5 show?", "options": ["false", "true", "5", "a mistake"], "answer": 0,
         "explain": "5 = 5 is true. NOT flips it, so the answer is false."},
        {"type": "quiz", "ask": "Which word joins two conditions when both of them must be true?", "options": ["AND", "OR", "NOT", "IFELSE"], "answer": 0,
         "explain": "AND is true only when both conditions are true. OR needs only one, NOT flips an answer, and IFELSE chooses between two lists."},
        {"type": "quiz", "ask": "How many lists of commands does IFELSE need?", "options": ["Two", "One", "Three", "None"], "answer": 0,
         "explain": "IFELSE needs a list for true and a list for false, so two."},
        {"type": "quiz", "ask": "A function gives back green for numbers under 30. Which input is a boundary value to test?", "options": ["30", "7", "75", "1000"], "answer": 0,
         "explain": "A boundary value is on the edge of a range. 30 is the first value that is not under 30, so it is a good test. 29 is worth testing too."},
        {"type": "quiz", "ask": "AND is true when at least one of the conditions is true.", "options": ["True", "False"], "answer": 1,
         "explain": "False. That is what OR does. AND needs both conditions to be true."},
        {"type": "quiz", "ask": "Which word ends an IF in Cambridge pseudocode?", "options": ["ENDIF", "END", "STOP", "NEXT"], "answer": 0,
         "explain": "An IF ends with ENDIF. NEXT ends a FOR loop, and END belongs to Logo."},
        {"type": "learn", "title": "How a bounce works",
         "html": "<p>Now for a project: a <strong>Wall bouncer</strong>. A turtle moves across a box and bounces off the walls, like a ball. First you need to know how a bounce works.</p>"
                 "<p>When a ball hits a wall, it bounces off like light in a mirror. The new heading is a <strong>reflection</strong> of the old one. The picture shows the two rules:</p>"
                 "<ul><li>At a <strong>side wall</strong>, the new heading is <code>360 - HEADING</code>. A heading of 60 becomes 300.</li><li>At the <strong>top or bottom wall</strong>, the new heading is <code>180 - HEADING</code>. A heading of 30 becomes 150.</li></ul>"
                 "<p>You do not need to worry about negative numbers. <code>SETH</code> works them out.</p><!--term-->",
         "image": img("logo2-bounce-mirror.svg", "A bounce mirrors the heading. At a side wall, heading 60 becomes 300, using SETH 360 - HEADING. At the top wall, heading 30 becomes 150, using SETH 180 - HEADING."),
         "code": ["SETH 60", "SETH 360 - HEADING", "PRINT HEADING", "SETH 30", "SETH 180 - HEADING", "PRINT HEADING"],
         "after": "<ul><li>Try it. The Output panel shows <code>300</code> and then <code>150</code>.</li><li>The two rules work for any heading, not just these two.</li></ul>",
         "terms": [{"word": "Reflect", "say": "To bounce off a wall by mirroring the heading.", "eg": "SETH 360 - HEADING", "mark": "360 - HEADING"}],
         "cheat": [{"code": "SETH 360 - HEADING", "say": "Bounce off a side wall."}, {"code": "SETH 180 - HEADING", "say": "Bounce off the top or bottom wall."}]},
        {"type": "learn", "title": "Project: plan the Wall bouncer",
         "html": "<p><strong>Step 1: decompose.</strong> There are three jobs: draw the walls, move and bounce, and print how many bounces there were.</p>"
                 "<p><strong>Step 2: draw the walls.</strong> <code>WALLS</code> draws a box with its middle at <code>0 0</code>. The walls are at 150 and -150, the limits you know from the last lesson. It puts the turtle back in the middle.</p>"
                 "<p><strong>Step 3: move and bounce.</strong> A <code>REPEAT</code> loop moves the turtle 10 steps at a time. After each step, edge checks decide if the turtle has touched a wall. If it has, the heading is reflected.</p>"
                 "<p><strong>Step 4: count.</strong> A variable that goes up by 1 each time something happens is called a <strong>counter</strong>. Each bounce adds 1 to <code>:bounces</code>.</p><!--term-->",
         "image": img("logo2-bounce-plan.svg", "The Wall bouncer plan. 1: WALLS draws the box. 2: a REPEAT 100 loop does FD 10, then reflects the heading with SETH 360 - HEADING at a side wall or SETH 180 - HEADING at the top or bottom, and adds 1 to :bounces for each bounce. 3: PRINT SE [Bounces:] :bounces shows the number of bounces."),
         "code": WALLS + ["WALLS"],
         "after": "<ul><li>Try it. The box appears, and the turtle is back in the middle.</li><li>You will use <code>WALLS</code> in both parts of the project.</li></ul>",
         "terms": [{"word": "Counter", "say": "A variable that goes up by 1 each time something happens.", "eg": "MAKE \"bounces :bounces + 1", "mark": ":bounces + 1"}],
         "cheat": [{"code": "MAKE \"bounces :bounces + 1", "say": "Add 1 to a counter."}]},
        {"type": "fill", "ask": "Finish the line so the turtle bounces off the right wall. It faces 60 and should end up facing 300.",
         "code": ["PU", "SETXY 160 0", "SETH 60", "IF XCOR > 150 [SETH [[360]] - HEADING]", "PRINT HEADING"], "extra": ["180", "90"],
         "explain": "The turtle is past the right wall, so the edge check is true. A side wall mirrors the heading with 360 - HEADING. 360 - 60 is 300."},
        task({"type": "code", "project": True, "title": "Project part 1: bounce off the side walls",
              "html": "<p>The command <code>WALLS</code> is here for you. Now write the bouncing:</p>"
                      "<ol><li>Run <code>WALLS</code>, then turn the turtle to face <strong>60</strong>.</li>"
                      "<li>Use <code>REPEAT 25</code>. Each time round, move <code>FD 10</code>. Then, <strong>if</strong> <code>XCOR</code> is more than 150 <strong>or</strong> less than -150, reflect the heading with <code>SETH 360 - HEADING</code>.</li></ol>"
                      "<p>The turtle will bounce once off the right wall and head back across.</p>",
              "starter": WALLS + ["", "; Draw the walls", "; Face 60", "; REPEAT 25: move 10, and bounce off the side walls", ""],
              "trace": WALLS + ["WALLS", "SETH 60", BOUNCE1],
              "hint": "WALLS, then SETH 60, then REPEAT 25 [FD 10 IF XCOR > 150 OR XCOR < -150 [SETH 360 - HEADING]].",
              "checks": [VALID, has(r"\bXCOR\b", "Tests XCOR", "Use XCOR to find out if the turtle has touched a side wall."),
                         has(r"360\s*-\s*HEADING", "Reflects with 360 - HEADING", "At a side wall, the new heading is 360 - HEADING."),
                         shape("Draws the walls and the turtle's bouncing path", "Your drawing is not the same as the target yet. Press Show outline. Check the heading, the number of repeats and the step size.")],
              "solution": WALLS + ["WALLS", "SETH 60", BOUNCE1]}, outline="on"),
        task({"type": "code", "project": True, "title": "Project part 2: all four walls and a counter",
              "html": "<p>Now make it a real bouncer. Your <code>WALLS</code> command is here. Write the rest:</p>"
                      "<ol><li>Run <code>WALLS</code>. Set <code>:bounces</code> to 0, and face <strong>60</strong>.</li>"
                      "<li>Use <code>REPEAT 100</code>. Move <code>FD 10</code> each time.</li>"
                      "<li>Side walls: if <code>XCOR</code> is more than 150 or less than -150, use <code>SETH 360 - HEADING</code> and add 1 to <code>:bounces</code>.</li>"
                      "<li>Top and bottom walls: if <code>YCOR</code> is more than 150 or less than -150, use <code>SETH 180 - HEADING</code> and add 1 to <code>:bounces</code>.</li>"
                      "<li>At the end, print the bounces with <code>SE</code>.</li></ol>"
                      "<p>The Output panel should show <strong>Bounces: 5</strong>.</p>",
              "starter": WALLS + ["", "; Draw the walls", "; Start the counter at 0 and face 60", "; REPEAT 100: move, bounce, count", "; Print the bounces", ""],
              "trace": WALLS + ["WALLS"] + BOUNCE2,
              "hint": "Put two IF lines inside the REPEAT: one for XCOR with 360 - HEADING, one for YCOR with 180 - HEADING. In each list, also MAKE \"bounces :bounces + 1.",
              "checks": [VALID, has(r"\bYCOR\b", "Tests YCOR as well as XCOR", "Use YCOR to find out if the turtle has touched the top or bottom wall."),
                         has(r"180\s*-\s*HEADING", "Reflects with 180 - HEADING at the top and bottom", "At the top or bottom wall, the new heading is 180 - HEADING."),
                         has(r":\w+\s*\+\s*1", "Adds 1 to a counter", "Add 1 to your counter each time the turtle bounces, like MAKE \"bounces :bounces + 1."),
                         shape("Draws the walls and the turtle's bouncing path", "Your drawing is not the same as the target yet. Press Show outline. Check the heading, the number of repeats and the step size."),
                         out(["Bounces: 5"], "Prints Bounces: 5", "The Output panel should show Bounces: 5. Count a bounce at every wall.")],
              "solution": WALLS + ["WALLS"] + BOUNCE2}, outline="on"),
        {"type": "learn", "title": "Well done, programmer!",
         "html": "<p>You built a program that makes decisions, like a real programmer:</p>"
                 "<ul><li>You asked <strong>conditions</strong> with the six comparison signs, and joined them with <code>AND</code>, <code>OR</code> and <code>NOT</code>.</li><li>You chose between answers with <code>IF</code> and <code>IFELSE</code>, and wrote functions that decide.</li>"
                 "<li>You used <strong>nested selection</strong>, tested <strong>boundary values</strong> and kept the turtle inside its limits with <strong>edge checks</strong>.</li></ul>"
                 "<p>Want more? Make the box a different size, or change the starting heading and see how many bounces you get. In Section 4 you will learn loops that stop when you say.</p>"},
    ],
}

data = {"lessons": [L1, L2, L3, L4, L5, L6]}
(ROOT / "section-3.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote section-3.json:", sum(len(l["steps"]) for l in data["lessons"]), "steps")
