"""Builds content/js-course/section-8.json (JavaScript Basic, Section 8 Events and Input). Run: python3 scripts/make_js_section8.py
Page mode, with the helpers of make_js_section7.py. Diagrams: make_js_diagrams.py (section_8). Notes: make_js_notes8.py reuses T, ALT,
REM and the helpers here. Key word cards and Remember points approved by Mark 22 Dec 2026.
Code lines are 33 characters max, so addEventListener is written on three lines: use on(). Handlers are named functions, not arrows.
Checks that click and type: clicks(), types(), presses(). An action can also have "random" (a fixed Math.random) and "rounds" (more turns).
A key press check needs "keyOn": hidden check pages have no focus. TESTS holds what each example, prediction and notes solution must do
(not written to the JSON): it is for the test script."""
import html
import json

import make_js_section2 as s2
from make_js_section7 import (CSS, JC, L, MAX, NOVAR, RUNS, T_, c, cond, count_is, fill, find, has_class, lesson, makes, no_class, page,   # noqa: F401
                              page_task, predict as predict7, quiz, says, text_is, tool, uses, web as web7)

TESTS = []   # (name, index.html, styles.css, script.js, checks)

ALT = {
    "flow": "What happens with an event. Step 1, the event: someone clicks the button. Step 2, the listener hears the click. Step 3, the handler, which is a function, runs. When the page loads, the function waits. It runs again with every click.",
    "parts": "The parts of btn.addEventListener(\"click\", hi); btn says which element to watch. \"click\" says which event to wait for. hi says which function to run.",
    "brackets": "With or without brackets. \"click\", hi gives the browser the function, so it runs at each click. \"click\", hi() runs the function straight away, when the page loads, and a click does nothing.",
    "counter": "A counter button. With let count = 0 outside the function, three clicks show 1, 2 and 3. With let count = 0 inside the function, three clicks show 1, 1 and 1, because the counter starts again each time.",
    "value": "From an input box to a number. The box holds 12. box.value gives the string \"12\". Number(box.value) gives the number 12. The string plus 1 gives \"121\". The number plus 1 gives 13.",
    "check": "Checking input in order. First question: is the text empty? If yes, show Type a number. If no, second question: is it NaN? If yes, show Use digits. If no, work out the answer.",
    "events": "Four events. \"click\" is a click or a tap. \"input\" is each change to the text in a box. \"keydown\" is a key going down. \"mouseover\" is the mouse pointer moving onto an element.",
    "timeout": "setTimeout on a time line. At 0 seconds, setTimeout(hi, 2000) starts the timer, and the next line of code runs without waiting. At 2 seconds, the function hi runs, once.",
    "interval": "setInterval as a countdown. The page shows 3 at the start, 2 after 1 second, 1 after 2 seconds and 0 after 3 seconds. Then clearInterval(timer) stops the timer.",
}

T = {t["word"]: t for t in [
    T_("Event", "Something that happens on the page, such as a click or a key press.", '"click"'),
    T_("Event listener", "Code that waits for an event, then runs a function.", "btn.addEventListener( )", "addEventListener"),
    T_("Event handler", "The function that runs when the event happens.", "function hi() { }", "hi"),
    T_(".addEventListener()", "Tells an element which event to wait for and which function to run.", 'btn.addEventListener("click", hi);', ".addEventListener"),
    T_('"click"', "The event for a mouse click or a tap on a screen.", '"click"'),
    T_("Global variable", "A variable made outside every function. All your functions can use it.", "let count = 0;", "count"),
    T_("Input box", "A box on the page that people can type in.", 'input id="age"', "input"),
    T_(".value", "The text that is in an input box now.", "box.value", ".value"),
    T_("Validation", "Checking that what someone typed makes sense before you use it.", 'if (text === "")'),
    T_(".trim()", "Gives you the text without the spaces at the start and end.", "text.trim()", ".trim"),
    T_("Number.isNaN()", "Gives true if a value is NaN, and false if it is not.", "Number.isNaN(n)", "Number.isNaN"),
    T_('"input"', "The event for each change to the text in an input box.", '"input"'),
    T_('"keydown"', "The event for pressing a key.", '"keydown"'),
    T_('"mouseover"', "The event for moving the mouse pointer onto an element.", '"mouseover"'),
    T_("Event object", "Facts about the event, which the browser gives to your function.", "event.key", "event"),
    T_("Timer", "Code that runs later, or again and again.", "setTimeout(hi, 2000);"),
    T_("Millisecond", "A very short time. There are 1000 milliseconds in one second.", "1000"),
    T_("setTimeout()", "Runs a function once, after a wait.", "setTimeout(hi, 2000);", "setTimeout"),
    T_("setInterval()", "Runs a function again and again, with the same wait each time.", "setInterval(tick, 1000);", "setInterval"),
    T_("clearInterval()", "Stops a timer that repeats.", "clearInterval(timer);", "clearInterval"),
]}

REM = {n: [c(x) for x in pts] for n, pts in {
    1: ["An event is something that happens, such as a click, a key press or typing.", "Your function does not run when the page loads. It waits for the event."],
    2: ['Write the function name without brackets: `btn.addEventListener("click", hi);`', "With brackets, `hi()` runs straight away and does not wait for the click.",
        'Write `"click"` in small letters, not `"onclick"`. A wrong event name does nothing and gives no error.'],
    3: ["Make the counter outside the function. Inside, it would start again at 0 with every click.", "Change the variable first, then show it with `textContent`. The page does not update by itself."],
    4: ["`.value` gives you a string, even if someone types a number. Use `Number()` before you do maths.", "Read `.value` inside the function, so that you get what is in the box at that moment.",
        "Use `.value` for an input box and `.textContent` for a heading or paragraph."],
    5: ['Check for an empty box first, because `Number("")` gives 0, not `NaN`.', "Use `Number.isNaN(n)`. The test `n === NaN` is always false.", "Tell people how to fix the mistake, with a short message on the page."],
    6: ['Use `"input"` when the page should change while someone types.', '`event.key` tells you which key was pressed, such as `"Enter"`.',
        'Phones have no mouse pointer, so do not hide anything important behind `"mouseover"`.'],
    7: ["Timers count in milliseconds, so 1000 is one second.", "`setTimeout` runs once. `setInterval` repeats until you use `clearInterval`.", "The code after `setTimeout` does not wait. It runs first."],
    8: ["Follow four steps: read the box, check it, work out the answer, show it.", "Test your page with an empty box, with words and with a number."],
}.items()}

s2.T, s2.ALT, s2.REM, s2.c = T, ALT, REM, c   # learn() and P() from Section 2, with this section's cards
learn, P = s2.learn, s2.P

FORM = CSS + L("button, input {", "  font-size: 18px;", "  padding: 8px 12px;", "}", "#out {", "  font-size: 24px;", "}")
HOT = FORM + L(".hot {", "  background-color: #b91c1c;", "  color: white;", "}")


def web(step, index, script, css=FORM, test=()):
    """As in Section 7. test: what the example must do (for the test script)."""
    TESTS.append((step.get("title") or step["ask"], index, css, script, list(test)))
    return web7(step, index, script, css)


def predict(index, script, options, explain, ask, test, css=FORM):
    TESTS.append((ask, index, css, script, test))
    return predict7(index, script, options, explain, ask, css)


