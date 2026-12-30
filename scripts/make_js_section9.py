"""Builds content/js-course/section-9.json (JavaScript Basic, Section 9 Final Project: Quiz Game). Run: python3 scripts/make_js_section9.py
Page mode, with the helpers of make_js_section8.py. Diagrams: make_js_diagrams.py (section_9). Notes: make_js_notes9.py reuses T, ALT,
REM and the game parts here. Key word cards and Remember points approved by Mark 22 Dec 2026. The last lesson has the certificate.
The game is built from parts (DATA, SHOWQ, CHECK, NEXT...), so every lesson and note uses the same code. Ids have 3 letters or fewer,
because of the 33 character limit. TESTS is for the test script (not written to the JSON)."""
import json

import make_js_section2 as s2
from make_js_section8 import (BTN, BTN2, FORM, JC, L, MAX, NOVAR, RUNS, TESTS, T_, act, c, clicks, cond, dt, fill, find, lesson, logs,   # noqa: F401
                              makes, n_items, on, page, predict, ptask, quiz, says, text_is, tool, types, web)

TESTS.clear()   # Section 8 filled it when it was imported

ALT = {
    "plan": "The plan of the quiz game. The question view shows the score, a question, three answer buttons and a Next button. After the last question, the game changes to the end view, which shows the final score and a Play again button. Play again goes back to the question view.",
    "arrays": "Three arrays that go together. Index 0: asks[0] is Capital of Japan?, opts[0] holds Kyoto, Tokyo and Osaka, and right[0] is Tokyo. Index 1: asks[1] is How many legs has a spider?, opts[1] holds 6, 10 and 8, and right[1] is 8.",
    "nested": "How opts[1][2] works. The first number, 1, picks the row for question 1: 6, 10, 8. The second number, 2, picks the item with index 2 in that row, which is 8.",
    "fill": "From the arrays to the page when q is 0. asks[q] goes into the question. opts[q][0], opts[q][1] and opts[q][2] go into the three answer buttons: Kyoto, Tokyo and Osaka.",
    "check": "Checking an answer. The player clicks a button. Is the text on the button equal to right[q]? If yes, add 1 to the score and show Correct! If no, show the right answer.",
    "off": "Why buttons must turn off. Without disabled, three fast clicks on the right answer give 3 points. With btn.disabled = true after the first click, the next clicks do nothing and the score stays at 1.",
    "next": "What the Next button does. First, q++ adds 1 to q. Then comes the test: is q less than asks.length? If yes, showQ() shows the next question. If no, finish() shows the end view.",
    "reset": "Play again resets everything. Before: q is 3, score is 2 and the end view is on the page. After: q is 0, score is 0 and the question view is on the page with question 0.",
    "tests": "A test plan with four tests. All answers right: 3 out of 3. All answers wrong: 0 out of 3. Click the right answer twice: the score goes up once. Play again: the score is 0 and the first question is back.",
    "phone": "Answer buttons on a phone. On the left, small buttons sit close together and are hard to tap. On the right, each button is as wide as the screen with space between them, so they are easy to tap.",
    "remove": "A list with Milk, Eggs and Rice. The code item.remove() runs for Eggs. After that, the list has only Milk and Rice.",
}

T = {t["word"]: t for t in [
    T_("Screen", "One view of the game, such as the question view or the end view.", 'id="end"'),
    T_("Matching arrays", "Arrays where the same index goes together, such as a question and its answer.", "asks[0] and right[0]", "[0]"),
    T_("Array of arrays", "An array where each item is also an array.", "opts[0][1]"),
    T_("Question index", "A variable that says which question is on the page now.", "let q = 0;", "q"),
    T_("Score", "A variable that counts the right answers.", "score++;", "score"),
    T_("Feedback", "A short message that tells the player if the answer was right.", 'out.textContent = "Correct!";', '"Correct!"'),
    T_(".disabled", "Turns a button off (true) or on again (false).", "btn.disabled = true;", ".disabled"),
    T_("Last index", "The index of the last item. It is one less than the length.", "asks.length - 1"),
    T_("Reset", "To put variables back to their start values.", "score = 0;"),
    T_("Test plan", "A list of what you will try and what should happen.", "Click twice: score is 1"),
    T_("Edge case", "An unusual situation that could break your code.", "Every answer is wrong"),
    T_("Remove an element", "<code>.remove()</code> takes an element off the page.", "item.remove();", ".remove()"),
]}

REM = {n: [c(x) for x in pts] for n, pts in {
    1: ["Plan before you code: list the questions, the variables and the screens.", "Keep matching arrays in the same order. Question 0 needs answer 0.",
        "In `opts[0][1]`, the first number picks the question and the second number picks the answer."],
    2: ["Put the code that shows a question in one function. Then you can use it for every question.", "Call the function once at the end of your code, or the page stays empty when it loads."],
    3: ["Compare the answer the player clicked with the right answer, using `===`.", "Turn the answer buttons off after a click. Then nobody can score twice on one question.",
        "Give feedback in words, not only in colour, because some people cannot see the difference."],
    4: ["Add 1 to `q`, then check if there is another question before you show it.", "Turn the answer buttons on again for each new question.",
        "Play again must reset everything: the question index, the score and the screens."],
    5: ["Test with all answers right, all answers wrong and a mix.", "Click fast, click twice and click Next without an answer. The game should not break.",
        "Try the page at phone width. Every button should be easy to read and tap."],
    6: ["Build one small part, test it, then build the next part.", "When something goes wrong, read the error message first. Then check your variables with `console.log`."],
}.items()}

s2.T, s2.ALT, s2.REM, s2.c = T, ALT, REM, c   # learn() and P() from Section 2, with this section's cards
learn, P = s2.learn, s2.P

GONE = FORM + L(".gone {", "  display: none;", "}")
WIDE = FORM + L(".big button {", "  display: block;", "  width: 100%;", "  margin: 12px 0;", "}")
DONE = FORM + L("li {", "  margin: 10px 0;", "}", ".done {", "  color: #166534;", "  text-decoration: line-through;", "}")

# ---------- the parts of the page ----------
ANSWERS = ['<p id="ask"></p>', '<button id="a"></button>', '<button id="b"></button>', '<button id="c"></button>']
SHOW = page("Quiz game", "<h1>Quiz game</h1>", *ANSWERS)
NUMBER = page("Quiz game", "<h1>Quiz game</h1>", '<p id="no"></p>', *ANSWERS)
MARK = page("Quiz game", "<h1>Quiz game</h1>", '<p id="pts">Score: 0</p>', *ANSWERS, '<p id="out"></p>')
GAME = page("Quiz game", "<h1>Quiz game</h1>", '<div id="gm">', '  <p id="pts">Score: 0</p>', *("  " + x for x in ANSWERS), '  <p id="out"></p>', '  <button id="nx">Next</button>', "</div>",
            '<div id="end" class="gone">', '  <p id="sum"></p>', '  <button id="re">Play again</button>', "</div>")
