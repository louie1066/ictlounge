"""Builds content/js-course/notes-8.json (JavaScript Basic Section 8 notes; key word cards, alt text, Remember points and the helpers
come from make_js_section8.py). Page mode, as make_js_notes7.py. NOTE_TESTS holds what each example and solution must do (for the test
script, not written to the JSON). Run: python3 scripts/make_js_notes8.py"""
import json

import make_js_notes7 as n7   # brings in Sections 2 and 3, which swap in their own cards
import make_js_notes2 as n2
from make_js_section8 import (T, ALT, REM, JC, MAX, L, FORM, BTN, COUNT, NAME, AGE, DOUBLE, LIVE, BOX3, BTN2, page, ask_page, find, on, c, dt, logs, n_items)

n2.T, n2.ALT, n2.REM, n2.c = T, ALT, REM, c

NOTE_TESTS = []   # (name, index.html, styles.css, script.js, checks)


def task(level, title, text, index, starter, solution, *explain, test, css=FORM):
    NOTE_TESTS.append((title, index, css, solution, test))
    return n7.task(level, title, text, index, starter, solution, *explain, css=css)


def concept(n, id, title, intro, terms, steps, image, ex, mistakes, practice, test, css=FORM):
    NOTE_TESTS.append((ex[0], ex[2], css, ex[3], test))
    return n7.concept(n, id, title, intro, terms, steps, image, ex, mistakes, practice, css=css)


def click(*checks, sel="#go", times=1, **more):
    return {"type": "click_then", "click": sel, "times": times, "checks": list(checks), **more}


def typed(text, *checks, button="#go", sel="#box", **more):
    if button:
        more["click"] = button
    return {"type": "input_then", "inputs": [{"selector": sel, "value": text}], "checks": list(checks), **more}


def style(sel, prop, value):
    return {"type": "dom_style", "selector": sel, "prop": prop, "is": value}


LAMP = page("Lamp", "<h1>Lamp</h1>", '<button id="on">On</button>', '<button id="off">Off</button>', '<p id="out">The lamp is off</p>')
CLOCK = page("Clock", "<h1>Clock</h1>", '<p id="out">0</p>')
KEYS = L(*find("box", "#box"), *find("out", "#out"))