def ptask(title, text, index, starter, hint, checks, solution, css=FORM, **more):
    return page_task(title, text, index, starter, hint, checks, solution, css, **more)


def on(name, event, fn):
    """name.addEventListener("event", fn); on three lines."""
    return [f"{name}.addEventListener(", f'  "{event}", {fn}', ");"]


# ---------- checks that click and type ----------
def dt(selector, text):
    return {"type": "dom_text", "selector": selector, "is": text}


def logs(*lines):
    return {"type": "output", "lines": list(lines)}


def n_items(selector, n):
    return {"type": "dom_count", "selector": selector, "min": n, "max": n}


def act(kind, did, must, checks, **action):
    """did: what the checker did, must: what the page must do (both plain text; `code` allowed)."""
    plain = lambda s: s.replace("`", "")
    return {"type": kind, **action, "checks": checks if isinstance(checks, list) else [checks], "label": f"Works when {plain(did)}: {plain(must)}", "fail": f"Test: {c(did)}. Then {c(must)}."}


def clicks(sel, times, did, must, checks, **more):
    return act("click_then", did, must, checks, click=sel, times=times, **more)


def types(inputs, did, must, checks, click="#go", **more):
    """inputs: {selector: text}. click=None: no click."""
    if click:
        more["click"] = click
    return act("input_then", did, must, checks, inputs=[{"selector": k, "value": v} for k, v in inputs.items()], **more)


BTN = page("Button", "<h1>Hello</h1>", '<button id="go">Click me</button>', '<p id="out">Waiting...</p>')
TWO = page("Colours", "<h1>Pick a colour</h1>", '<button id="r">Red</button>', '<button id="b">Blue</button>')
COUNT = page("Counter", "<h1>Click counter</h1>", '<button id="go">Add 1</button>', '<p id="out">0</p>')


def ask_page(title, label, button="OK", id="box", extra=""):
    return page(title, f"<h1>{title}</h1>", f'<label for="{id}">{label}</label>', f'<input id="{id}"{extra}>', f'<button id="go">{button}</button>', '<p id="out"></p>')


NAME = ask_page("Say hello", "Your name", "Say hello")
AGE = ask_page("Your age", "Your age", "Work it out")
DOUBLE = ask_page("Double it", "A number", "Double it")
LIVE = page("Live text", "<h1>Live text</h1>", '<label for="box">Type here</label>', '<input id="box">', '<p id="out">Nothing yet</p>')
BOX3 = [*find("box", "#box"), *find("btn", "#go"), *find("out", "#out")]
BTN2 = [*find("btn", "#go"), *find("out", "#out")]