VIEWS = page("Two views", "<h1>Quiz game</h1>", '<div id="gm">', "  <p>The question view</p>", '  <button id="go">Finish</button>', "</div>", '<div id="end" class="gone">', "  <p>The end view</p>", "</div>")
STEPS = page("Next question", "<h1>Quiz game</h1>", '<div id="gm">', '  <p id="ask"></p>', '  <button id="nx">Next</button>', "</div>", '<div id="end" class="gone">', "  <p>The end</p>", '  <button id="re">Play again</button>', "</div>")
PLAIN = page("Console", "<h1>Look at the console</h1>")

# ---------- the parts of the code ----------
ASKS = ["let asks = [", '  "Capital of Japan?",', '  "How many legs has a spider?",', '  "What is the largest planet?",', "];"]
OPTS = ["let opts = [", '  ["Kyoto", "Tokyo", "Osaka"],', '  ["6", "10", "8"],', '  ["Jupiter", "Mars", "Earth"],', "];"]
RIGHT = ["let right =", '  ["Tokyo", "8", "Jupiter"];']
DATA = [*ASKS, *OPTS, *RIGHT]
ABC = [*find("ask", "#ask"), *find("a", "#a"), *find("b", "#b"), *find("c", "#c")]
FEED = [*find("out", "#out"), *find("pts", "#pts")]
VIEW2 = [*find("game", "#gm"), *find("end", "#end")]
ENDS = [*find("nx", "#nx"), *VIEW2, *find("sum", "#sum"), *find("re", "#re")]
TEXTS = ["  ask.textContent = asks[q];", "  a.textContent = opts[q][0];", "  b.textContent = opts[q][1];", "  c.textContent = opts[q][2];"]
LOCK = ["let btns = [a, b, c];", "function lock(off) {", "  for (let btn of btns) {", "    btn.disabled = off;", "  }", "}"]
SHOWQ = ["function showQ() {", *TEXTS, '  out.textContent = "";', "  lock(false);", "}"]
CHECK = ["function check(btn) {", "  let text = btn.textContent;", "  let ans = right[q];", "  let msg = `No, it is ${ans}.`;", "  if (text === ans) {", "    score++;", '    msg = "Correct!";', "  }",
         "  out.textContent = msg;", "  let line = `Score: ${score}`;", "  pts.textContent = line;", "  lock(true);", "}"]
PICKS = ["function pickA() {", "  check(a);", "}", "function pickB() {", "  check(b);", "}", "function pickC() {", "  check(c);", "}", *on("a", "click", "pickA"), *on("b", "click", "pickB"), *on("c", "click", "pickC")]
NEXT = ["function next() {", "  q++;", "  if (q < asks.length) {", "    showQ();", "  } else {", "    finish();", "  }", "}"]
FINISH = ["function finish() {", "  let n = asks.length;", "  let msg = `You got ${score}`;", "  msg += ` out of ${n}.`;", "  sum.textContent = msg;", '  game.classList.add("gone");', '  end.classList.remove("gone");', "}"]
AGAIN = ["function again() {", "  q = 0;", "  score = 0;", '  pts.textContent = "Score: 0";', '  end.classList.add("gone");', '  game.classList.remove("gone");', "  showQ();", "}"]
STATE = ["let q = 0;", "let score = 0;"]


def game(show=SHOWQ, check=CHECK, data=DATA):
    """The whole game. show and check can be swapped for other versions."""
    return L("// 1. The questions", *data, "// 2. The variables", *STATE, "// 3. Find the elements", *ABC, *FEED, *ENDS, "// 4. The functions", *LOCK, *show, *check, *NEXT, *FINISH, *AGAIN,
             "// 5. The clicks", *PICKS, *on("nx", "click", "next"), *on("re", "click", "again"), "// 6. Start", "showQ();")


# ---------- checks ----------
def go(seq, *checks):
    """For TESTS: clicks these buttons in this order (letters and spaces: "b nx c")."""
    ids = ["#" + x for x in seq.split()]
    return {"type": "click_then", "click": ids[0], "rounds": [{"click": x} for x in ids[1:]], "checks": list(checks)}


def turns(seq, did, must, *checks):
    """For Submit: the same, with a label and a fail message."""
    g = go(seq, *checks)
    return clicks(g["click"], 1, did, must, g["checks"], rounds=g["rounds"])


def shown(sel, yes=True):
    return {"type": "dom_style", "selector": sel, "prop": "display", "is": "block" if yes else "none"}


def off(n, sel="button"):
    return n_items(f"{sel}:disabled", n)


def filled(sel, what):
    return {"type": "dom_text", "selector": sel, "label": f"When the page loads, {what} has text", "fail": f"When the page loads, {what} is empty. Call <code>showQ();</code> at the end of your code."}


START = [dt("#ask", "Capital of Japan?"), dt("#a", "Kyoto"), dt("#b", "Tokyo"), dt("#c", "Osaka")]

