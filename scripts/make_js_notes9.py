"""Builds content/js-course/notes-9.json (JavaScript Basic Section 9 notes; key word cards, alt text, Remember points and the game parts
come from make_js_section9.py). Page mode, as make_js_notes8.py. NOTE_TESTS holds what each example and solution must do (for the test
script, not written to the JSON). Run: python3 scripts/make_js_notes9.py"""
import json

import make_js_notes8 as n8   # brings in the earlier sections, which swap in their own cards
import make_js_notes2 as n2
from make_js_section9 import (T, ALT, REM, JC, MAX, L, c, page, find, on, dt, logs, n_items, go, shown, off, has, game, GONE, DONE, WIDE, LI, inside, LOCK, SHOWQ, CHECK, FINISH, AGAIN, NEXT, PICKS, ABC, DATA, FEED,
                              ASKS, OPTS, RIGHT, STATE, TEXTS, VIEW2, SHOW, MARK, GAME, STEPS, PLAIN, VIEWS, ADDS, START)

n2.T, n2.ALT, n2.REM, n2.c = T, ALT, REM, c
n8.NOTE_TESTS.clear()
NOTE_TESTS = n8.NOTE_TESTS   # (name, index.html, styles.css, script.js, checks)
task, concept = n8.task, n8.concept

TRUE = page("True or false", "<h1>True or false?</h1>", '<p id="ask">A spider is an insect.</p>', '<button id="a">True</button>', '<button id="b">False</button>', '<p id="out"></p>')
LIGHT = page("One button", "<h1>One click only</h1>", '<button id="go">Vote</button>', '<p id="out">Votes: 0</p>')
BIG = page("Buttons", "<h1>Pick one</h1>", '<div id="box">', "  <button>Yes</button>", "  <button>No</button>", "</div>")
BUG_LIST = page("Jobs", "<h1>Jobs</h1>", '<button id="go">Clear</button>', "<ul>", "  <li>Wash up</li>", "  <li>Read</li>", "  <li>Run</li>", "</ul>")
GO = find("btn", "#go")
SHORT = L(*ASKS, "let q = 0;", *find("ask", "#ask"), *find("nx", "#nx"), *VIEW2, "function showQ() {", TEXTS[0], "}", "function finish() {", *FINISH[-3:])
VOTE = L(*GO, *find("out", "#out"), "let n = 0;", "function vote() {", "  n++;", "  let msg = `Votes: ${n}`;", "  out.textContent = msg;")
QS = L('let asks = ["2 + 2?", "3 + 4?"];', 'let right = ["4", "7"];')
LOOP = ["for (let i = 0; i < 2; i++) {"]
MSG = "function endMsg(n, all) {"