concepts = [
 concept(1, "what-events-are", "Events: something happens",
  "An event is something that happens on the page, such as a click. A listener waits for the event. When it happens, the handler runs. The handler is an ordinary function.",
  ["Event", "Event listener", "Event handler"], ["Choose the element to watch, such as a button.", "Decide what should happen, and write it in a function.", "Join the function to the element with a listener.", "Run the page. Nothing happens yet.", "Click to test it."],
  ("js-event-flow", "flow"), ("a surprise button", "Press Try it and Run. Then click the button.", BTN,
   L(*BTN2, "function boo() {", '  out.textContent = "Boo!";', "}", *on("btn", "click", "boo")), ["`boo` is the handler. It does not run when the page loads.", "The last three lines are the listener. They join `boo` to the button."]),
  [("function boo() { ... }", "A function alone does nothing on a click. It also needs a listener.", 'btn.addEventListener(\n  "click", boo\n);'),
   ("boo();", "This runs the function once, straight away. It does not wait for a click.", 'btn.addEventListener(\n  "click", boo\n);')],
  [task("Easy", "A new message", "The listener is given. Write the function `bye`, so that a click changes the paragraph to `Goodbye!`.", BTN, L(*BTN2, "", "// Write bye()", "", *on("btn", "click", "bye")), L(*BTN2, "function bye() {", '  out.textContent = "Goodbye!";', "}", *on("btn", "click", "bye")), "The name in the listener and the name of the function are the same.",
        test=[dt("#out", "Waiting..."), click(dt("#out", "Goodbye!"))]),
   task("Medium", "Paint it purple", "The listener is given. Write `paint`, so that a click makes the text of the heading `purple`.", BTN, L(*find("title", "h1"), *find("btn", "#go"), "", "// Write paint()", "", *on("btn", "click", "paint")), L(*find("title", "h1"), *find("btn", "#go"), "function paint() {", '  title.style.color = "purple";', "}", *on("btn", "click", "paint")), "A handler can do anything that you learned in Section 7.",
        test=[click(style("h1", "color", "purple"))]),
   task("Challenge", "Hide and show", "The listener is given. Write `swap`, so that each click toggles the class `gone` on the paragraph.", BTN, L(*BTN2, "", "// Write swap()", "", *on("btn", "click", "swap")), L(*BTN2, "function swap() {", '  out.classList.toggle("gone");', "}", *on("btn", "click", "swap")), "The rule for `.gone` in `styles.css` hides the paragraph. The first click hides it, and the second click shows it again.",
        css=FORM + L(".gone {", "  display: none;", "}"), test=[click(style("#out", "display", "none")), click(style("#out", "display", "block"), times=2)])],
  test=[dt("#out", "Waiting..."), click(dt("#out", "Boo!"))]),

 concept(2, "listening-for-clicks", "Listening for clicks",
  "`addEventListener` joins an element, an event and a function. The event name is a string. The function name has no brackets, because the browser runs it later.",
  [".addEventListener()", '"click"'], ["Find the element and store it.", "Write a function for the job.", "Write the name of the element, then `.addEventListener( )`.", 'Put in the event name, such as `"click"`, and a comma.', "Put in the name of the function, without brackets."],
  ("js-add-listener", "parts"), ("lamp on", "Press Try it and Run. Then click On.", LAMP,
   L(*find("btn", "#on"), *find("out", "#out"), "function light() {", '  let msg = "The lamp is on";', "  out.textContent = msg;", "}", *on("btn", "click", "light")), ["Only the On button has a listener, so the Off button does nothing yet.", "You will make the Off button work in the first task."]),
  [('btn.addEventListener(\n  "click", hi()\n);', "The brackets run the function straight away.", 'btn.addEventListener(\n  "click", hi\n);'),
   ('btn.addEventListener(\n  "Click", hi\n);', "Event names use small letters. This one does nothing.", 'btn.addEventListener(\n  "click", hi\n);'),
   ("btn.addEventListener(\n  click, hi\n);", "Without quote marks, JavaScript looks for a variable called click.", 'btn.addEventListener(\n  "click", hi\n);')],
  [task("Easy", "Lamp off", "Make the Off button work. A click changes the paragraph to `Good night`.", LAMP, L(*find("btn", "#off"), *find("out", "#out")), L(*find("btn", "#off"), *find("out", "#out"), "function dark() {", '  out.textContent = "Good night";', "}", *on("btn", "click", "dark")), "The pattern is the same as in the example. Only the element and the text are different.",
        test=[click(dt("#out", "Good night"), sel="#off")]),
   task("Medium", "Two buttons, one page", "Make the text on the page `green` when someone clicks On, and `gray` when someone clicks Off. Change the colour of `document.body`.", LAMP, L(*find("yes", "#on"), *find("no", "#off"), "let page = document.body;"),
        L(*find("yes", "#on"), *find("no", "#off"), "let page = document.body;", "function green() {", '  page.style.color = "green";', "}", "function gray() {", '  page.style.color = "gray";', "}", *on("yes", "click", "green"), *on("no", "click", "gray")), "Each button has its own function and its own listener.",
        test=[click(style("body", "color", "green"), sel="#on"), click(style("body", "color", "gray"), sel="#off")]),
   task("Challenge", "Add a line", "Each click adds a new paragraph that says `Hello` to the end of the page.", BTN, L(*find("btn", "#go")), L(*find("btn", "#go"), "function more() {", "  let p =", '    document.createElement("p");', '  p.textContent = "Hello";', "  document.body.append(p);", "}", *on("btn", "click", "more")), "The function makes a new paragraph each time it runs. The page starts with one paragraph, so after 3 clicks it has 4.",
        test=[click(n_items("p", 4), times=3)])],
  test=[click(dt("#out", "The lamp is on"), sel="#on")]),

 concept(3, "a-counter-button", "A counter button",
  "A counter needs a variable that keeps its value between clicks. Make it outside the function. In the function, change the variable first and then show it.",
  ["Global variable"], ["Make the variable at the top, such as `let count = 0;`.", "In the function, change the variable.", "Then put it on the page with `textContent`.", "Add the listener."],
  ("js-counter-button", "counter"), ("count in tens", "Press Try it and Run. Then click a few times.", COUNT,
   L("let count = 0;", *BTN2, "function add() {", "  count += 10;", "  out.textContent = count;", "}", *on("btn", "click", "add")), ["`count` is made once, when the page loads.", "Each click adds 10 and shows the new number."]),
  [("function add() {\n  let count = 0;", "The counter starts at 0 again with each click.", "let count = 0;\nfunction add() {"),
   ("out.textContent = count;\ncount++;", "This shows the old number. Change it first, and then show it.", "count++;\nout.textContent = count;")],
  [task("Easy", "Count down", "Start at 10. Take 1 away at each click and show the number.", COUNT, L("let count = 10;", *BTN2), L("let count = 10;", *BTN2, "function take() {", "  count--;", "  out.textContent = count;", "}", *on("btn", "click", "take")), "After the first click, the page shows 9.", test=[click(dt("#out", "7"), times=3)]),
   task("Medium", "Stop at five", "Count up from 0, but stop at 5. More clicks change nothing.", COUNT, L("let count = 0;", *BTN2), L("let count = 0;", *BTN2, "function add() {", "  if (count < 5) {", "    count++;", "  }", "  out.textContent = count;", "}", *on("btn", "click", "add")), "The `if` lets the number grow only while it is less than 5.", test=[click(dt("#out", "4"), times=4), click(dt("#out", "5"), times=9)]),
   task("Challenge", "Next, please", "Each click shows the next name from the array. After the last name, start again with the first one.", BTN, L('let names = ["Ana", "Bo", "Cy"];', "let i = 0;", *BTN2), L('let names = ["Ana", "Bo", "Cy"];', "let i = 0;", *BTN2, "function next() {", "  out.textContent = names[i];", "  i++;", "  if (i === names.length) {", "    i = 0;", "  }", "}", *on("btn", "click", "next")), "`i` is the index of the next name. When it is as big as the length of the array, it goes back to 0.",
        test=[click(dt("#out", "Ana")), click(dt("#out", "Cy"), times=3), click(dt("#out", "Ana"), times=4)])],
  test=[click(dt("#out", "30"), times=3)]),

 concept(4, "reading-an-input-box", "Reading an input box",
  "`.value` gives you the text in an input box. It is always a string. For maths, turn it into a number with `Number()`.",
  ["Input box", ".value"], ["Give the `<input>` an id in the HTML.", "Find the box and store it.", "Inside the function, read `box.value`.", "If you need a number, use `Number(box.value)`.", "Show the answer with `textContent`."],
  ("js-input-value", "value"), ("shout my name", "Press Try it and Run. Type a name and click.", NAME,
   L(*BOX3, "function shout() {", "  let text = box.value;", "  let big = text.toUpperCase();", "  out.textContent = big;", "}", *on("btn", "click", "shout")), ["The box is read inside the function, at the moment of the click.", "The value is a string, so `.toUpperCase()` works on it."]),
  [("box.textContent", "An input box keeps its text in value. This gives you an empty string.", "box.value"),
   ("let sum = a.value + b.value;", "Both values are strings, so 2 and 3 give 23.", "let x = Number(a.value);\nlet y = Number(b.value);\nlet sum = x + y;")],
  [task("Easy", "Copy it", "A click puts the text from the box in the paragraph.", NAME, L(*BOX3), L(*BOX3, "function copy() {", "  out.textContent = box.value;", "}", *on("btn", "click", "copy")), "`value` is for the box. `textContent` is for the paragraph.", test=[typed("Kim", dt("#out", "Kim"))]),
   task("Medium", "Ten years later", "Someone types an age. Show the age in ten years, such as `Later: 23`.", AGE, L(*BOX3), L(*BOX3, "function later() {", "  let age = Number(box.value);", "  let old = age + 10;", "  let msg = `Later: ${old}`;", "  out.textContent = msg;", "}", *on("btn", "click", "later")), "Without `Number()`, 13 + 10 would give 1310.", test=[typed("13", dt("#out", "Later: 23"))]),
   task("Challenge", "Shopping list", "A click adds the text in the box to the list and makes the box empty.", page("Shopping", "<h1>Shopping</h1>", '<label for="box">What do you need?</label>', '<input id="box">', '<button id="go">Add</button>', "<ul></ul>"), L(*find("box", "#box"), *find("btn", "#go"), *find("list", "ul")),
        L(*find("box", "#box"), *find("btn", "#go"), *find("list", "ul"), "function add() {", "  let item =", '    document.createElement("li");', "  item.textContent = box.value;", "  list.append(item);", '  box.value = "";', "}", *on("btn", "click", "add")), "You can change `box.value` too. An empty string makes the box empty.",
        test=[typed("Rice", n_items("ul li", 1), dt("ul li", "Rice"), dt("#box", ""))])],
  test=[typed("Sam", dt("#out", "SAM"))]),

 concept(5, "checking-input", "Checking input",
  "Never trust an input box. Test for an empty box first, and then for `NaN`. Show a short message that says how to fix the mistake.",
  ["Validation", ".trim()", "Number.isNaN()"], ["Read the text and trim it.", "Turn it into a number.", "Is the text empty? Ask for something.", "Is the number `NaN`? Ask for digits.", "If not, work out the answer."],
  ("js-check-input", "check"), ("half of it", "Press Try it and Run. Test it with 9, with a word and with an empty box.", ask_page("Half of it", "A number", "Work it out"),
   L(*BOX3, "function half() {", "  let text = box.value.trim();", "  let n = Number(text);", "  let msg = n / 2;", '  if (text === "") {', '    msg = "Type a number.";', "  } else if (Number.isNaN(n)) {", '    msg = "Use digits.";', "  }", "  out.textContent = msg;", "}", *on("btn", "click", "half")), ["`msg` starts with the answer.", "If a test finds a problem, the message replaces it.", "The last line shows whatever is in `msg`."]),
  [("if (n === NaN) {", "This is always false, even when n is NaN.", "if (Number.isNaN(n)) {"),
   ('if (box === "") {', "box is the element. You want the text in it.", 'if (box.value === "") {')],
  [task("Easy", "Do not leave it empty", "If the box is empty, show `Type a name.` If not, show `Thanks!`", NAME, L(*BOX3), L(*BOX3, "function check() {", "  let text = box.value.trim();", '  let msg = "Thanks!";', '  if (text === "") {', '    msg = "Type a name.";', "  }", "  out.textContent = msg;", "}", *on("btn", "click", "check")), "`trim()` makes a box with only spaces count as empty.",
        test=[typed("", dt("#out", "Type a name.")), typed("  ", dt("#out", "Type a name.")), typed("Jo", dt("#out", "Thanks!"))]),
   task("Medium", "Number or not?", "Show `A number` if the text is a number, and `Not a number` if it is not. If the box is empty, show `Empty`.", DOUBLE, L(*BOX3), L(*BOX3, "function check() {", "  let text = box.value.trim();", "  let n = Number(text);", '  let msg = "A number";', '  if (text === "") {', '    msg = "Empty";', "  } else if (Number.isNaN(n)) {", '    msg = "Not a number";', "  }", "  out.textContent = msg;", "}", *on("btn", "click", "check")), "The empty test comes first, because `Number(\"\")` is 0, and 0 is a number.",
        test=[typed("", dt("#out", "Empty")), typed("4.5", dt("#out", "A number")), typed("4 cats", dt("#out", "Not a number"))]),
   task("Challenge", "One to ten", "Accept only numbers from 1 to 10. Show `OK` for those. For anything else, show `Type 1 to 10.`", DOUBLE, L(*BOX3), L(*BOX3, "function check() {", "  let n = Number(box.value);", '  let msg = "Type 1 to 10.";', "  if (n >= 1 && n <= 10) {", '    msg = "OK";', "  }", "  out.textContent = msg;", "}", *on("btn", "click", "check")), "An empty box gives 0, which is too small. A word gives `NaN`, and every size comparison with `NaN` is false. So one test is enough here.",
        test=[typed("", dt("#out", "Type 1 to 10.")), typed("ten", dt("#out", "Type 1 to 10.")), typed("11", dt("#out", "Type 1 to 10.")), typed("10", dt("#out", "OK")), typed("1", dt("#out", "OK"))])],
  test=[typed("9", dt("#out", "4.5")), typed("nine", dt("#out", "Use digits.")), typed("", dt("#out", "Type a number."))]),

 concept(6, "other-events", "Other events",
  "`addEventListener` works with many events. Use `\"input\"` for changes to a box, `\"keydown\"` for keys and `\"mouseover\"` for the mouse pointer. The browser gives your function an event object with more facts.",
  ['"input"', '"keydown"', "Event object", '"mouseover"'], ["Choose the event that fits.", "Write the function.", "If you need facts about the event, add the parameter `event`.", "Add the listener with the right event name."],
  ("js-event-types", "events"), ("letters left", "Press Try it and Run. Then type in the box.", LIVE,
   L(*KEYS, "function left() {", "  let n = 20 - box.value.length;", "  let msg = `${n} left`;", "  out.textContent = msg;", "}", *on("box", "input", "left")), ["The function runs at each change, so the number is always right.", "`.length` counts the characters in the box."]),
  [("function press() {\n  let k = event.key;", "Add the parameter, so that your function gets the event.", "function press(event) {\n  let k = event.key;"),
   ('if (event.key === "enter") {', "Key names have capital letters, such as Enter and Shift.", 'if (event.key === "Enter") {')],
  [task("Easy", "Live greeting", "While someone types a name, show `Hi` and the name in the paragraph.", LIVE, L(*KEYS), L(*KEYS, "function greet() {", "  let msg = `Hi ${box.value}`;", "  out.textContent = msg;", "}", *on("box", "input", "greet")), "With `\"input\"`, you do not need a button.", test=[typed("Lea", dt("#out", "Hi Lea"), button=None)]),
   task("Medium", "Too long", "Make the text in the paragraph say `Too long` when the box has more than 8 characters, and `OK` when it does not.", LIVE, L(*KEYS), L(*KEYS, "function check() {", '  let msg = "OK";', "  if (box.value.length > 8) {", '    msg = "Too long";', "  }", "  out.textContent = msg;", "}", *on("box", "input", "check")), "The test runs at each change, so the message goes back to OK when you delete letters.",
        test=[typed("12345678", dt("#out", "OK"), button=None), typed("123456789", dt("#out", "Too long"), button=None)]),
   task("Challenge", "Up and down", "Start at 0. In the box, the `ArrowUp` key adds 1 and the `ArrowDown` key takes 1 away. Show the number in the paragraph.", LIVE, L("let n = 0;", *KEYS), L("let n = 0;", *KEYS, "function press(event) {", "  let k = event.key;", '  if (k === "ArrowUp") {', "    n++;", '  } else if (k === "ArrowDown") {', "    n--;", "  }", "  out.textContent = n;", "}", *on("box", "keydown", "press")), "Click in the box before you press the keys. This task needs a real keyboard.",
        test=[{"type": "input_then", "key": "ArrowUp", "keyOn": "#box", "checks": [dt("#out", "1")]}, {"type": "input_then", "key": "ArrowDown", "keyOn": "#box", "rounds": [{"key": "ArrowDown", "keyOn": "#box"}], "checks": [dt("#out", "-2")]}])],
  test=[typed("Hello", dt("#out", "15 left"), button=None)]),

 concept(7, "timers", "Timers",
  "`setTimeout` runs a function once, after a wait. `setInterval` runs it again and again, until you stop it with `clearInterval`. Times are in milliseconds.",
  ["Timer", "Millisecond", "setTimeout()", "setInterval()", "clearInterval()"], ["Write the function that should run.", "For one run, use `setTimeout` with the function name and the time.", "To repeat, use `setInterval` and keep the timer in a variable.", "Decide when the timer should stop.", "Stop it with `clearInterval` and that variable."],
  ("js-set-interval", "interval"), ("a clock that counts", "Press Try it and Run. The number goes up each second.", CLOCK,
   L("let n = 0;", *find("out", "#out"), "function tick() {", "  n++;", "  out.textContent = n;", "}", "setInterval(tick, 1000);"), ["There is no `clearInterval`, so this clock runs until you close the page or press Run again.", "`tick` has no brackets in the last line."]),
  [("setTimeout(hi(), 1000);", "The brackets run hi straight away.", "setTimeout(hi, 1000);"),
   ("setTimeout(hi, 5);", "This is 5 milliseconds, not 5 seconds.", "setTimeout(hi, 5000);"),
   ("clearInterval(tick);", "tick is the function. clearInterval needs the timer.", "clearInterval(timer);")],
  [task("Easy", "Wait for it", "After 2 seconds, change the paragraph to `Surprise!`.", BTN, L(*find("out", "#out")), L(*find("out", "#out"), "function pop() {", '  out.textContent = "Surprise!";', "}", "setTimeout(pop, 2000);"), "2 seconds is 2000 milliseconds.", test=[{**dt("#out", "Surprise!"), "wait": 2500}]),
   task("Medium", "Count to ten", "Count up from 0, once every 200 milliseconds. Stop at 10.", CLOCK, L("let n = 0;", *find("out", "#out")), L("let n = 0;", *find("out", "#out"), "function tick() {", "  n++;", "  out.textContent = n;", "  if (n === 10) {", "    clearInterval(timer);", "  }", "}", "let timer =", "  setInterval(tick, 200);"), "Keep the timer in a variable, so that you can stop it.", test=[{**dt("#out", "10"), "wait": 3500}]),
   task("Challenge", "Blinking text", "Toggle the class `off` on the paragraph every half second. Stop after 6 times, so that people can read it.", BTN, L("let n = 0;", *find("out", "#out")), L("let n = 0;", *find("out", "#out"), "function blink() {", '  out.classList.toggle("off");', "  n++;", "  if (n === 6) {", "    clearInterval(timer);", "  }", "}", "let timer =", "  setInterval(blink, 500);"), "6 is even, so the class is off at the end and you can see the text. Text that never stops blinking is hard to read.",
        css=FORM + L(".off {", "  visibility: hidden;", "}"), test=[{**{"type": "dom_class", "selector": "#out", "lacks": "off"}, "wait": 4200}])],
  test=[{**dt("#out", "2"), "wait": 2400}]),
]

notes = {"title": "Section 8 notes: Events and Input",
         "summary": "Step-by-step notes for Section 8: events and listeners, counter buttons, reading and checking input boxes, key and mouse events, and timers.",
         "concepts": concepts}

if __name__ == "__main__":
    for k in concepts:
        for b in [k["example"]["files"]["script.js"]] + [t[x]["script.js"] for t in k["practice"] for x in ("files", "solution_files")] + [m[x].split("\n") for m in k["mistakes"] for x in ("wrong", "right")]:
            for line in b:
                if len(line) > MAX:
                    print("LONG", k["id"], len(line), repr(line))
    json.dump(notes, open(JC / "notes-8.json", "w"), indent=1, ensure_ascii=False)
    open(JC / "notes-8.json", "a").write("\n")
    print("concepts", len(concepts), "tasks", sum(len(k["practice"]) for k in concepts))