lessons = [
 lesson("plan-the-game", "Plan the Game", "Decide what your quiz game needs before you write the code.",
  web(learn("Plan before you code",
        P("In this section, you build a quiz game. It uses everything you have learned: arrays, functions, decisions and clicks.",
          "Coders make a plan first. Start with what the player sees. Our game has two views, and only one is on the page at a time.*",
          "Then list the variables. The game must know which question it is on, and how many answers were right.",
          "To change the view, switch a class. The class `gone` hides an element."),
        ["Screen"], None,
        ["Try it and press Run. You see the question view. The end view is hidden.", "Click `Finish`. The first view gets the class `gone`, and the end view loses it.", "Open the `styles.css` tab. The rule for `.gone` has only one line: `display: none;`"],
        ("js-quiz-plan", "plan"), [('end.classList.remove("gone");', "Shows a view that was hidden."), ('game.classList.add("gone");', "Hides a view.")]),
      VIEWS, L(*find("btn", "#go"), *VIEW2, "function finish() {", '  game.classList.add("gone");', '  end.classList.remove("gone");', "}", *on("btn", "click", "finish")), GONE,
      test=[shown("#gm"), shown("#end", False), go("go", shown("#gm", False), shown("#end"))]),
  web(learn("Put the questions in arrays",
        P("Each question has a text, three answers and one right answer. We keep them in three arrays.",
          "The arrays match: index 0 is the first question in all three.*",
          "Each question has three answers. So each item in `opts` is an array of its own.*",
          "Use two pairs of square brackets to get one answer out."),
        ["Matching arrays", "Array of arrays"], None,
        ["Try it and press Run. The console shows question 1, its right answer and its first answer.", "Change `opts[1][0]` to `opts[1][2]` and run it again. Now you get `8`.", "The answers are strings, even `\"8\"`. The text on a button is always a string, so this makes them easy to compare."],
        ("js-matching-arrays", "arrays"), [("asks[1]", "The text of question 1."), ("opts[1][0]", "Question 1, answer 0."), ("right[1]", "The right answer to question 1.")]),
      PLAIN, L(*DATA, "console.log(asks[1]);", "console.log(right[1]);", "console.log(opts[1][0]);"), test=[logs("How many legs has a spider?", "8", "6")]),
  learn("Two numbers, one answer", P("Read `opts[1][2]` from left to right.", "`opts[1]` is the row for question 1. It is a whole array.", "`[2]` then picks the item with index 2 from that row.", "Remember that every index starts at 0."),
        pic=("js-array-of-arrays", "nested"), cheat=[("opts[1]", "All the answers to question 1, as an array.")], rem=1),
  quiz("asks[2] holds a question. Where is its right answer?", ["right[2]", "right[3]", "opts[2]", "right[0]"], "The arrays match, so the same index goes together. opts[2] holds all three answers, not only the right one."),
  predict(PLAIN, L("let opts = [", '  ["Rome", "Paris"],', '  ["5", "7"],', "];", "console.log(opts[1][0]);", "console.log(opts[0][1]);"), ["5, then Paris", "Rome, then 7", "Paris, then 5", "7, then Rome"],
          "The first number picks the row. Row 1, item 0 is 5. Row 0, item 1 is Paris.", "Predict what the console shows. Then run the code to check.", [logs("5", "Paris")]),
  fill("Show the first question, its right answer and its last answer.", L('let asks = ["2 + 2?"];', 'let opts = [', '  ["3", "5", "4"],', '];', 'let right = ["4"];', "let q = [[0]];", "console.log(asks[q]);", "console.log([[right]][q]);", "let last = [[2]];", "console.log(opts[q][last]);"), ["1", "3", "answer"],
       "The first item has index 0. With three answers, the last one has index 2."),
  ptask("Spot the bug: mixed-up answers", P("The code shows each question with its right answer, but the answers do not match. Fix the array `right`."), PLAIN,
        L("let asks = [", '  "Red and yellow make?",', '  "Blue and yellow make?",', '  "Red and blue make?",', "];", "let right =", '  ["green", "purple", "orange"];', "for (let i = 0; i < 3; i++) {", "  console.log(asks[i]);", "  console.log(right[i]);", "}"),
        "Red and yellow paint make orange, so orange must have index 0.", [says("Red and yellow make?", "orange", "Blue and yellow make?", "green", "Red and blue make?", "purple"), RUNS],
        L("let asks = [", '  "Red and yellow make?",', '  "Blue and yellow make?",', '  "Red and blue make?",', "];", "let right =", '  ["orange", "green", "purple"];', "for (let i = 0; i < 3; i++) {", "  console.log(asks[i]);", "  console.log(right[i]);", "}")),
  ptask("Your turn: add a question", P("Add a third question to the game. The question is `What is 5 + 4?`. The answers are `8`, `9` and `10`, in this order. The right answer is `9`. Write the answers as strings. The loop at the end is given. It shows every question."), PLAIN,
        L("let asks = [", '  "Capital of Japan?",', '  "How many legs has a spider?",', "];", "let opts = [", '  ["Kyoto", "Tokyo", "Osaka"],', '  ["6", "10", "8"],', "];", "let right = [", '  "Tokyo",', '  "8",', "];", "", "// Given: shows every question", "for (let i = 0; i < 3; i++) {", "  console.log(asks[i]);", '  console.log(opts[i].join(" "));', "  console.log(right[i]);", "}"),
        "Add one new line to each of the three arrays, just before the ]; that closes it. In opts, the new line is an array.",
        [says("What is 5 + 4?", "8 9 10", "9"), cond("[\"'`]9[\"'`]\\s*,?\\s*\\]\\s*;?\\s*(//[^\\n]*\\s*)?for", "The right answer is the string \"9\"", "Put <code>\"9\"</code> at the end of <code>right</code>, in quote marks."), RUNS],
        L("let asks = [", '  "Capital of Japan?",', '  "How many legs has a spider?",', '  "What is 5 + 4?",', "];", "let opts = [", '  ["Kyoto", "Tokyo", "Osaka"],', '  ["6", "10", "8"],', '  ["8", "9", "10"],', "];", "let right = [", '  "Tokyo",', '  "8",', '  "9",', "];", "", "// Given: shows every question", "for (let i = 0; i < 3; i++) {", "  console.log(asks[i]);", '  console.log(opts[i].join(" "));', "  console.log(right[i]);", "}"))),

 lesson("show-the-first-question", "Show the First Question", "Take a question from the arrays and put it on the page.",
  web(learn("From the arrays to the page",
        P("Look at `index.html`. The question and the three buttons are empty. Your code fills them.",
          "The variable `q` holds the index of the question on the page. It starts at 0.*",
          "A button has text too, so `textContent` works for the question and for the buttons."),
        ["Question index"], None,
        ["Try it and press Run. The first question and its three answers are on the page.", "Change `let q = 0;` to `let q = 2;` and run it again. One small change shows a different question.", "The buttons do nothing yet. That comes in the next lesson."],
        ("js-fill-question", "fill"), [("asks[q]", "The text of the question on the page now."), ("a.textContent = opts[q][0];", "Puts the first answer on button a.")]),
      SHOW, L(*DATA, "let q = 0;", *ABC, *(x.strip() for x in TEXTS)), test=START),
  web(learn("One function for every question",
        P("The game shows many questions, one after another. Do not write these lines again for each one.",
          "Put them in a function called `showQ`. It always shows question number `q`.",
          "A function does not run until you call it. So the last line of the code is `showQ();`"),
        (), None,
        ["Try it and press Run. The page looks the same as before, but now one short line shows a question.", "Put `//` in front of the last line, `showQ();`, and run it again. The page has no question and no error."],
        None, [("showQ();", "Shows question number q.")], rem=2),
      SHOW, L(*DATA, "let q = 0;", *ABC, "function showQ() {", *TEXTS, "}", "showQ();"), test=START),
  quiz("The question and the buttons are empty when the page loads. There is no error. What is the most likely reason?", ["showQ() is never called", "q starts at 0", "The array has too many questions", "The buttons have ids"], "A function that is never called does nothing, and JavaScript does not see that as an error."),
  predict(PLAIN, L('let asks =', '  ["One?", "Two?", "Six?"];', "let q = 1;", "function showQ() {", "  console.log(asks[q]);", "}", "showQ();", "q++;", "showQ();"), ["Two?, then Six?", "One?, then Two?", "Two?, then Two?", "Six?, then One?"],
          "q starts at 1, which is the second question. After q++, it is 2, which is the third.", "Predict what the console shows. Then run the code to check.", [logs("Two?", "Six?")]),
  fill("Write the function that shows a question with two answers.", L("[[function]] showQ() {", "  ask.textContent = [[asks]][q];", "  a.textContent = opts[q][0];", "  b.[[textContent]] = [[opts]][q][1];", "}", "[[showQ]]();"), ["value", "let", "right"],
       "asks holds the questions and opts holds the answers. Buttons use textContent, not value. The last line calls the function."),
  ptask("Spot the bug: strange answers", P("The buttons should say `Kyoto`, `Tokyo` and `Osaka`. Now they show answers from three different questions. Fix the three lines."), SHOW,
        L(*DATA, "let q = 0;", *ABC, "function showQ() {", TEXTS[0], "  a.textContent = opts[0][q];", "  b.textContent = opts[1][q];", "  c.textContent = opts[2][q];", "}", "showQ();"), "The first number picks the question, and the second number picks the answer. Which one should be q?",
        [text_is("#a", "Button a", "Kyoto"), text_is("#b", "Button b", "Tokyo"), text_is("#c", "Button c", "Osaka"), RUNS], L(*DATA, "let q = 0;", *ABC, "function showQ() {", *TEXTS, "}", "showQ();")),
  ptask("Your turn: show the question", P("Write the function `showQ`. It shows the question and the three answers for number `q`. It also shows which question it is in the paragraph with the id `no`, like this: `Question 1 of 3`. Players count from 1, so use `q + 1`. Call the function at the end."), NUMBER,
        L(*DATA, "let q = 0;", *ABC, *find("no", "#no"), "", "// Write showQ()", "", "// Call it"), "Make two variables first: let n = q + 1; and let all = asks.length; Then build the text with a template string.",
        [makes("showQ"), text_is("#no", "The paragraph no", "Question 1 of 3"), text_is("#ask", "The question", "Capital of Japan?"), text_is("#a", "Button a", "Kyoto"), text_is("#b", "Button b", "Tokyo"), text_is("#c", "Button c", "Osaka"),
         cond("asks\\s*\\[\\s*q\\s*\\]", "Uses asks[q]", "Use <code>asks[q]</code>, so that the function works for every question."), NOVAR, RUNS],
        L(*DATA, "let q = 0;", *ABC, *find("no", "#no"), "function showQ() {", "  let n = q + 1;", "  let all = asks.length;", "  let msg = `Question ${n} of `;", "  msg += all;", "  no.textContent = msg;", *TEXTS, "}", "showQ();"))),

 lesson("check-the-answer", "Check the Answer and Keep Score", "Find out if the player is right, and count the points.",
  web(learn("Right or wrong?",
        P("Each answer button has its own click. All three do the same job, so they share one function, `check`.",
          "`pickA` calls `check(a)`. This gives the function the button that was clicked.",
          "Now compare the text on the button with the right answer. If they are the same, add a point.*",
          "Always tell the player what happened.*"),
        ["Score", "Feedback"], None,
        ["Try it and press Run. Click `Kyoto`, and then click `Tokyo`.", "`ans` is the right answer to this question. `msg` starts as the message for a wrong answer. If the answer is right, the `if` changes it.", "Click `Tokyo` again and again. The score goes up each time. That is not fair! The next step fixes it."],
        ("js-check-answer", "check"), [("let ans = right[q];", "The right answer to the question on the page."), ("text === ans", "True if the player clicked the right answer."), ("check(a);", "Checks the text on button a.")]),
      MARK, L(*DATA, *STATE, *ABC, *FEED, "function showQ() {", *TEXTS, "}", *CHECK[:-2], "}", *PICKS, "showQ();"),
      test=[*START, go("a", dt("#out", "No, it is Tokyo."), dt("#pts", "Score: 0")), go("b b b", dt("#out", "Correct!"), dt("#pts", "Score: 3"))]),
  web(learn("One click is enough",
        P("After the first answer, the buttons should stop working. Every button has a property called `disabled`.*",
          "`true` turns the button off, and `false` turns it on again. A button that is off looks grey, and clicks do nothing.",
          "The game has three buttons, so keep them in an array and use a loop. The function `lock` turns all of them off or on."),
        [".disabled"], None,
        ["Try it and press Run. Click the button a few times. The number stops at 1.", "Change `true` to `false` and run it again. Now every click counts."],
        ("js-disabled", "off"), [("btn.disabled = true;", "Turns the button off."), ("lock(true);", "Turns all the answer buttons off.")], rem=3),
      BTN, L("let n = 0;", *BTN2, "function add() {", "  n++;", "  out.textContent = n;", "  btn.disabled = true;", "}", *on("btn", "click", "add")), test=[off(0), {"type": "click_then", "click": "#go", "times": 4, "checks": [dt("#out", "1"), off(1)]}]),
  quiz("Why does the game turn off all three buttons after an answer?", ["So that the player gets only one try at each question", "So that the page loads faster", "So that the score goes back to 0", "So that the text on the buttons changes"], "If the buttons still work, the player can click until the answer is right, or click the right answer again for more points."),
  predict(PLAIN, L("let score = 0;", 'let right = "8";', "function check(text) {", "  if (text === right) {", "    score++;", "  }", "  console.log(score);", "}", 'check("6");', 'check("8");', "check(8);"), ["0, then 1, then 1", "0, then 1, then 2", "1, then 2, then 3", "0, then 0, then 1"],
          "The first answer is wrong. The second is right. The third is the number 8, and === says that a number and a string are not the same.", "Predict what the console shows. Then run the code to check.", [logs("0", "1", "1")]),
  fill("Add a point for a right answer, then turn the button off.", L("function check(btn) {", "  let text = btn.textContent;", '  let msg = "Wrong";', "  if (text [[===]] right[q]) {", "    [[score]]++;", '    msg = [["Correct!"]];', "  }", "  out.textContent = msg;", "  btn.disabled = [[true]];", "}"), ["=", "false", "q"],
       "=== compares two values. A disabled button is a button that is off, so the value is true."),
  ptask("Spot the bug: 8 is never right", P("A click on `8` should show `Correct!`, but the game says that it is wrong. Fix the line with the right answer."), MARK,
        L('let answers = ["6", "10", "8"];', "let right = 8;", *ABC, *find("out", "#out"), 'ask.textContent = "Spider legs?";', "a.textContent = answers[0];", "b.textContent = answers[1];", "c.textContent = answers[2];", "function check() {", '  let msg = "Wrong";', "  if (c.textContent === right) {", '    msg = "Correct!";', "  }", "  out.textContent = msg;", "}", *on("c", "click", "check")),
        "textContent is always a string. What type is the value in right?", [clicks("#c", 1, "the checker clicks `8`", "the paragraph must say `Correct!`", dt("#out", "Correct!")), cond("===", "Still uses ===", "Keep <code>===</code>. Change the value in <code>right</code> instead."), RUNS],
        L('let answers = ["6", "10", "8"];', 'let right = "8";', *ABC, *find("out", "#out"), 'ask.textContent = "Spider legs?";', "a.textContent = answers[0];", "b.textContent = answers[1];", "c.textContent = answers[2];", "function check() {", '  let msg = "Wrong";', "  if (c.textContent === right) {", '    msg = "Correct!";', "  }", "  out.textContent = msg;", "}", *on("c", "click", "check"))),
  ptask("Your turn: check the answer", "<p>Write the function <code>check(btn)</code>. The clicks and the function <code>lock</code> are given.</p><ul><li>If the text on the button is the right answer, add 1 to <code>score</code> and show <code>Correct!</code> in <code>out</code>.</li>"
        "<li>If not, show the right answer, like this: <code>No, it is Tokyo.</code></li><li>Show the score in <code>pts</code>, like this: <code>Score: 1</code>.</li><li>Turn all three buttons off with <code>lock(true);</code></li></ul>", MARK,
        L(*DATA, *STATE, *ABC, *FEED, *LOCK, "function showQ() {", *TEXTS, "}", "", "// Write check(btn)", "", "// Given: the clicks", *PICKS, "showQ();"), "Start with let text = btn.textContent; and compare it with right[q]. Put each message in a variable before you show it.",
        [makes("check", "btn"), turns("b", "the checker clicks `Tokyo`", "the page must say `Correct!` and `Score: 1`", dt("#out", "Correct!"), dt("#pts", "Score: 1")), turns("a", "the checker clicks `Kyoto`", "the page must say `No, it is Tokyo.` and `Score: 0`", dt("#out", "No, it is Tokyo."), dt("#pts", "Score: 0")),
         turns("b b b", "the checker clicks `Tokyo` three times", "the page must still say `Score: 1`", dt("#pts", "Score: 1")), turns("c", "the checker clicks `Osaka`", "all three buttons must be off", off(3)), NOVAR, RUNS],
        L(*DATA, *STATE, *ABC, *FEED, *LOCK, "function showQ() {", *TEXTS, "}", *CHECK, *PICKS, "showQ();"))),

 lesson("next-question-and-end-screen", "Next Question and End Screen", "Move through the questions, show the final score and play again.",
  web(learn("Is there another question?",
        P("The Next button adds 1 to `q`. But what happens after the last question?",
          "This quiz has 3 questions, so `asks.length` is 3. The last question has index 2.*",
          "So test `q` before you use it. While `q` is less than `asks.length`, there is a question to show. If not, the game is over."),
        ["Last index"], None,
        ["Try it and press Run. Click `Next` until you see the end view.", "Add a question to `asks` and run it again. The rest of the code stays the same, because it uses `asks.length` and not the number 3."],
        ("js-next-question", "next"), [("q < asks.length", "True if there is a question number q."), ("asks.length - 1", "The index of the last question.")]),
      STEPS, L(*ASKS, "let q = 0;", *find("ask", "#ask"), *find("nx", "#nx"), *VIEW2, "function showQ() {", TEXTS[0], "}", "function finish() {", *FINISH[-3:], *NEXT, *on("nx", "click", "next"), "showQ();"), GONE,
      test=[START[0], go("nx nx", dt("#ask", "What is the largest planet?"), shown("#gm")), go("nx nx nx", shown("#gm", False), shown("#end"))]),
  web(learn("Play again",
        P("At the end, `q` is 3 and the player has a score. A new game must start from the beginning.*",
          "Three things have to change: the variables, the views and the question. If you forget one, the second game goes wrong.",
          "In the full game, `showQ` also makes the feedback empty and turns the answer buttons on again with `lock(false)`."),
        ["Reset"], None,
        ["Try it and press Run. Click `Next` until the end, and then click `Play again`.", "Put `//` in front of `q = 0;` and run it again. After `Play again`, the question is blank, because `q` is still 3."],
        ("js-play-again", "reset"), [("q = 0;", "Back to the first question."), ("again();", "Starts a new game.")], rem=4),
      STEPS, L(*ASKS, "let q = 0;", *find("ask", "#ask"), *find("nx", "#nx"), *find("re", "#re"), *VIEW2, "function showQ() {", TEXTS[0], "}", "function finish() {", *FINISH[-3:], *NEXT, "function again() {", "  q = 0;", *AGAIN[4:], *on("nx", "click", "next"), *on("re", "click", "again"), "showQ();"), GONE,
      test=[go("nx nx nx re", START[0], shown("#gm"), shown("#end", False)), go("nx nx nx re nx", dt("#ask", "How many legs has a spider?"))]),
  quiz("A quiz has 5 questions in the array asks. What is the index of the last question?", ["4", "5", "6", "0"], "The first index is 0, so the last one is the length minus 1: 5 - 1 = 4."),
  predict(BTN, L('let asks =', '  ["One?", "Two?", "Six?"];', "let q = 0;", *find("btn", "#go"), "function next() {", "  q++;", "  if (q < asks.length) {", "    console.log(asks[q]);", "  } else {", '    console.log("The end");', "  }", "}", *on("btn", "click", "next")),
          ["Two?, then Six?, then The end", "One?, then Two?, then Six?", "Two?, then Six?, then undefined", "One?, then Two?, then The end"], "q changes before the test. So the clicks use 1, 2 and 3, and 3 is not less than the length.",
          "Someone clicks the button three times. Predict what the console shows. Then run the code and click three times to check.", [{"type": "click_then", "click": "#go", "times": 3, "checks": [logs("Two?", "Six?", "The end")]}]),
  fill("Start a new game.", L("function again() {", "  q = [[0]];", "  [[score]] = 0;", '  end.classList.[[add]]("gone");', '  game.classList.remove("gone");', "  [[showQ]]();", "}"), ["1", "remove", "finish"],
       "The first question has index 0. The end view gets the class gone, so it is hidden. showQ puts the first question on the page."),
  ptask("Spot the bug: a blank question", P("After the third question, the end view should appear. Now there is a blank question first. Fix the test in `next`."), STEPS,
        L(*ASKS, "let q = 0;", *find("ask", "#ask"), *find("nx", "#nx"), *VIEW2, "function showQ() {", TEXTS[0], "}", "function finish() {", *FINISH[-3:], "function next() {", "  q++;", "  if (q <= asks.length) {", *NEXT[3:], *on("nx", "click", "next"), "showQ();"), "When q is 3, there is no question number 3. The test must be false at that moment.",
        [turns("nx nx", "the checker clicks Next twice", "the third question must be on the page", dt("#ask", "What is the largest planet?"), shown("#gm")), turns("nx nx nx", "the checker clicks Next three times", "the end view must be on the page", shown("#end"), shown("#gm", False)), RUNS],
        L(*ASKS, "let q = 0;", *find("ask", "#ask"), *find("nx", "#nx"), *VIEW2, "function showQ() {", TEXTS[0], "}", "function finish() {", *FINISH[-3:], *NEXT, *on("nx", "click", "next"), "showQ();"), css=GONE),
  ptask("Your turn: finish the game", "<p>The game can show a question and check an answer. Now write the last three functions. The clicks are given.</p><ul><li><code>next()</code>: add 1 to <code>q</code>. If there is another question, call <code>showQ()</code>. If not, call <code>finish()</code>.</li>"
        "<li><code>finish()</code>: show the result in <code>sum</code>, like this: <code>You got 2 out of 3.</code> Then hide <code>game</code> and show <code>end</code>.</li>"
        "<li><code>again()</code>: reset <code>q</code> and <code>score</code>, and show <code>Score: 0</code> in <code>pts</code>. Then hide <code>end</code>, show <code>game</code> and call <code>showQ()</code>.</li></ul>", GAME,
        L(*DATA, *STATE, *ABC, *FEED, *ENDS, *LOCK, *SHOWQ, *CHECK, "", "// Write next()", "", "// Write finish()", "", "// Write again()", "", "// Given: the clicks", *PICKS, *on("nx", "click", "next"), *on("re", "click", "again"), "showQ();"),
        "Write next() first and test it. In finish(), build the text in two steps: let msg = `You got ${score}`; and then msg += ` out of ${n}.`; To hide a view, add the class gone.",
        [turns("b nx", "the checker answers and clicks Next", "the second question must be on the page", dt("#ask", "How many legs has a spider?"), dt("#out", ""), off(0)),
         turns("b nx c nx b nx", "the checker gives two right answers and one wrong one", "the end view must say `You got 2 out of 3.`", dt("#sum", "You got 2 out of 3."), shown("#end"), shown("#gm", False)),
         turns("b nx c nx a nx re", "the checker plays to the end and clicks Play again", "the first question and `Score: 0` must be on the page", START[0], dt("#pts", "Score: 0"), shown("#gm"), shown("#end", False), off(0)),
         turns("b nx c nx a nx re b nx a nx b nx", "the checker plays a second game with one right answer", "the end view must say `You got 1 out of 3.`", dt("#sum", "You got 1 out of 3."), shown("#end")), NOVAR, RUNS],
        L(*DATA, *STATE, *ABC, *FEED, *ENDS, *LOCK, *SHOWQ, *CHECK, *NEXT, *FINISH, *AGAIN, *PICKS, *on("nx", "click", "next"), *on("re", "click", "again"), "showQ();"), css=GONE)),

 lesson("test-your-game", "Test Your Game", "Try to break your game, so that your players do not.",
  web(learn("Make a test plan",
        P("Your game works when you play it nicely. But players do unexpected things. Test it before you share it.",
          "Write down what you will do and what should happen. Then do it, and compare.*",
          "The example below is the whole game. Use it to try the four tests in the picture."),
        ["Test plan"], None,
        ["Try it and press Run. Play with all answers right: `Tokyo`, `8` and `Jupiter`. You should get 3 out of 3.", "Play again with all answers wrong. You should get 0 out of 3.", "Click a right answer twice. The score must go up only once.",
         "The comments with numbers split the code into six parts. This makes a long program easier to read."],
        ("js-test-plan", "tests"), [("// 1. The questions", "A comment that names a part of the program.")]),
      GAME, game(), GONE,
      test=[go("b nx c nx a nx", dt("#sum", "You got 3 out of 3.")), go("a nx a nx b nx", dt("#sum", "You got 0 out of 3.")), go("b b", dt("#pts", "Score: 1")), go("b nx c nx a nx re", START[0], dt("#pts", "Score: 0"))]),
  web(learn("Think of the unusual",
        P("Some situations do not happen often, so it is easy to forget them.*",
          "What if every answer is wrong? What if someone clicks Next without an answer? Test these too.",
          "This function picks a message for the end view. Two edge cases get a message of their own: no points and full points."),
        ["Edge case"], None,
        ["Try it and press Run. The console shows the messages for 0, 2 and 3 points.", "`return` ends the function. So the last line runs only if both tests are false.", "A test with only 2 points would miss two of the three messages."],
        None, [("if (n === 0)", "Tests for the edge case with no points.")]),
      PLAIN, L("let all = 3;", "function endMsg(n) {", "  if (n === 0) {", '    return "Try again!";', "  }", "  if (n === all) {", '    return "Perfect!";', "  }", '  return "Well done!";', "}", "console.log(endMsg(0));", "console.log(endMsg(2));", "console.log(endMsg(3));"), test=[logs("Try again!", "Well done!", "Perfect!")]),
  web(learn("Try it on a small screen",
        P("Many people will play on a phone. Make your browser window narrow, or open the page on a real phone.",
          "Can you read every answer? Can you tap each button without hitting the one next to it?",
          "Here, the class `big` makes the answer buttons as wide as the page, with space between them."),
        (), None,
        ["Try it and press Run. Click `Change size` a few times and compare the two versions.", "Open the `styles.css` tab to see the rule for `.big button`. In the final project you can use the same idea with `classList.add`."],
        ("js-phone-width", "phone"), [('box.classList.add("big");', "Gives the box the class for wide buttons.")], rem=5),
      page("Buttons", "<h1>Capital of Japan?</h1>", '<div id="box">', "  <button>Kyoto</button>", "  <button>Tokyo</button>", "  <button>Osaka</button>", "</div>", '<p><button id="go">Change size</button></p>'),
      L(*find("btn", "#go"), *find("box", "#box"), "function change() {", '  box.classList.toggle("big");', "}", *on("btn", "click", "change")), WIDE, test=[go("go", {"type": "dom_class", "selector": "#box", "has": "big"}, {"type": "dom_style", "selector": "#box button", "prop": "display", "is": "block"})]),
  quiz("Which of these is an edge case for the quiz game?", ["A player clicks Next before choosing an answer", "A player reads the first question", "The game shows three answer buttons", "The score goes up after a right answer"], "An edge case is unusual. The other three happen in every normal game."),
  quiz("On a phone, two answer buttons are tiny and almost touch. What is the best fix?", ["Make the buttons bigger, with space between them", "Make the text on the buttons smaller to free up room", "Put the two buttons closer to each other", "Ask people to zoom in before they answer"], "Big buttons with space between them are easy to tap. Small text makes the problem worse."),
  predict(PLAIN, L("let all = 3;", "function endMsg(n) {", '  let msg = "Good";', "  if (n === all) {", '    msg = "Perfect";', "  }", "  return msg;", "}", "console.log(endMsg(3));", "console.log(endMsg(0));"), ["Perfect, then Good", "Good, then Good", "Perfect, then Perfect", "Good, then Perfect"],
          "With 0 points, the test is false, so the message is still Good. That is an edge case that this function forgot.", "Predict what the console shows. Then run the code to check.", [logs("Perfect", "Good")]),
  fill("Turn off Next until there is an answer.", L("function showQ() {", "  ask.textContent = asks[q];", "  nx.[[disabled]] = [[true]];", "}", "function check(btn) {", "  lock(true);", "  nx.disabled = [[false]];", "}"), ["textContent", "off", "null"],
       "A new question has no answer yet, so Next is off. After an answer, it is on again."),
  ptask("Spot the bug: two points for one question", P("A tester found a problem: click a wrong answer first and then the right one, and you still get a point. Only the clicked button turns off. Fix one line in `check`, so that all three buttons turn off."), GAME,
        game(check=[*CHECK[:-2], "  btn.disabled = true;", "}"]), "The function lock is already in the code. What does lock(true) do?",
        [turns("a b", "the checker clicks `Kyoto` and then `Tokyo`", "the page must say `Score: 0`", dt("#pts", "Score: 0"), dt("#out", "No, it is Tokyo.")), turns("b", "the checker clicks `Tokyo`", "all three buttons must be off", off(3, "#gm button:not(#nx)")),
         turns("b nx c", "the checker answers two questions", "the page must say `Score: 2`", dt("#pts", "Score: 2")), RUNS], game(), css=GONE),
  ptask("Your turn: Next must wait", P("Test the game: click Next three times without an answer. You can skip the whole quiz! Change the game, so that Next is off when a new question appears, and on again after an answer. You need one new line in `showQ` and one in `check`."), GAME,
        game(), "Next is stored in the variable nx. Use nx.disabled in both functions: once with true and once with false.",
        [{**off(1, "#nx"), "label": "When the page loads, Next is off", "fail": "When the page loads, the button Next must be off. Add a line to <code>showQ</code>."}, turns("nx", "the checker clicks Next without an answer", "the first question must still be on the page", START[0]),
         turns("a", "the checker clicks an answer", "Next must be on", off(0, "#nx")), turns("a nx", "the checker answers and clicks Next", "the second question must be on the page, and Next must be off again", dt("#ask", "How many legs has a spider?"), off(1, "#nx")),
         turns("b nx c nx a nx re b", "the checker plays to the end, clicks Play again and gives a right answer", "the page must say `Score: 1`", dt("#pts", "Score: 1"), shown("#gm")), NOVAR, RUNS],
        game([*SHOWQ[:-1], "  nx.disabled = true;", "}"], [*CHECK[:-1], "  nx.disabled = false;", "}"]), css=GONE)),
]