concepts = [
 concept(1, "plan-the-game", "Plan the game",
  "Make a plan before you write code. List the views, the variables and the questions. Keep the questions, the answers and the right answers in three arrays that match.",
  ["Screen", "Matching arrays", "Array of arrays"], ["Draw each view of the game on paper.", "List the variables: the question index and the score.", "Write the questions in the array `asks`.", "Write the answers in `opts`, with one small array for each question.", "Write the right answers in `right`, in the same order."],
  ("js-matching-arrays", "arrays"), ("read the plan from the arrays", "Press Try it and Run. Then change q to 0 and run it again.", PLAIN,
   L(*DATA, "let q = 2;", "console.log(asks[q]);", "console.log(opts[q].length);", "console.log(right[q]);"), ["`asks[q]` and `right[q]` go together, because they have the same index.", "`opts[q]` is an array, so it has a length. Each question has 3 answers."]),
  [('let right = ["8", "Tokyo"];', "The order does not match the questions. Tokyo must come first.", 'let right = ["Tokyo", "8"];'),
   ("opts[2][1]", "This is question 2, answer 1. For question 1, answer 2, swap the numbers.", "opts[1][2]")],
  [task("Easy", "One answer, please", "Show the answer `Mars` in the console. Use `opts` and two index numbers.", PLAIN, OPTS, L(*OPTS, "console.log(opts[2][1]);"), "Mars is in row 2. In that row, it has index 1.", test=[logs("Mars")]),
   task("Medium", "Print an answer sheet", "Use a loop to show each question with its right answer, such as `2 + 2? 4`.", PLAIN, QS, L(*QS, *LOOP, "  let ask = asks[i];", "  let ans = right[i];", "  console.log(`${ask} ${ans}`);", "}"), "The same `i` works for both arrays, because they match.", test=[logs("2 + 2? 4", "3 + 4? 7")]),
   task("Challenge", "Is the answer there?", "For each question, show `OK` if the right answer is one of its three answers. Show `Check it` if it is not. One question has a mistake.", PLAIN, L(*OPTS, "let right =", '  ["Tokyo", "8", "Venus"];'),
        L(*OPTS, "let right =", '  ["Tokyo", "8", "Venus"];', "for (let i = 0; i < 3; i++) {", "  let row = opts[i];", "  if (row.includes(right[i])) {", '    console.log("OK");', "  } else {", '    console.log("Check it");', "  }", "}"), "`opts[i]` is an array, so you can use `.includes()` on it. The third question has the mistake: Venus is not one of its answers.", test=[logs("OK", "OK", "Check it")])],
  test=[logs("What is the largest planet?", "3", "Jupiter")]),

 concept(2, "show-the-first-question", "Show a question",
  "The variable `q` says which question is on the page. The function `showQ` takes that question from the arrays and puts it in the elements.",
  ["Question index"], ["Make `let q = 0;` outside every function.", "Find the question element and the answer buttons.", "In `showQ`, set the text of each element with `asks[q]` and `opts[q]`.", "Call `showQ();` at the end of the code."],
  ("js-fill-question", "fill"), ("a random first question", "Press Try it and Run. Run it a few times to see different questions.", SHOW,
   L(*DATA, "let r = Math.random() * 3;", "let q = Math.floor(r);", *ABC, "function showQ() {", *TEXTS, "}", "showQ();"), ["`q` is 0, 1 or 2, so you get one of the three questions.", "`showQ` does not change. It works for every value of `q`."]),
  [('ask.textContent = "asks[q]";', "In quote marks, it is only text. The page shows asks[q].", "ask.textContent = asks[q];"),
   ("a.value = opts[q][0];", "The text on a button is its textContent. value is for input boxes.", "a.textContent = opts[q][0];")],
  [task("Easy", "Start at the end", "Change one line, so that the page shows the question about the largest planet.", SHOW, L(*DATA, "let q = 0;", *ABC, "function showQ() {", *TEXTS, "}", "showQ();"), L(*DATA, "let q = 2;", *ABC, "function showQ() {", *TEXTS, "}", "showQ();"), "The third question has index 2.", test=[dt("#ask", "What is the largest planet?"), dt("#a", "Jupiter")]),
   task("Medium", "Capital letters", "Show the question in capital letters. The answers stay the same.", SHOW, L(*DATA, "let q = 0;", *ABC, "function showQ() {", *TEXTS, "}", "showQ();"), L(*DATA, "let q = 0;", *ABC, "function showQ() {", "  let text = asks[q];", "  let big = text.toUpperCase();", "  ask.textContent = big;", *TEXTS[1:], "}", "showQ();"), "`.toUpperCase()` works on any string, also one from an array.",
        test=[dt("#ask", "CAPITAL OF JAPAN?"), dt("#a", "Kyoto")]),
   task("Challenge", "Use a loop", "Fill the three buttons with a loop. The array `btns` is given.", SHOW, L(*DATA, "let q = 0;", *ABC, "let btns = [a, b, c];", "ask.textContent = asks[q];"),
        L(*DATA, "let q = 0;", *ABC, "let btns = [a, b, c];", "ask.textContent = asks[q];", "for (let i = 0; i < 3; i++) {", "  let btn = btns[i];", "  btn.textContent = opts[q][i];", "}"), "`btns[i]` and `opts[q][i]` use the same `i`, so button 0 gets answer 0.", test=START)],
  test=[{"type": "dom_text", "selector": "#ask"}, {"type": "dom_text", "selector": "#a"}]),

 concept(3, "check-the-answer", "Check the answer and keep score",
  "Each answer button calls the same function, `check`. It compares the text on the button with the right answer, changes the score, shows feedback and turns the buttons off.",
  ["Score", "Feedback", ".disabled"], ["Give `check` the button that was clicked.", "Read its text with `textContent`.", "Compare the text with `right[q]`.", "If they are the same, add 1 to the score.", "Show a message and the score.", "Turn all the answer buttons off."],
  ("js-check-answer", "check"), ("true or false", "Press Try it and Run. Then choose an answer.", TRUE,
   L(*find("a", "#a"), *find("b", "#b"), *find("out", "#out"), "function check(btn) {", "  let text = btn.textContent;", '  let msg = "No, it has 8 legs.";', '  if (text === "False") {', '    msg = "Correct!";', "  }", "  out.textContent = msg;", "  a.disabled = true;", "  b.disabled = true;", "}",
     "function pickA() {", "  check(a);", "}", "function pickB() {", "  check(b);", "}", *on("a", "click", "pickA"), *on("b", "click", "pickB")), ["Insects have 6 legs and spiders have 8, so the right answer is False.", "Both buttons turn off, whatever the answer is."]),
  [('a.addEventListener(\n  "click", check(a)\n);', "The brackets run check straight away. Use a small function such as pickA.", 'a.addEventListener(\n  "click", pickA\n);'),
   ("if (btn === right[q]) {", "btn is the element, not its text.", "let text = btn.textContent;\nif (text === right[q]) {"),
   ('btn.disabled = "false";', "This is a string, and any text that is not empty counts as true. The button turns off!", "btn.disabled = false;")],
  [task("Easy", "One vote each", "The button counts votes. Turn it off after the first click.", LIGHT, L(*VOTE, "}", *on("btn", "click", "vote")), L(*VOTE, "  btn.disabled = true;", "}", *on("btn", "click", "vote")), "The last line of the function turns the button off, so the next clicks do nothing.",
        test=[{"type": "click_then", "click": "#go", "times": 4, "checks": [dt("#out", "Votes: 1"), off(1)]}]),
   task("Medium", "Three votes each", "Now let people vote three times. Turn the button off when `n` is 3.", LIGHT, L(*VOTE, "}", *on("btn", "click", "vote")), L(*VOTE, "  if (n === 3) {", "    btn.disabled = true;", "  }", "}", *on("btn", "click", "vote")), "The `if` runs its block only at the third click.",
        test=[{"type": "click_then", "click": "#go", "times": 2, "checks": [dt("#out", "Votes: 2"), off(0)]}, {"type": "click_then", "click": "#go", "times": 6, "checks": [dt("#out", "Votes: 3"), off(1)]}]),
   task("Challenge", "Lose a point", "Change `check`, so that a wrong answer takes 1 point away.", MARK, L(*DATA, *STATE, *ABC, *FEED, *LOCK, "function showQ() {", *TEXTS, "}", *CHECK, *PICKS, "showQ();"),
        L(*DATA, *STATE, *ABC, *FEED, *LOCK, "function showQ() {", *TEXTS, "}", *CHECK[:7], "  } else {", "    score--;", *CHECK[7:], *PICKS, "showQ();"), "The `else` part runs when the answer is wrong. The score can go below 0.",
        test=[go("a", dt("#pts", "Score: -1")), go("b", dt("#pts", "Score: 1"))])],
  test=[go("b", dt("#out", "Correct!"), off(2)), go("a b", dt("#out", "No, it has 8 legs."))]),

 concept(4, "next-question-and-end-screen", "Next question, end screen and play again",
  "The Next button adds 1 to `q`. If there is a question with that index, show it. If not, show the end view. Play again puts everything back to the start.",
  ["Last index", "Reset"], ["Add 1 to `q`.", "Test `q < asks.length`.", "If it is true, call `showQ()`.", "If it is false, hide the question view and show the end view.", "To play again, set `q` and `score` to 0, change the views back and call `showQ()`."],
  ("js-next-question", "next"), ("how many are left?", "Press Try it and Run. Then click Next and watch the console.", STEPS,
   L(*SHORT, "function next() {", "  q++;", "  let left = asks.length - q;", "  console.log(`${left} left`);", *NEXT[2:], *on("nx", "click", "next"), "showQ();"), ["After the first click, `q` is 1, so 2 questions are left.", "When 0 are left, the test is false and the end view appears."]),
  [("if (q <= asks.length) {", "When q is equal to the length, there is no question. The page shows a blank one.", "if (q < asks.length) {"),
   ("showQ();\nq++;", "This shows the old question again. Change q first.", "q++;\nshowQ();"),
   ("function again() {\n  let q = 0;", "let makes a new variable inside the function. The real q does not change.", "function again() {\n  q = 0;")],
  [task("Easy", "The last one", "Show the last question in the console. Use `asks.length`, so that it also works for a longer array.", PLAIN, ASKS, L(*ASKS, "let last = asks.length - 1;", "console.log(asks[last]);"), "The length is 3, so the last index is 2.", test=[logs("What is the largest planet?")]),
   task("Medium", "Going round", "Change `next`, so that the game has no end. After the last question, it shows the first one again.", STEPS, L(*SHORT, *NEXT, *on("nx", "click", "next"), "showQ();"), L(*SHORT, "function next() {", "  q++;", "  if (q === asks.length) {", "    q = 0;", "  }", "  showQ();", "}", *on("nx", "click", "next"), "showQ();"), "When `q` gets as big as the length, it goes back to 0. Then `showQ` always has a question to show.",
        test=[go("nx nx", dt("#ask", "What is the largest planet?")), go("nx nx nx", START[0], shown("#gm"))]),
   task("Challenge", "Best score", "Keep the best score. Make a variable `best`. In `finish`, change it if the new score is higher, and add it to the message: `You got 2 out of 3. Best: 2`.", GAME, game(),
        [x for y in game() for x in ([y, "let best = 0;"] if y == "let score = 0;" else ["  if (score > best) {", "    best = score;", "  }", "  msg += ` Best: ${best}`;", y] if y == "  sum.textContent = msg;" else [y])],
        "`best` is outside the functions, and `again` does not reset it. So it keeps its value when you play again.", css=GONE,
        test=[go("b nx c nx b nx", dt("#sum", "You got 2 out of 3. Best: 2")), go("b nx c nx b nx re b nx a nx b nx", dt("#sum", "You got 1 out of 3. Best: 2"))])],
  css=GONE, test=[START[0], go("nx nx nx", logs("2 left", "1 left", "0 left"), shown("#end"))]),

 concept(5, "test-your-game", "Test your game",
  "Testing means trying to find the bugs before your players do. Write a test plan, and include edge cases such as no right answers, very fast clicks and a small screen.",
  ["Test plan", "Edge case"], ["Write what you will do.", "Write what should happen.", "Do it, and compare.", "If it is different, find the bug and fix one thing.", "Do all the tests again. A fix can break something else."],
  ("js-test-plan", "tests"), ("testing a function", "Press Try it and Run. The code tests itself.", PLAIN,
   L(MSG, "  if (n === all) {", '    return "Perfect!";', "  }", '  return "Well done!";', "}", "function test(n, want) {", "  let got = endMsg(n, 3);", "  console.log(got === want);", "}", 'test(3, "Perfect!");', 'test(2, "Well done!");', 'test(0, "Try again!");'), ["`test` compares what you got with what you want.", "The last test shows `false`. It found an edge case that the function forgot."]),
  [("// It worked once. Finished!", "One test is not enough. Try wrong answers and unusual clicks too.", "// All right: 3 out of 3\n// All wrong: 0 out of 3\n// Two clicks: 1 point"),
   ('console.log("It works");', "This line always says the same. It tests nothing.", "console.log(score === 1);")],
  [task("Easy", "Fix the forgotten case", "Change `endMsg`, so that 0 points gives `Try again!`.", PLAIN, L(MSG, "  if (n === all) {", '    return "Perfect!";', "  }", '  return "Well done!";', "}", "console.log(endMsg(0, 3));", "console.log(endMsg(3, 3));"),
        L(MSG, "  if (n === 0) {", '    return "Try again!";', "  }", "  if (n === all) {", '    return "Perfect!";', "  }", '  return "Well done!";', "}", "console.log(endMsg(0, 3));", "console.log(endMsg(3, 3));"), "The new test comes first. `return` ends the function, so the other lines do not run.", test=[logs("Try again!", "Perfect!")]),
   task("Medium", "Wide buttons", "Give the element with the id `box` the class `big`, so that the buttons are easy to tap on a phone.", BIG, L(*find("box", "#box")), L(*find("box", "#box"), 'box.classList.add("big");'), "The rule for `.big button` is in `styles.css`. JavaScript only adds the class.", css=WIDE,
        test=[{"type": "dom_class", "selector": "#box", "has": "big"}, {"type": "dom_style", "selector": "#box button", "prop": "display", "is": "block"}]),
   task("Challenge", "Check the arrays", "Write code that tests the three arrays. Show `OK` if they all have the same length, and `Not the same` if they do not.", PLAIN, L(*ASKS, *OPTS, "let right = [\"Tokyo\", \"8\"];"),
        L(*ASKS, *OPTS, "let right = [\"Tokyo\", \"8\"];", "let n = asks.length;", "let one = opts.length === n;", "let two = right.length === n;", "if (one && two) {", '  console.log("OK");', "} else {", '  console.log("Not the same");', "}"), "`right` has only 2 items, so the code shows Not the same. This test finds a forgotten answer before a player does.", test=[logs("Not the same")])],
  test=[logs("true", "true", "false")]),

 concept(6, "section-9-quiz-and-project", "Your own project: build it in small parts",
  "For your own quiz game, build one part at a time and test each part. For the to-do list challenge, you also need `item.remove()`, which takes an element off the page.",
  ["Remove an element"], ["Write the arrays with your own questions. Check your facts.", "Write `showQ` and test it.", "Write `lock` and `check`. Test a right and a wrong answer.", "Write `next` and `finish`. Play to the end.", "Write `again`. Play a second game.", "Do your whole test plan."],
  ("js-remove-element", "remove"), ("remove the first item", "Press Try it and Run. Then click Clear three times.", BUG_LIST,
   L(*GO, "function clear() {", "  let item =", '    document.querySelector("li");', "  item.remove();", "}", *on("btn", "click", "clear")), ["`querySelector` finds the first `li` that is on the page at that moment.", "After three clicks, the list is empty. A fourth click gives an error, because `item` is `null`. The first task fixes this."]),
  [('item.classList.remove("done");', "This takes a class off. The element stays on the page.", "item.remove();"),
   ("item.remove;", "Without brackets, the function does not run.", "item.remove();")],
  [task("Easy", "No more errors", "Change `clear`, so that it removes an item only if there is one. Compare `item` with `null`.", BUG_LIST, L(*GO, "function clear() {", "  let item =", '    document.querySelector("li");', "  item.remove();", "}", *on("btn", "click", "clear")), L(*GO, "function clear() {", "  let item =", '    document.querySelector("li");', "  if (item !== null) {", "    item.remove();", "  }", "}", *on("btn", "click", "clear")), "An empty list is an edge case. `querySelector` gives `null` when it finds nothing.",
        test=[{"type": "click_then", "click": "#go", "times": 5, "checks": [n_items("li", 0), {"type": "runs"}]}]),
   task("Medium", "Popping balloons", "Each click on Add puts a new `li` with the text `Balloon` in the list. A click on a balloon removes it.", ADDS, L(*GO, *find("list", "ul")), L(*GO, *find("list", "ul"), "function add() {", *LI, '  item.textContent = "Balloon";', "  function pop() {", "    item.remove();", "  }", *inside(on("item", "click", "pop")), "  list.append(item);", "}", *on("btn", "click", "add")), "`pop` is inside `add`, so each balloon has its own function.", css=DONE,
        test=[{"type": "click_then", "click": "#go", "times": 3, "rounds": [{"click": "li"}], "checks": [n_items("li", 2), dt("li", "Balloon")]}]),
   task("Challenge", "How many are left?", "Change the balloon code, so that the heading shows the number of balloons in the list, such as `2 balloons`. It must change when you add one and when you pop one.", ADDS,
        L(*GO, *find("list", "ul"), *find("title", "h1"), "function add() {", *LI, '  item.textContent = "Balloon";', "  function pop() {", "    item.remove();", "  }", *inside(on("item", "click", "pop")), "  list.append(item);", "}", *on("btn", "click", "add")),
        L(*GO, *find("list", "ul"), *find("title", "h1"), "function count() {", "  let n = list.children.length;", "  let msg = `${n} balloons`;", "  title.textContent = msg;", "}", "function add() {", *LI, '  item.textContent = "Balloon";', "  function pop() {", "    item.remove();", "    count();", "  }", *inside(on("item", "click", "pop")), "  list.append(item);", "  count();", "}", *on("btn", "click", "add")),
        "`count` looks at the page and counts the items. Call it after every change.", css=DONE, test=[{"type": "click_then", "click": "#go", "times": 3, "checks": [dt("h1", "3 balloons")]}, {"type": "click_then", "click": "#go", "times": 3, "rounds": [{"click": "li"}], "checks": [dt("h1", "2 balloons")]}])],
  test=[{"type": "click_then", "click": "#go", "times": 2, "checks": [n_items("li", 1), dt("li", "Run")]}]),
]

notes = {"title": "Section 9 notes: Final Project: Quiz Game",
         "summary": "Step-by-step notes for Section 9: plan a quiz game, show questions from arrays, check answers, keep score, add an end screen and test your work.",
         "concepts": concepts}

if __name__ == "__main__":
    for k in concepts:
        for b in [k["example"]["files"]["script.js"]] + [t[x]["script.js"] for t in k["practice"] for x in ("files", "solution_files")] + [m[x].split("\n") for m in k["mistakes"] for x in ("wrong", "right")]:
            for line in b:
                if len(line) > MAX:
                    print("LONG", k["id"], len(line), repr(line))
    json.dump(notes, open(JC / "notes-9.json", "w"), indent=1, ensure_ascii=False)
    open(JC / "notes-9.json", "a").write("\n")
    print("concepts", len(concepts), "tasks", sum(len(k["practice"]) for k in concepts))