lessons = [
 lesson("what-events-are", "Events: Something Happens", "Find out how a page waits for you, and then reacts.",
  web(learn("A page that waits",
        P("Until now, your code ran from top to bottom and then it was finished.",
          "Real pages wait for you. You click, tap or type, and the page reacts. Each of these actions is an event.*",
          "Code that waits for an event is called an event listener.*",
          "When the event happens, a function runs. That function is the event handler.*"),
        ["Event", "Event listener", "Event handler"], None,
        ["Try it and press Run. The console shows only `Ready`. The function `hi` has not run yet.", "Now click the button in the preview. `You clicked!` appears. Click again to run the function again.",
         "The last lines join the button to the function. The next lesson explains them."],
        ("js-event-flow", "flow"), [("function hi() { }", "A handler is an ordinary function.")]),
      BTN, L(*find("btn", "#go"), "function hi() {", '  console.log("You clicked!");', "}", *on("btn", "click", "hi"), 'console.log("Ready");'),
      test=[logs("Ready"), {"type": "output", "lacks": "You clicked"}, {"type": "click_then", "click": "#go", "times": 2, "checks": [logs("Ready", "You clicked!", "You clicked!")]}]),
  web(learn("Many things to wait for",
        P("A page can have many listeners. Each one waits for its own event and runs its own function.",
          "You cannot know which button people will click first, and you do not need to. The page is ready for any order."),
        (), None,
        ["Try it and press Run. Click `Red`, then `Blue`, then `Red` again.", "Each button has its own handler: `goRed` or `goBlue`.", "Change `\"blue\"` to another colour name and run it again."],
        None, [("red.addEventListener( )", "Each element can have its own listener.")], rem=1),
      TWO, L(*find("title", "h1"), *find("red", "#r"), *find("blue", "#b"), "function goRed() {", '  title.style.color = "red";', "}", "function goBlue() {", '  title.style.color = "blue";', "}",
             *on("red", "click", "goRed"), *on("blue", "click", "goBlue")),
      test=[{"type": "click_then", "click": "#r", "checks": [{"type": "dom_style", "selector": "h1", "prop": "color", "is": "red"}]},
            {"type": "click_then", "click": "#b", "checks": [{"type": "dom_style", "selector": "h1", "prop": "color", "is": "blue"}]}]),
  quiz("Which of these is an event?", ["Someone taps a button", "A variable holds the number 5", "A heading has an id", "A CSS rule makes text red"], "An event is something that happens. The other three just are the way they are."),
  predict(BTN, L(*find("btn", "#go"), "function hi() {", '  console.log("Hi");', "}", 'console.log("Start");', *on("btn", "click", "hi"), 'console.log("End");'),
          ["Start, then End", "Start, then Hi, then End", "Hi, then Start, then End", "Only Hi"], "Nobody has clicked, so hi has not run. The rest of the code does not wait for a click.",
          "Nobody clicks the button. Predict what the console shows. Then run the code to check.", [logs("Start", "End"), {"type": "output", "lacks": "Hi"}]),
  fill("Make a handler called wave and join it to the button.", L(*find("btn", "#go"), "[[function]] wave() {", '  console.log("Hello!");', "}", "btn.addEventListener(", '  [["click"]], [[wave]]', ");"), ["let", "click", "hello"],
       "A handler is a function. The event name is a string, and then comes the name of the function."),
  ptask("Spot the bug: what is its name?", P("A click should change the paragraph to `Thank you!`, but the code stops with an error. Fix the line that has the wrong name."), BTN,
        L(*BTN2, "function thanks() {", '  out.textContent = "Thank you!";', "}", *on("btn", "click", "thank")), "Compare the name of the function with the name next to \"click\". They must be the same.",
        [clicks("#go", 1, "the checker clicks the button once", "the paragraph must say `Thank you!`", dt("#out", "Thank you!")), RUNS],
        L(*BTN2, "function thanks() {", '  out.textContent = "Thank you!";', "}", *on("btn", "click", "thanks"))),
  ptask("Your turn: write the handler", P("The listener is given. Write the function `greet`, so that a click changes the heading to `Nice to meet you!`. The heading must still say `Hello` before the click."), BTN,
        L(*find("title", "h1"), *find("btn", "#go"), "", "// Write the function greet", "", "// Given: a click runs greet", *on("btn", "click", "greet")), "Start with function greet() { and change title.textContent inside it. Put the text in a variable first if the line gets long.",
        [makes("greet"), text_is("h1", "Before a click, the heading", "Hello"), clicks("#go", 1, "the checker clicks the button once", "the heading must say `Nice to meet you!`", dt("h1", "Nice to meet you!")), NOVAR, RUNS],
        L(*find("title", "h1"), *find("btn", "#go"), "function greet() {", '  let msg = "Nice to meet you!";', "  title.textContent = msg;", "}", *on("btn", "click", "greet")))),

 lesson("listening-for-clicks", "Listening for Clicks", "Use addEventListener to join a button to a function.",
  web(learn("Which element, which event, which function",
        P("To make a button work, you answer three questions.",
          "Which element should wait? Write its name first, and then `addEventListener`.*",
          "Which event should it wait for? For a button, it is a click.*",
          "Which function should run? Write its name last.",
          "You can write all of this on one line. The code here uses three short lines, so that it fits on a phone. It works in the same way."),
        [".addEventListener()", '"click"'], None,
        ["Try it and press Run. Then click the button. The paragraph changes to `It works!`.", "Click again. The function runs again, but the text is already the same."],
        ("js-add-listener", "parts"), [('btn.addEventListener("click", hi);', "Runs hi at each click on btn.")]),
      BTN, L(*BTN2, "function show() {", '  out.textContent = "It works!";', "}", *on("btn", "click", "show")),
      test=[dt("#out", "Waiting..."), {"type": "click_then", "click": "#go", "checks": [dt("#out", "It works!")]}]),
  web(learn("The name only, no brackets",
        P("Brackets after a function name mean \"run it now\". You do not want that here. You want the browser to run it later.",
          "So give `addEventListener` only the name. Think of a phone number: you give it to a friend, and the friend calls when it is time.",
          "The code in this example has the mistake, so that you can see what it does."),
        (), None,
        ["Try it and press Run. The paragraph says `Hi!` at once, before any click.", "Look for `hi()` near the end. Delete the two brackets and press Run again.", "Now the paragraph says `Waiting...` until you click."],
        ("js-listener-brackets", "brackets"), [('"click", hi', "Right: only the name of the function.")], rem=2),
      BTN, L(*BTN2, "function hi() {", '  out.textContent = "Hi!";', "}", *on("btn", "click", "hi()")), test=[dt("#out", "Hi!"), {"type": "runs"}]),
  quiz("Which line runs the function hi at each click?", ['btn.addEventListener("click", hi);', 'btn.addEventListener("click", hi());', 'btn.addEventListener("onclick", hi);', "btn.addEventListener(click, hi);"],
       "The event name is \"click\", in quote marks. The function name has no brackets."),
  predict(BTN, L(*find("btn", "#go"), "function hi() {", '  console.log("Hi");', "}", *on("btn", "click", "hi()"), 'console.log("End");'), ["Hi, then End", "End, then Hi", "Only End", "An error"],
          "The brackets in hi() run the function straight away, before the last line.", "Nobody clicks the button. Look closely at the listener. Predict what the console shows. Then run the code to check.", [logs("Hi", "End"), {"type": "runs"}]),
  fill("Run the function show when someone clicks the button.", L(*find("btn", "#go"), "function show() {", '  console.log("Clicked");', "}", "[[btn]].[[addEventListener]](", '  [["click"]], [[show]]', ");"), ["show()", '"onclick"', "addClick"],
       "First the element, then addEventListener, then the event in quote marks and the name of the function without brackets."),
  ptask("Spot the bug: nothing happens", P("The paragraph should say `Saved!` after a click. There is no error, but the button does nothing. Fix the event name."), BTN,
        L(*BTN2, "function save() {", '  out.textContent = "Saved!";', "}", *on("btn", "onclick", "save")), 'The event is called "click". A wrong name gives no error.',
        [clicks("#go", 1, "the checker clicks the button once", "the paragraph must say `Saved!`", dt("#out", "Saved!")), RUNS], L(*BTN2, "function save() {", '  out.textContent = "Saved!";', "}", *on("btn", "click", "save"))),
  ptask("Your turn: stop and go", P("Look at `index.html`. Make both buttons work. The button with the id `red` changes the paragraph to `Stop!`. The button with the id `go` changes it to `Go!`. You need two functions and two listeners."),
        page("Traffic light", "<h1>Traffic light</h1>", '<button id="red">Red</button>', '<button id="go">Green</button>', '<p id="out">Get ready</p>'),
        L(*find("out", "#out"), "// Find the two buttons", "", "// Write two functions", "", "// Add two listeners"), "Find #red and #go first. Write one function for each button, then one addEventListener for each button.",
        [text_is("#out", "Before a click, the paragraph", "Get ready"), clicks("#red", 1, "the checker clicks the red button", "the paragraph must say `Stop!`", dt("#out", "Stop!")),
         clicks("#go", 1, "the checker clicks the green button", "the paragraph must say `Go!`", dt("#out", "Go!")), tool("addEventListener", 2), NOVAR, RUNS],
        L(*find("out", "#out"), *find("red", "#red"), *find("green", "#go"), "function halt() {", '  out.textContent = "Stop!";', "}", "function move() {", '  out.textContent = "Go!";', "}", *on("red", "click", "halt"), *on("green", "click", "move")))),

 lesson("a-counter-button", "A Counter Button", "Remember a number between clicks, and show it on the page.",
  web(learn("Count the clicks",
        P("Likes, scores and items in a basket all work in the same way: a click changes a number.",
          "The number must be kept between clicks. So make the variable at the top, outside the function.*",
          "The handler has two jobs. First it changes the number, and then it shows the number on the page."),
        ["Global variable"], None,
        ["Try it and press Run. Click the button a few times and watch the number grow.", "Change `count++` to `count += 10` and run it again.", "Put `//` in front of `out.textContent = count;`. Now `count` still grows, but you cannot see it."],
        None, [("count++;", "Adds 1 to count."), ("out.textContent = count;", "Shows the new number.")]),
      COUNT, L("let count = 0;", *BTN2, "function add() {", "  count++;", "  out.textContent = count;", "}", *on("btn", "click", "add")), test=[{"type": "click_then", "click": "#go", "times": 3, "checks": [dt("#out", "3")]}]),
  web(learn("Outside, not inside",
        P("Where you make the variable matters. This example has the variable in the wrong place.",
          "Each click runs the whole function. If `let count = 0;` is inside, every click starts with a new `count` that holds 0."),
        (), None,
        ["Try it and press Run. Click three times. The page shows `1` each time.", "Move `let count = 0;` to the top of the code, above the first line. Run it again.", "Now the page counts 1, 2, 3."],
        ("js-counter-button", "counter"), [("let count = 0;", "Put the counter above the function.")], rem=3),
      COUNT, L(*BTN2, "function add() {", "  let count = 0;", "  count++;", "  out.textContent = count;", "}", *on("btn", "click", "add")), test=[{"type": "click_then", "click": "#go", "times": 3, "checks": [dt("#out", "1")]}]),
  quiz("The variable score is now 3, but the page still says 0. What is missing?", ["A line that puts score in textContent", "A second button on the page", "A second variable called score", "A dot in front of score"],
       "The page does not update by itself. Your handler must put the new number on the page."),
  predict(COUNT, L("let n = 10;", *find("btn", "#go"), "function take() {", "  n = n - 3;", "  console.log(n);", "}", *on("btn", "click", "take")), ["7, then 4", "7, then 7", "10, then 7", "Only 4"],
          "n is outside the function, so it keeps its value: 10 - 3 is 7, and then 7 - 3 is 4.", "Someone clicks the button twice. Predict what the console shows. Then run the code and click twice to check.",
          [{"type": "click_then", "click": "#go", "times": 2, "checks": [logs("7", "4")]}]),
  fill("Add 5 points at each click and show the score.", L("// btn and out are ready", "let score = 0;", "function add() {", "  [[score]] += 5;", "  out.[[textContent]] = score;", "}", "btn.addEventListener(", '  "click", [[add]]', ");"), ["count", "add()", "style"],
       "Change the variable first, and then show it. The listener needs the name of the function without brackets."),
  ptask("Spot the bug: stuck on 1", P("The button should count 1, 2, 3, but it always shows 1. Move one line to fix it."), COUNT,
        L(*BTN2, "function like() {", "  let likes = 0;", "  likes++;", "  out.textContent = likes;", "}", *on("btn", "click", "like")), "The variable starts again at 0 with each click. Move let likes = 0; to the top, outside the function.",
        [clicks("#go", 1, "the checker clicks the button once", "the page must show `1`", dt("#out", "1")), clicks("#go", 3, "the checker clicks the button 3 times", "the page must show `3`", dt("#out", "3")), RUNS],
        L("let likes = 0;", *BTN2, "function like() {", "  likes++;", "  out.textContent = likes;", "}", *on("btn", "click", "like"))),
  ptask("Your turn: lives", P("A game starts with 5 lives. The button with the id `add` adds one life. The button with the id `hit` takes one life away. Show the number after each click. The number must never go below 0."),
        page("Lives", "<h1>Lives</h1>", '<button id="add">Add</button>', '<button id="hit">Hit</button>', '<p id="out">5</p>'), L("let lives = 5;", *find("out", "#out")),
        "Write two functions. In the one that takes a life, use if (lives > 0) before you take 1 away.",
        [clicks("#add", 2, "the checker clicks Add twice", "the page must show `7`", dt("#out", "7")), clicks("#hit", 1, "the checker clicks Hit once", "the page must show `4`", dt("#out", "4")),
         clicks("#hit", 8, "the checker clicks Hit 8 times", "the page must show `0`", dt("#out", "0")), clicks("#add", 1, "the checker clicks Add once, and then Hit 3 times", "the page must show `3`", dt("#out", "3"), rounds=[{"click": "#hit", "times": 3}]), NOVAR, RUNS],
        L("let lives = 5;", *find("out", "#out"), *find("more", "#add"), *find("less", "#hit"), "function add() {", "  lives++;", "  out.textContent = lives;", "}", "function take() {", "  if (lives > 0) {", "    lives--;", "  }", "  out.textContent = lives;", "}",
          *on("more", "click", "add"), *on("less", "click", "take")))),

 lesson("reading-an-input-box", "Reading an Input Box", "Find out what someone typed, and use it in your code.",
  web(learn("What did they type?",
        P("Many pages ask you for something: a name, a password or a search word. They use an input box.*",
          "In the HTML, it is an `<input>` tag with an id. A `<label>` next to it says what to type.",
          "In JavaScript, `value` gives you the text in the box.*"),
        ["Input box", ".value"], None,
        ["Try it and press Run. Type your name in the preview and click the button.", "`box` is the whole input box. `box.value` is only the text in it.", "Type a different name and click again. The function reads the box again each time."],
        None, [("box.value", "The text in the box now."), ('box.value = "";', "Makes the box empty.")]),
      NAME, L(*BOX3, "function greet() {", "  let name = box.value;", "  let msg = `Hi, ${name}!`;", "  out.textContent = msg;", "}", *on("btn", "click", "greet")),
      test=[{"type": "input_then", "inputs": [{"selector": "#box", "value": "Sam"}], "click": "#go", "checks": [dt("#out", "Hi, Sam!")]}]),
  web(learn("Numbers arrive as text",
        P("A value from an input box is always a string. That is a problem if you want to do maths.",
          "You know from Section 2 that `+` joins strings. So `\"12\" + 1` is `\"121\"`.",
          "Use `Number()` to turn the string into a number first."),
        (), None,
        ["Try it and press Run. Type `12` and click the button.", "The console shows `121`, because the text was joined.", "Then it shows `13`, because `Number()` made a real number."],
        ("js-input-value", "value"), [("Number(box.value)", "Turns the text in the box into a number.")], rem=4),
      AGE, L(*find("box", "#box"), *find("btn", "#go"), "function work() {", "  let text = box.value;", "  console.log(text + 1);", "  let age = Number(text);", "  console.log(age + 1);", "}", *on("btn", "click", "work")),
      test=[{"type": "input_then", "inputs": [{"selector": "#box", "value": "12"}], "click": "#go", "checks": [logs("121", "13")]}]),
  quiz("Someone types 7 in an input box. What does typeof box.value give?", ['"string"', '"number"', '"input"', '"boolean"'], "The value of an input box is always a string, even if it looks like a number."),
  predict(ask_page("A box", "A number", extra=' value="4"'), L(*find("box", "#box"), "let a = box.value;", "console.log(a + a);"), ["44", "8", "4", "NaN"],
          "a is the string \"4\", so + joins it to itself. For 8, you need Number(box.value).", "The box already has 4 in it when the page opens. Predict what the console shows. Then run the code to check.", [logs("44")]),
  fill("Read a number from the box and show the double of it.", L("function twice() {", "  let text = box.[[value]];", "  let n = [[Number]](text);", "  out.[[textContent]] = n * 2;", "}"), ["String", "text", "number"],
       "Use value for the input box, Number() to get a real number and textContent for the paragraph."),
  ptask("Spot the bug: Hi, nobody", P("Someone types a name and clicks, but the page only says `Hi, !`. The box is read too early, before anyone can type. Move one line to fix it."), NAME,
        L(*BOX3, "let name = box.value;", "function greet() {", "  let msg = `Hi, ${name}!`;", "  out.textContent = msg;", "}", *on("btn", "click", "greet")), "Move let name = box.value; so that it is the first line inside the function.",
        [types({"#box": "Sam"}, "the checker types `Sam` and clicks", "the paragraph must say `Hi, Sam!`", dt("#out", "Hi, Sam!")), types({"#box": "Li"}, "the checker types `Li` and clicks", "the paragraph must say `Hi, Li!`", dt("#out", "Hi, Li!")), RUNS],
        L(*BOX3, "function greet() {", "  let name = box.value;", "  let msg = `Hi, ${name}!`;", "  out.textContent = msg;", "}", *on("btn", "click", "greet"))),
  ptask("Your turn: add two numbers", P("Look at `index.html`. There are two boxes, with the ids `a` and `b`. When someone clicks the button, add the two numbers. Show the answer in the paragraph, like this: `Total: 12`."),
        page("Adding", "<h1>Adding</h1>", '<label for="a">First number</label>', '<input id="a">', '<label for="b">Second number</label>', '<input id="b">', '<button id="go">Add</button>', '<p id="out"></p>'),
        L(*BTN2, "// Find the two boxes", "", "// Write the function", "", "// Add the listener"), "In the function, use Number( ) on each value. Add the two numbers, then build the text with `Total: ${sum}`.",
        [types({"#a": "5", "#b": "7"}, "the checker types `5` and `7` and clicks", "the paragraph must say `Total: 12`", dt("#out", "Total: 12")), types({"#a": "20", "#b": "1.5"}, "the checker types `20` and `1.5` and clicks", "the paragraph must say `Total: 21.5`", dt("#out", "Total: 21.5")),
         tool("value", 2), NOVAR, RUNS],
        L(*BTN2, *find("one", "#a"), *find("two", "#b"), "function add() {", "  let a = Number(one.value);", "  let b = Number(two.value);", "  let sum = a + b;", "  let msg = `Total: ${sum}`;", "  out.textContent = msg;", "}", *on("btn", "click", "add")))),

 lesson("checking-input", "Checking Input", "Deal with empty boxes and words where you need a number.",
  web(learn("Is the box empty?",
        P("People make mistakes. They click too soon, or they type `ten` when you need `10`. Good code expects this.",
          "Checking what someone typed is called validation.*",
          "First, make sure that there is something in the box. A box with only spaces looks empty, so take the spaces away first.*"),
        ["Validation", ".trim()"], None,
        ["Try it and press Run. Click the button with an empty box. The page tells you what to do.", "Now type a name and click. The page says hello.", "Type only a few spaces and click. `trim()` takes them away, so the box counts as empty."],
        None, [("box.value.trim()", "The text, without spaces at the ends."), ('if (text === "") { }', "Is the box empty?")]),
      NAME, L(*BOX3, "function greet() {", "  let text = box.value.trim();", "  let msg = `Hi, ${text}!`;", '  if (text === "") {', '    msg = "Type your name.";', "  }", "  out.textContent = msg;", "}", *on("btn", "click", "greet")),
      test=[{"type": "input_then", "inputs": [{"selector": "#box", "value": v}], "click": "#go", "checks": [dt("#out", r)]} for v, r in [("", "Type your name."), ("   ", "Type your name."), (" Jo ", "Hi, Jo!")]]),
  web(learn("Is it a number?",
        P("If the text is not a number, `Number()` gives you `NaN`, which means \"not a number\".",
          "To test for it, use `Number.isNaN()`.*",
          "The order matters. Test for an empty box first, because `Number(\"\")` is 0. Without that test, an empty box would show `Double: 0`."),
        ["Number.isNaN()"], None,
        ["Try it and press Run. Type `6` and click. The page shows `Double: 12`.", "Type `six` and click. The page asks for digits.", "Click with an empty box. The page asks for a number."],
        ("js-check-input", "check"), [("Number.isNaN(n)", "true if n is NaN.")], rem=5),
      DOUBLE, L(*BOX3, "function work() {", "  let text = box.value.trim();", "  let n = Number(text);", "  let msg = `Double: ${n * 2}`;", '  if (text === "") {', '    msg = "Type a number.";', "  } else if (Number.isNaN(n)) {", '    msg = "Use digits, like 12.";', "  }", "  out.textContent = msg;", "}", *on("btn", "click", "work")),
      test=[{"type": "input_then", "inputs": [{"selector": "#box", "value": v}], "click": "#go", "checks": [dt("#out", r)]} for v, r in [("6", "Double: 12"), ("six", "Use digits, like 12."), ("", "Type a number.")]]),
  quiz('What does Number("") give you?', ["0", "NaN", "null", "An error"], "An empty string becomes 0. That is why you must test for an empty box first."),
  predict(DOUBLE, L('let n = Number("ten");', "console.log(n === NaN);", "console.log(Number.isNaN(n));"), ["false, then true", "true, then true", "true, then false", "false, then false"],
          "n is NaN, but NaN is never equal to anything, not even to itself. Only Number.isNaN() finds it.", "Predict what the console shows. Then run the code to check.", [logs("false", "true")]),
  fill("Finish the two tests.", L("let text = box.value.[[trim]]();", "let n = Number(text);", 'if (text [[===]] "") {', '  console.log("Empty");', "} else if (Number.[[isNaN]](n)) {", '  console.log("Not a number");', "}"), ["=", "NaN", "cut"],
       "trim() takes away the spaces, === compares, and Number.isNaN() finds NaN."),
  ptask("Spot the bug: Next age: NaN", P("If someone types `ten`, the page should say `Use digits.`, but it says `Next age: NaN`. Fix the condition."), AGE,
        L(*BOX3, "function work() {", "  let n = Number(box.value);", "  let msg = `Next age: ${n + 1}`;", "  if (n === NaN) {", '    msg = "Use digits.";', "  }", "  out.textContent = msg;", "}", *on("btn", "click", "work")), "NaN is never equal to anything. Use Number.isNaN(n) as the condition.",
        [types({"#box": "ten"}, "the checker types `ten` and clicks", "the paragraph must say `Use digits.`", dt("#out", "Use digits.")), types({"#box": "10"}, "the checker types `10` and clicks", "the paragraph must say `Next age: 11`", dt("#out", "Next age: 11")), RUNS],
        L(*BOX3, "function work() {", "  let n = Number(box.value);", "  let msg = `Next age: ${n + 1}`;", "  if (Number.isNaN(n)) {", '    msg = "Use digits.";', "  }", "  out.textContent = msg;", "}", *on("btn", "click", "work"))),
  ptask("Your turn: ticket desk", P("Someone types an age and clicks. If the box is empty, show `Type your age.` If it is not a number, show `Use digits.` If the age is under 12, show `Child ticket`. If not, show `Adult ticket`."),
        ask_page("Tickets", "Your age", "Get a ticket"), L(*BOX3, "// Write the function", "", "// Add the listener"), "Use an if, else if, else if, else chain. Test for the empty box first, then for NaN, then for n < 12.",
        [types({"#box": ""}, "the checker leaves the box empty and clicks", "the paragraph must say `Type your age.`", dt("#out", "Type your age.")), types({"#box": "old"}, "the checker types `old` and clicks", "the paragraph must say `Use digits.`", dt("#out", "Use digits.")),
         types({"#box": "11"}, "the checker types `11` and clicks", "the paragraph must say `Child ticket`", dt("#out", "Child ticket")), types({"#box": "12"}, "the checker types `12` and clicks", "the paragraph must say `Adult ticket`", dt("#out", "Adult ticket")), NOVAR, RUNS],
        L(*BOX3, "function sell() {", "  let text = box.value.trim();", "  let n = Number(text);", '  let msg = "Adult ticket";', '  if (text === "") {', '    msg = "Type your age.";', "  } else if (Number.isNaN(n)) {", '    msg = "Use digits.";', "  } else if (n < 12) {", '    msg = "Child ticket";', "  }", "  out.textContent = msg;", "}", *on("btn", "click", "sell")))),

 lesson("other-events", "Other Events", "React to typing, key presses and the mouse pointer.",
  web(learn("While someone types",
        P("A click is only one kind of event. You can listen for others in the same way. Only the event name changes.",
          "An input box has an event for each change to its text.*",
          "Use it for a live search, or to show how many letters are left. No button is needed."),
        ['"input"'], None,
        ["Try it and press Run. Type in the box and watch the number change with each letter.", "Delete a letter. That is a change too, so the number goes down."],
        ("js-event-types", "events"), [('box.addEventListener("input", show);', "Runs show at each change to the text.")]),
      LIVE, L(*find("box", "#box"), *find("out", "#out"), "function show() {", "  let n = box.value.length;", "  let msg = `${n} characters`;", "  out.textContent = msg;", "}", *on("box", "input", "show")),
      test=[{"type": "input_then", "inputs": [{"selector": "#box", "value": "Hello"}], "checks": [dt("#out", "5 characters")]}]),
  web(learn("Which key was it?",
        P("Games and chat boxes react to single keys.*",
          "Your function needs to know which key it was. The browser puts facts about the event in an object and gives it to your function. Add a parameter to catch it. Most people call it `event`.*",
          "`event.key` is the name of the key, such as `\"a\"`, `\"Enter\"` or `\"ArrowUp\"`."),
        ['"keydown"', "Event object"], None,
        ["Try it and press Run. Click in the box and press some keys. The page shows the name of each one.", "Press `Enter`, `Shift` and an arrow key.", "On some phones, letters show as `Unidentified`. The Enter key still works."],
        None, [("function press(event) { }", "The parameter holds facts about the event."), ('event.key === "Enter"', "Was it the Enter key?")]),
      LIVE, L(*find("box", "#box"), *find("out", "#out"), "function press(event) {", "  out.textContent = event.key;", "}", *on("box", "keydown", "press")),
      test=[{"type": "input_then", "key": "Enter", "keyOn": "#box", "checks": [dt("#out", "Enter")]}]),
  web(learn("When the pointer moves over",
        P("An element can also react when the mouse pointer moves onto it.*",
          "The opposite event is `\"mouseout\"`. It happens when the pointer leaves."),
        ['"mouseover"'], None,
        ["Try it and press Run. Move the mouse pointer onto the paragraph, and then away from it.", "On a phone, tap the paragraph. Many phones treat a tap as the pointer moving over, but do not count on it."],
        None, [('box.addEventListener("mouseover", light);', "Runs light when the pointer moves onto box.")], rem=6),
      page("Pointer", "<h1>Pointer</h1>", '<p id="out">Move over me</p>'), L(*find("box", "#out"), "function light() {", '  box.classList.add("hot");', "}", "function dark() {", '  box.classList.remove("hot");', "}", *on("box", "mouseover", "light"), *on("box", "mouseout", "dark")), HOT,
      test=[{"type": "input_then", "hover": "#out", "checks": [{"type": "dom_class", "selector": "#out", "has": "hot"}]}]),
  quiz("You want to show how many letters someone has typed, and change it with each letter. Which event is best?", ['"input"', '"click"', '"mouseover"', '"typing"'], "The \"input\" event happens at each change to the text. There is no event called \"typing\"."),
  predict(LIVE, L(*find("box", "#box"), "function show() {", "  console.log(box.value);", "}", *on("box", "input", "show")), ["c, then ca, then cat", "Only cat", "c, then a, then t", "Nothing"],
          "The function runs at each letter, and box.value is all the text in the box at that moment.", "Someone types cat, one letter at a time. Predict what the console shows. Then run the code and type cat to check.",
          [{"type": "input_then", "inputs": [{"selector": "#box", "value": v} for v in ("c", "ca", "cat")], "checks": [logs("c", "ca", "cat")]}]),
  fill("Show Sent! when someone presses Enter.", L("function press([[event]]) {", "  let k = event.[[key]];", '  if (k === [["Enter"]]) {', '    console.log("Sent!");', "  }", "}", "box.addEventListener(", '  [["keydown"]], press', ");"), ["value", "Enter", '"click"'],
       "The parameter event holds the facts, and event.key is the name of the key. Names of keys and events are strings."),
  ptask("Spot the bug: it does not follow", P("The paragraph should copy the text while someone types. Now it changes only when you click the box. Fix the event name."), LIVE,
        L(*find("box", "#box"), *find("out", "#out"), "function copy() {", "  out.textContent = box.value;", "}", *on("box", "click", "copy")), 'Which event happens at each change to the text in a box?',
        [types({"#box": "Hello"}, "the checker types `Hello` and does not click", "the paragraph must say `Hello`", dt("#out", "Hello"), click=None), RUNS],
        L(*find("box", "#box"), *find("out", "#out"), "function copy() {", "  out.textContent = box.value;", "}", *on("box", "input", "copy"))),
  ptask("Your turn: chat box", P("Make a small chat box. When someone presses `Enter` in the box, add the message to the list as a new `li`. Then make the box empty. Other keys must not add anything."),
        page("Chat", "<h1>Chat</h1>", "<ul></ul>", '<label for="box">Message</label>', '<input id="box">'), L(*find("box", "#box"), *find("list", "ul"), "", "// Write send()", "", "// Write press(event)", "", "// Add the listener"),
        "Write a function send() that creates the li, fills it, appends it and sets box.value to an empty string. In press(event), call send() if event.key is \"Enter\".",
        [types({"#box": "Hello"}, "the checker types `Hello` and presses Enter", "the list must have one item that says `Hello`", [n_items("ul li", 1), dt("ul li", "Hello")], click=None, key="Enter", keyOn="#box"),
         types({"#box": "Hello"}, "the checker types `Hello` and presses Enter", "the box must be empty again", [dt("#box", ""), n_items("ul li", 1)], click=None, key="Enter", keyOn="#box"),
         types({"#box": "Hello"}, "the checker types `Hello` and presses the Shift key", "the list must still be empty, and the box must still say `Hello`", [n_items("ul li", 0), dt("#box", "Hello"), {"type": "runs"}], click=None, key="Shift", keyOn="#box"), tool("addEventListener"), NOVAR, RUNS],
        L(*find("box", "#box"), *find("list", "ul"), "function send() {", "  let item =", '    document.createElement("li");', "  item.textContent = box.value;", "  list.append(item);", '  box.value = "";', "}", "function press(event) {", '  if (event.key === "Enter") {', "    send();", "  }", "}", *on("box", "keydown", "press")))),

 lesson("timers", "Timers", "Run code later, or again and again.",
  web(learn("Run it later",
        P("Not every event comes from a person. Time can start your code too.*",
          "Computers count short times in milliseconds.*",
          "`setTimeout` needs two things: the name of a function, and how long to wait.*",
          "The rest of your code does not wait. It carries on at once."),
        ["Timer", "Millisecond", "setTimeout()"], None,
        ["Try it and press Run. The console shows `I am first` at once.", "Two seconds later, it shows `Time is up!`.", "Change `2000` to `5000`. Now you wait for five seconds."],
        ("js-set-timeout", "timeout"), [("setTimeout(hi, 2000);", "Runs hi once, after 2 seconds.")]),
      BTN, L("function hi() {", '  console.log("Time is up!");', "}", "setTimeout(hi, 2000);", 'console.log("I am first");'), test=[{**logs("I am first", "Time is up!"), "wait": 2500}]),
  web(learn("Again and again",
        P("A clock changes every second. `setInterval` runs your function again and again.*",
          "It does not stop by itself, so keep the timer in a variable. Then you can stop it with `clearInterval`.*",
          "This example counts down from 5 and stops at 0."),
        ["setInterval()", "clearInterval()"], None,
        ["Try it and press Run. Watch the number go down each second.", "Put `//` in front of `clearInterval(timer);` and run it again. The number goes below 0 and does not stop.", "Change `1000` to `200` for a fast countdown."],
        ("js-set-interval", "interval"), [("setInterval(tick, 1000);", "Runs tick every second."), ("clearInterval(timer);", "Stops the timer.")], rem=7),
      page("Countdown", "<h1>Countdown</h1>", '<p id="out">5</p>'), L("let n = 5;", *find("out", "#out"), "function tick() {", "  n--;", "  out.textContent = n;", "  if (n === 0) {", "    clearInterval(timer);", "  }", "}", "let timer =", "  setInterval(tick, 1000);"),
      test=[{**dt("#out", "1"), "wait": 4400}]),
  quiz("How do you wait for 3 seconds with setTimeout?", ["setTimeout(hi, 3000);", "setTimeout(hi, 3);", "setTimeout(3000, hi);", "setTimeout(hi(), 3000);"], "The function name comes first, without brackets. Then comes the time: 3 seconds is 3000 milliseconds."),
  predict(BTN, L("function late() {", '  console.log("A");', "}", "setTimeout(late, 500);", 'console.log("B");'), ["B, then A", "A, then B", "Only A", "Only B"],
          "The timer waits for half a second. The last line does not wait, so B comes first.", "Predict what the console shows. Then run the code to check.", [{**logs("B", "A"), "wait": 1000}]),
  fill("Count up every second, and stop at 3.", L("let n = 0;", "function tick() {", "  n++;", "  console.log(n);", "  if (n === 3) {", "    [[clearInterval]](timer);", "  }", "}", "let timer =", "  [[setInterval]]([[tick]], [[1000]]);"), ["setTimeout", "tick()", "1"],
       "setInterval repeats, and clearInterval stops it. The function name has no brackets, and one second is 1000 milliseconds."),
  ptask("Spot the bug: below zero", P("The countdown should stop at 0, but it goes on to -1, -2 and -3. Look at what `clearInterval` gets, and fix that line."), page("Countdown", "<h1>Countdown</h1>", '<p id="out">3</p>'),
        L("let n = 3;", *find("out", "#out"), "function tick() {", "  n--;", "  out.textContent = n;", "  if (n === 0) {", "    clearInterval(tick);", "  }", "}", "let timer =", "  setInterval(tick, 300);"), "clearInterval needs the timer, not the function. In which variable is the timer?",
        [{**dt("#out", "0"), "wait": 2500, "label": "After 2.5 seconds, the page still shows 0", "fail": "The checker waited for 2.5 seconds. The page must show <code>0</code> and stay there."}, RUNS],
        L("let n = 3;", *find("out", "#out"), "function tick() {", "  n--;", "  out.textContent = n;", "  if (n === 0) {", "    clearInterval(timer);", "  }", "}", "let timer =", "  setInterval(tick, 300);")),
  ptask("Your turn: rocket launch", P("A click on the button starts a countdown. Every half second (500 milliseconds), take 1 away from `n` and show it. When `n` is 0, stop the timer and show `Lift off!` instead of the number."),
        page("Rocket", "<h1>Rocket</h1>", '<button id="go">Launch</button>', '<p id="out">3</p>'), L("let n = 3;", "let timer;", *BTN2, "", "// Write tick()", "", "// Write launch()", "", "// Add the listener"),
        "In launch(), write timer = setInterval(tick, 500); without let, because timer is made at the top. In tick(), take 1 away and show n. If n is 0, use clearInterval(timer) and show the text.",
        [{**dt("#out", "3"), "wait": 1000, "label": "Before a click, the page shows 3", "fail": "The countdown must not start before the click. Start the timer inside the function that the click runs."},
         clicks("#go", 1, "the checker clicks once and waits for 3 seconds", "the page must say `Lift off!`", dt("#out", "Lift off!"), wait=3000), tool("setInterval"), tool("clearInterval"), NOVAR, RUNS],
        L("let n = 3;", "let timer;", *BTN2, "function tick() {", "  n--;", "  out.textContent = n;", "  if (n === 0) {", "    clearInterval(timer);", '    let msg = "Lift off!";', "    out.textContent = msg;", "  }", "}", "function launch() {", "  timer = setInterval(tick, 500);", "}", *on("btn", "click", "launch")))),

 lesson("section-8-quiz-and-projects", "Quiz and Projects: Tips and Guesses", "Check what you know, then build a tip calculator and a guessing game.",
  learn("Section 8 review", "<p>Time to check what you have learned in Section 8.</p><ol><li>Answer five quiz questions.</li><li>Fill in the gaps in one piece of code.</li><li>Build two projects: Tip calculator and Guess the number.</li></ol>",
        pic=("js-event-flow", "flow"), rem=8),
  quiz("What is an event handler?", ["The function that runs when an event happens", "A button that people can click", "The name of an event, such as \"click\"", "A timer that repeats"], "The listener waits for the event, and the handler is the function that runs."),
  predict(COUNT, L("let n = 1;", *find("btn", "#go"), "function grow() {", "  n = n * 2;", "  console.log(n);", "}", *on("btn", "click", "grow")), ["2, then 4, then 8", "2, then 2, then 2", "1, then 2, then 4", "Only 8"],
          "n is outside the function, so each click doubles the last value: 2, 4, 8.", "Someone clicks the button three times. Predict what the console shows. Then run the code and click three times to check.",
          [{"type": "click_then", "click": "#go", "times": 3, "checks": [logs("2", "4", "8")]}]),
  quiz("Someone types 5 in box and 3 in box2. What does box.value + box2.value give?", ['"53"', "8", "NaN", '"8"'], "Both values are strings, so + joins them. Use Number() on each value to get 8."),
  quiz("Which line stops a countdown?", ["clearInterval(timer);", "setInterval(0);", "timer = 0;", "stopInterval(timer);"], "clearInterval() needs the variable that holds the timer."),
  predict(BTN, L("function a() {", '  console.log("A");', "}", "setTimeout(a, 300);", "a();", 'console.log("C");'), ["A, then C, then A", "A, then A, then C", "C, then A", "A, then C"],
          "a(); with brackets runs at once. Then C is shown. The timer runs a again after 300 milliseconds.", "Predict what the console shows. Then run the code to check.", [{**logs("A", "C", "A"), "wait": 800}]),
  fill("Check the box before you use the number.", L("function check() {", "  let text = box.[[value]].trim();", "  let n = [[Number]](text);", '  if (text === [[""]]) {', '    console.log("Empty");', "  } else if ([[Number.isNaN]](n)) {", '    console.log("Not a number");', "  }", "}"), ["textContent", "NaN", "null"],
       "Read the value, turn it into a number, test for an empty string and then test for NaN."),
  ptask("Project 1: Tip calculator", "<p>In some countries, people leave a tip in a restaurant. Build a page that works it out.</p><ul>"
        "<li>The box with the id <code>a</code> is for the bill, which is the price of the meal. The box with the id <code>b</code> is for the tip as a percentage, such as 15.</li>"
        "<li>When someone clicks the button, work out the tip: multiply the two numbers, then divide by 100. Use <code>Math.round()</code> to round it to a whole number.</li>"
        "<li>Show the tip and the total in the paragraph, like this: <code>Tip: 4, total: 28</code>.</li>"
        "<li>If one or both boxes are empty, show <code>Fill in both boxes.</code></li>"
        "<li>If one of them is not a number, show <code>Use digits only.</code></li></ul>"
        "<p><strong>Extra challenge:</strong> show a message if someone types a number below 0.</p>",
        page("Tip calculator", "<h1>Tip calculator</h1>", "<p>", '  <label for="a">Bill</label>', '  <input id="a">', "</p>", "<p>", '  <label for="b">Tip (%)</label>', '  <input id="b">', "</p>", '<button id="go">Work it out</button>', '<p id="out"></p>'),
        L(*BTN2, "// Find the two boxes", "", "// Write the function", "", "// Add the listener"),
        "If one value is NaN, then the total is NaN too. So you can work out the total first and test it with Number.isNaN(total). For the empty test, use || between the two conditions.",
        [types({"#a": "24", "#b": "15"}, "the checker types `24` and `15` and clicks", "the paragraph must say `Tip: 4, total: 28`", dt("#out", "Tip: 4, total: 28")), types({"#a": "50", "#b": "10"}, "the checker types `50` and `10` and clicks", "the paragraph must say `Tip: 5, total: 55`", dt("#out", "Tip: 5, total: 55")),
         types({"#a": "", "#b": "10"}, "the checker leaves the bill empty and clicks", "the paragraph must say `Fill in both boxes.`", dt("#out", "Fill in both boxes.")), types({"#a": "50", "#b": ""}, "the checker leaves the tip empty and clicks", "the paragraph must say `Fill in both boxes.`", dt("#out", "Fill in both boxes.")),
         types({"#a": "ten", "#b": "10"}, "the checker types `ten` as the bill and clicks", "the paragraph must say `Use digits only.`", dt("#out", "Use digits only.")), types({"#a": "50", "#b": "lots"}, "the checker types `lots` as the tip and clicks", "the paragraph must say `Use digits only.`", dt("#out", "Use digits only.")), NOVAR, RUNS],
        L(*BTN2, *find("box1", "#a"), *find("box2", "#b"), "function work() {", "  let a = box1.value.trim();", "  let b = box2.value.trim();", "  let bill = Number(a);", "  let rate = Number(b) / 100;", "  let part = bill * rate;", "  let tip = Math.round(part);", "  let sum = bill + tip;", "  let msg = `Tip: ${tip}, `;", "  msg += `total: ${sum}`;",
          '  if (a === "" || b === "") {', '    msg = "Fill in both boxes.";', "  } else if (Number.isNaN(sum)) {", '    msg = "Use digits only.";', "  }", "  out.textContent = msg;", "}", *on("btn", "click", "work")), project=True),
  ptask("Project 2: Guess the number", "<p>The computer picks a secret number from 1 to 10. Can you find it?</p><ul>"
        "<li>The secret number is given. Make a variable <code>tries</code> that starts at 0.</li>"
        "<li>When someone clicks the button, read the guess. If the box is empty or does not hold a number, show <code>Type a number.</code> This does not count as a try.</li>"
        "<li>If it is a number, add 1 to <code>tries</code>.</li>"
        "<li>If the guess is too small, show <code>Too low</code>. If it is too big, show <code>Too high</code>.</li>"
        "<li>If it is right, show the number of tries, like this: <code>Yes! Tries: 3</code></li></ul>"
        "<p>When you press <strong>Submit</strong>, the checker makes the secret number 5, so that it can test your game.</p>"
        "<p><strong>Extra challenge:</strong> let people press <code>Enter</code> to guess, and make the box empty after each guess.</p>",
        page("Guess the number", "<h1>Guess the number</h1>", '<label for="box">A number from 1 to 10</label>', '<input id="box">', '<button id="go">Guess</button>', '<p id="out">Good luck!</p>'),
        L("let r = Math.random() * 10;", "let secret = Math.floor(r) + 1;", *BOX3, "", "// Make tries", "", "// Write the function", "", "// Add the listener"),
        'Test for an empty box and NaN first, with ||. In the else part, add 1 to tries. Then compare the guess with secret. Remember that Number("") is 0, so an empty box needs its own test.',
        [types({"#box": "2"}, "the secret is 5 and the checker guesses `2`", "the paragraph must say `Too low`", dt("#out", "Too low"), random=0.42), types({"#box": "9"}, "the secret is 5 and the checker guesses `9`", "the paragraph must say `Too high`", dt("#out", "Too high"), random=0.42),
         types({"#box": "5"}, "the secret is 5 and the checker guesses `5`", "the paragraph must say `Yes! Tries: 1`", dt("#out", "Yes! Tries: 1"), random=0.42),
         types({"#box": "2"}, "the checker guesses `2`, then `9`, then `5`", "the paragraph must say `Yes! Tries: 3`", dt("#out", "Yes! Tries: 3"), random=0.42, rounds=[{"inputs": [{"selector": "#box", "value": v}], "click": "#go"} for v in ("9", "5")]),
         types({"#box": ""}, "the checker leaves the box empty and clicks", "the paragraph must say `Type a number.`", dt("#out", "Type a number."), random=0.42), types({"#box": "six"}, "the checker types `six`, and then guesses `5`", "the paragraph must say `Yes! Tries: 1`", dt("#out", "Yes! Tries: 1"), random=0.42, rounds=[{"inputs": [{"selector": "#box", "value": "5"}], "click": "#go"}]), NOVAR, RUNS],
        L("let r = Math.random() * 10;", "let secret = Math.floor(r) + 1;", *BOX3, "let tries = 0;", "function test(n) {", "  tries++;", "  if (n < secret) {", '    return "Too low";', "  } else if (n > secret) {", '    return "Too high";', "  }", "  return `Yes! Tries: ${tries}`;", "}",
          "function guess() {", "  let text = box.value.trim();", "  let n = Number(text);", '  let msg = "Type a number.";', '  let ok = text !== "";', "  if (ok && !Number.isNaN(n)) {", "    msg = test(n);", "  }", "  out.textContent = msg;", "}", *on("btn", "click", "guess")), project=True)),
]

# The right answer's letter for each quiz, in order: all four letters are used, and never three in a row
QUIZZES = [s for l in lessons for s in l["steps"] if s["type"] == "quiz"]
for s, letter in zip(QUIZZES, "ACBDCABDACBADCBDABC", strict=True):
    s["pos"] = "ABCD".index(letter)


if __name__ == "__main__":
    for l in lessons:
        for s in l["steps"]:
            assert s.get("html", "").count("<!--term-->") == len(s.get("terms", [])), (l["id"], s.get("title"))
            scripts = [f["script.js"] for f in (s.get("files"), s.get("solution_files")) if f] + ([s["code"]] if s["type"] == "fill" else [])
            for lines in scripts:
                for line in lines:
                    if len(line.replace("[[", "").replace("]]", "")) > MAX:
                        print("LONG", l["id"], len(line), repr(line))
    used = [t["word"] for l in lessons for s in l["steps"] for t in s.get("terms", [])]
    assert sorted(used) == sorted(T), set(T) - set(used)
    json.dump({"lessons": lessons}, open(JC / "section-8.json", "w"), indent=1, ensure_ascii=False)
    open(JC / "section-8.json", "a").write("\n")
    print("lessons", len(lessons))