# ---------- Lesson 6: final quiz, project, challenge and certificate ----------
MINE = [["let asks = [", '  "Which tag makes a list?",', '  "What does 7 % 2 give?",', '  "Which word starts a loop?",', '  "Which sign joins text?",', "];"],
        ["let opts = [", '  ["h1", "ul", "p"],', '  ["1", "3", "3.5"],', '  ["if", "let", "for"],', '  ["+", "=", "%"],', "];"], ["let right =", '  ["ul", "1", "for", "+"];']]
OWN = game([*SHOWQ[:-1], "  nx.disabled = true;", "}"], [*CHECK[:-1], "  nx.disabled = false;", "}"], [x for part in MINE for x in part])
TODO = page("To-do list", "<h1>To-do list</h1>", '<label for="box">New job</label>', '<input id="box">', '<button id="go">Add</button>', "<ul></ul>")
ADDS = page("Remove", "<h1>Click to remove</h1>", '<button id="go">Add</button>', "<ul></ul>")
LI = ["  let item =", '    document.createElement("li");']


def inside(lines):
    return ["  " + x for x in lines]


def button_for(name, label, fn, *body):
    """A button inside the list item, with its own handler inside add()."""
    return [f"  let {name} =", f'    make("button", "{label}");', f"  function {fn}() {{", *("    " + x for x in body), "  }", *inside(on(name, "click", fn)), f"  item.append({name});"]


MAKE = ["function make(tag, words) {", "  let part =", "    document.createElement(tag);", "  part.textContent = words;", "  return part;", "}"]


def has(sel, text):
    return {"type": "dom_text", "selector": sel, "has": text}


FULL = " ".join(["a nx"] * 10)
lessons.append(lesson("section-9-quiz-and-project", "Final Quiz and Project", "Check what you learned in the whole course, build your own quiz game and print your certificate.",
  learn("Final review", "<p>You have reached the last lesson of JavaScript Basic.</p><ol><li>Answer eight quiz questions about the whole course.</li><li>Fill in the gaps in two pieces of code.</li><li>Build the final project: your own quiz game.</li><li>If you want more, try the challenge: a to-do list.</li></ol>",
        pic=("js-quiz-plan", "plan"), rem=6),
  quiz("Which line makes a variable that you can change later?", ["let score = 0;", "const score = 0;", "score === 0;", '"score" = 0;'], "let makes a variable that can change. A const keeps its value."),
  predict(PLAIN, L("let n = 7;", "if (n % 2 === 0) {", '  console.log("even");', "} else {", '  console.log("odd");', "}"), ["odd", "even", "1", "Nothing"], "7 divided by 2 leaves 1, which is not 0. So the else part runs.", "Predict what the console shows. Then run the code to check.", [logs("odd")]),
  quiz("How many times does this loop run? for (let i = 0; i < 4; i++)", ["4 times", "3 times", "5 times", "It never stops"], "i is 0, 1, 2 and 3. When i is 4, the test is false."),
  predict(PLAIN, L("function area(w, h) {", "  return w * h;", "}", "let a = area(3, 4);", "console.log(a + 1);"), ["13", "12", "15", "undefined"], "The function gives back 12, and then the last line adds 1.", "Predict what the console shows. Then run the code to check.", [logs("13")]),
  quiz('What is pets[1] if pets is ["cat", "dog", "hen"]?', ['"dog"', '"cat"', '"hen"', "undefined"], "The first item has index 0, so index 1 is the second item."),
  quiz("Which line finds the element with the id out?", ['document.querySelector("#out")', 'document.querySelector("out")', 'document.querySelector(".out")', 'document.querySelector(#out)'], "An id needs a # in front, and the selector is a string in quote marks."),
  quiz("What do you get from box.value if someone types 12 in the box?", ['The string "12"', "The number 12", "NaN", "undefined"], "An input box always gives a string. Use Number() to turn it into a number."),
  quiz('Which line runs the function hi at each click?', ['btn.addEventListener("click", hi);', 'btn.addEventListener("click", hi());', "btn.click = hi();", 'hi.addEventListener("click", btn);'], "The element comes first. Then the event name goes in quote marks, and the function name has no brackets."),
  fill("Add up all the numbers in the array.", L("let nums = [4, 6, 5];", "let sum = [[0]];", "for (let n [[of]] nums) {", "  sum [[+=]] n;", "}", "console.log(sum);"), ["1", "=", "in"], "The total starts at 0. The loop takes each number and adds it. The answer is 15."),
  fill("Check the answer in a quiz game.", L("function check(btn) {", "  let text = btn.[[textContent]];", "  if (text === [[right]][q]) {", "    [[score++]];", "  }", "  [[lock]](true);", "}"), ["value", "score", "showQ"],
       "Read the text on the button, compare it with the right answer, add a point and turn the buttons off."),
  ptask("Final project: your own quiz game", "<p>Make a quiz about something you like: animals, music, sport or a school subject. Look back at Lessons 1 to 5 if you need help.</p><ul>"
        "<li>Write 3 to 10 questions. Each one has three answers. Check that your facts are right.</li><li>When the page loads, show the first question and its answers.</li>"
        "<li>After a click on an answer, show feedback in <code>out</code> and the score in <code>pts</code>, like this: <code>Score: 1</code>. Count the points in a variable called <code>score</code>. Turn the three answer buttons off.</li>"
        "<li><strong>Next</strong> shows the next question. After the last one, show the end view with a result in <code>sum</code>, such as <code>You got 2 out of 3.</code></li>"
        "<li><strong>Play again</strong> starts a new game with <code>Score: 0</code>.</li></ul>"
        "<p>Build it step by step. Run your code after each part. When you press <strong>Submit</strong>, the checker plays your game. It clicks the first answer each time. It cannot check your facts, so use your test plan too.</p>"
        "<p><strong>Extra challenge:</strong> show a special message for a perfect score, or give each question a time limit.</p>",
        GAME, L("// 1. The questions", "let asks = [", "", "];", "let opts = [", "", "];", "let right = [", "", "];", "// 2. The variables", "", "// 3. Find the elements", *ABC, *FEED, *ENDS, "// 4. The functions", "", "// 5. The clicks", "", "// 6. Start", ""),
        "Follow the order of the lessons: fill the arrays, write showQ, then lock and check, then next, finish and again. Test each part before you go on.",
        [filled("#ask", "the question"), filled("#a", "button a"), filled("#b", "button b"), filled("#c", "button c"),
         turns("a", "the checker clicks the first answer", "there must be feedback, and all three answer buttons must be off", {"type": "dom_text", "selector": "#out"}, off(3, "#gm button:not(#nx)"), has("#pts", "Score:")),
         turns("a nx", "the checker answers and clicks Next", "the answer buttons must be on again, and the feedback must be empty", off(0, "#gm button:not(#nx)"), dt("#out", ""), shown("#gm")),
         turns("a nx a nx", "the checker answers two questions", "there must be a third question", shown("#gm"), shown("#end", False), {"type": "dom_text", "selector": "#ask"}, {"type": "dom_text", "selector": "#a"}),
         turns(FULL, "the checker answers all the questions", "the end view must show the result, with the words `out of`", shown("#gm", False), shown("#end"), has("#sum", "out of")),
         turns(FULL + " re", "the checker clicks Play again", "the question view must be back, with `Score: 0` and the answer buttons on", shown("#gm"), shown("#end", False), dt("#pts", "Score: 0"), off(0, "#gm button:not(#nx)"), {"type": "dom_text", "selector": "#ask"}),
         cond("\\bscore\\s*(\\+\\+|\\+=|=\\s*score\\s*\\+)|\\+\\+\\s*score\\b", "Adds points to score", "Add 1 to <code>score</code> when the answer is right."), NOVAR, RUNS], OWN, css=GONE, project=True),
  web(learn("Before the challenge: remove an element",
        P("The challenge is a to-do list. You can add items already. To delete one, you need one new command.*",
          "Each list item needs its own click. So the function `bye` is inside `add`. It can use the variable `item`, and each time `add` runs, it makes a new `item` and a new `bye`."),
        ["Remove an element"], None,
        ["Try it and press Run. Click `Add` a few times, and then click one of the new items.", "Do not mix it up with `classList.remove()`. That one takes a class off an element, and the element stays."],
        ("js-remove-element", "remove"), [("item.remove();", "Takes the element off the page.")]),
      ADDS, L("let n = 0;", *find("btn", "#go"), *find("list", "ul"), "function add() {", "  n++;", *LI, "  item.textContent = `Item ${n}`;", "  function bye() {", "    item.remove();", "  }", *inside(on("item", "click", "bye")), "  list.append(item);", "}", *on("btn", "click", "add")), DONE,
      test=[{"type": "click_then", "click": "#go", "times": 3, "rounds": [{"click": "li"}], "checks": [n_items("li", 2), dt("li", "Item 2")]}]),
  ptask("Challenge (optional): to-do list", "<p>This task is extra. You can go on without it and still get your certificate.</p><ul><li>A click on <strong>Add</strong> puts the text from the box in the list as a new <code>li</code>. Then make the box empty.</li><li>If the box is empty, add nothing.</li>"
        "<li>Each item has two buttons. The first says <code>Done</code>. It toggles the class <code>done</code> on the <code>li</code>, which puts a line through the text.</li><li>The second says <code>Remove</code>. It takes the item off the page.</li></ul>", TODO,
        L(*find("box", "#box"), *find("btn", "#go"), *find("list", "ul"), "", "// Write add()", "", "// Add the listener"),
        "Inside add(), make the li and set its text first. Then create a button, write its function, add its listener and append it to the li. Do the same for the second button. You make three elements, so a function such as make(tag, words) saves work. return; ends the function early if the text is empty.",
        [types({"#box": "Buy milk"}, "the checker types `Buy milk` and clicks Add", "the list must have one item with this text and two buttons, and the box must be empty", [n_items("ul li", 1), has("ul li", "Buy milk"), n_items("ul li button", 2), dt("#box", "")]),
         types({"#box": ""}, "the checker leaves the box empty and clicks Add", "the list must have no items", [n_items("ul li", 0), {"type": "runs"}]),
         types({"#box": "Buy milk"}, "the checker adds an item and clicks Done", "the item must have the class `done`", {"type": "dom_class", "selector": "ul li", "has": "done"}, rounds=[{"click": "ul li button"}]),
         types({"#box": "Buy milk"}, "the checker clicks Done twice", "the item must not have the class `done`", [n_items("ul li", 1), {"type": "dom_class", "selector": "ul li", "lacks": "done"}, n_items("ul li button", 2)], rounds=[{"click": "ul li button", "times": 2}]),
         types({"#box": "Buy milk"}, "the checker adds `Buy milk` and `Call Ana`, and removes the first one", "only `Call Ana` must be in the list", [n_items("ul li", 1), has("ul li", "Call Ana")], rounds=[{"inputs": [{"selector": "#box", "value": "Call Ana"}], "click": "#go"}, {"click": "ul li:first-child button:last-child"}]), NOVAR, RUNS],
        L(*find("box", "#box"), *find("btn", "#go"), *find("list", "ul"), *MAKE, "function add() {", "  let text = box.value.trim();", '  if (text === "") {', "    return;", "  }", '  let item = make("li", text);', *button_for("tick", "Done", "swap", "let cls = item.classList;", 'cls.toggle("done");'),
          *button_for("bin", "Remove", "bye", "item.remove();"), "  list.append(item);", '  box.value = "";', "}", *on("btn", "click", "add")), css=DONE, optional=True),
  learn("What next?", "<p>Well done! You finished JavaScript Basic. You can now write programs, and you can make a web page react to people.</p><ul>"
        "<li>Go on to <a href=\"../python-course/index.html\">Python Basic</a> to learn a second coding language. You will see many ideas that you already know.</li>"
        "<li>Try <a href=\"../php-course/index.html\">PHP Basic</a>. PHP runs on the server and builds a page before anyone sees it.</li>"
        "<li>Use the <a href=\"../tools/html-css-js-editor.html\">HTML, CSS and JavaScript Editor</a> to build your own pages.</li></ul>"
        "<p>Press <strong>Finish lesson</strong> to print your certificate.</p>")))
lessons[-1].update(certificate=True, certificate_text="and built a quiz game with JavaScript.")

# The right answer's letter for each quiz, in order: all four letters are used, and never three in a row
QUIZZES = [s for l in lessons for s in l["steps"] if s["type"] == "quiz"]
for s, letter in zip(QUIZZES, "BDACDBCABDACBDCADBC", strict=True):
    s["pos"] = "ABCD".index(letter)


if __name__ == "__main__":
    for l in lessons:
        for s in l["steps"]:
            assert s.get("html", "").count("<!--term-->") == len(s.get("terms", [])), (l["id"], s.get("title"))
            for t in s.get("terms", []):
                assert t["mark"] in t["eg"], t["word"]
            scripts = [f["script.js"] for f in (s.get("files"), s.get("solution_files")) if f] + ([s["code"]] if s["type"] == "fill" else [])
            for lines in scripts:
                for line in lines:
                    if len(line.replace("[[", "").replace("]]", "")) > MAX:
                        print("LONG", l["id"], len(line), repr(line))
    used = [t["word"] for l in lessons for s in l["steps"] for t in s.get("terms", [])]
    assert sorted(used) == sorted(T), set(T) - set(used)
    json.dump({"lessons": lessons}, open(JC / "section-9.json", "w"), indent=1, ensure_ascii=False)
    open(JC / "section-9.json", "a").write("\n")
    print("lessons", len(lessons))
