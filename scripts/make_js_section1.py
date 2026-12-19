"""Builds content/js-course/section-1.json (JavaScript Basic, Section 1 Meet JavaScript). Run: python3 scripts/make_js_section1.py
Diagrams come from scripts/make_js_diagrams.py (section_1). Notes: scripts/make_js_notes1.py reuses T, ALT, REM and the helpers here.

Sections 1 to 6 are console mode: "code", "starter" and "solution" are script.js, there are no "files", and the output shows in the
Console panel. Checks (js/js-run.js): output, uses, no_var, runs, code_has, code_lacks. Code lines stay at about 30 characters
(phone width), so console.log strings are kept short. No alert or prompt in the course."""
import json
from pathlib import Path

JC = Path(__file__).resolve().parent.parent / "content" / "js-course"
MAX = 30   # longest code line, in characters


def img(name, alt):
    return {"src": f"js-course/{name}.svg", "alt": alt, "width": 640, "height": 480}


def L(*lines):
    return list(lines)


# ---------- checks ----------
RUNS = {"type": "runs", "label": "Runs with no error", "fail": "Your code stopped with an error. Read the yellow box under your code to fix it."}


def shows(*lines, label=None, fail=None):
    """output check: these lines appear in the console, in this order (capitals and most punctuation do not matter)."""
    said = ", then ".join(lines)
    code = ", then ".join(f"<code>{l}</code>" for l in lines)
    return {"type": "output", "lines": list(lines), "label": label or f"The console shows {said}",
            "fail": fail or f"The console must show {code}, in that order. Check the spelling of the text."}


def has(text, label, fail):
    return {"type": "output", "has": text, "label": label, "fail": fail}


def lacks(text, label, fail):
    return {"type": "output", "lacks": text, "label": label, "fail": fail}


def lines_min(n, label, fail):
    return {"type": "output", "min": n, "label": label, "fail": fail}


def uses(word, n, label, fail):
    return {"type": "uses", "word": word, "min": n, "label": label, "fail": fail}


def code_has(pattern, label, fail, comments=False, flags="i"):
    c = {"type": "code_has", "pattern": pattern, "label": label, "fail": fail, "flags": flags}
    if comments:
        c["comments"] = True
    return c


def code_lacks(pattern, label, fail):
    return {"type": "code_lacks", "pattern": pattern, "label": label, "fail": fail}


ALT = {
    "layers": "Three layers of a web page. HTML is the content: words, pictures and buttons, such as a button tag. CSS is the looks: colours, sizes and layout, such as making the button red. JavaScript is the actions: what happens when someone clicks, such as running go when the button is clicked.",
    "console": "The console shows your output. Three lines of code, console.log Hello!, console.log I can count:, and console.log 1 + 2 + 3, write Hello!, I can count: and 6 in the console. In Sections 1 to 6 your code writes in the console. In Sections 7 to 9 your code changes a real web page.",
    "first": "The parts of console.log(\"Hi\");. console.log writes a line in the console. \"Hi\" is text in quote marks. The brackets hold what to show. The semicolon ends the statement. The console shows Hi.",
    "types": "Text or number? A string is text in quote marks, such as \"5\". \"5\" + \"5\" joins the text to make 55. A number has no quote marks, such as 5. 5 + 5 adds up to 10. Quote marks make a value text.",
    "maths": "Maths in JavaScript. + adds: 5 + 3 = 8. - takes away: 10 - 4 = 6. * multiplies: 6 * 7 = 42. / divides: 20 / 4 = 5. In 2 + 3 * 4, the * is worked out first, 3 * 4 = 12, then 2 + 12 = 14. In (2 + 3) * 4, the brackets come first, 5, then 5 * 4 = 20.",
    "comments": "Comments are skipped. The code has a // comment, a line that shows One, the line console.log Two switched off with // in front, a line that shows Three, and a comment between /* and */ over two lines. The console shows only One and Three.",
    "error": "Reading an error message. The console shows Uncaught ReferenceError: consol is not defined (line 2). ReferenceError is the type of error, consol is not defined says what is wrong, and line 2 says where. The steps: 1 read the line, 2 read the type, 3 fix the line, 4 run again.",
}

# Key word cards, as approved by Mark (19 Dec 2026). "say" is HTML: no angle brackets in the meanings.
T = {
    "JavaScript": {"word": "JavaScript", "say": "The language that makes web pages do things, like react to a click.", "eg": "console.log(\"Hi\");", "mark": "console.log"},
    "HTML": {"word": "HTML", "say": "Holds the content of a page: the words and pictures.", "eg": "<h1>Hello</h1>", "mark": "Hello"},
    "CSS": {"word": "CSS", "say": "Sets how a page looks: colours, sizes and layout.", "eg": "h1 { color: red; }", "mark": "color: red;"},
    "Console": {"word": "Console", "say": "A panel that shows messages from your code. Coders use it to test ideas.", "eg": "console.log(\"Test\");", "mark": "console"},
    "console.log": {"word": "console.log", "say": "Shows a message in the console.", "eg": "console.log(\"Hi\");", "mark": "console.log"},
    "Statement": {"word": "Statement", "say": "One instruction for the computer.", "eg": "console.log(\"Hi\");", "mark": "console.log(\"Hi\");"},
    "Semicolon": {"word": "Semicolon", "say": "The ; at the end of a statement, like a full stop at the end of a sentence.", "eg": "console.log(\"Hi\");", "mark": ";"},
    "Output": {"word": "Output", "say": "What your code shows when it runs.", "eg": "Hi", "mark": "Hi"},
    "Value": {"word": "Value", "say": "One piece of data, such as a word or a number.", "eg": "console.log(42);", "mark": "42"},
    "String": {"word": "String", "say": "Text inside quote marks. JavaScript shows it exactly as written.", "eg": "\"Hello\"", "mark": "\"Hello\""},
    "Number": {"word": "Number", "say": "A value with no quote marks, so JavaScript can do maths with it.", "eg": "42", "mark": "42"},
    "Operator": {"word": "Operator", "say": "A symbol that does a job, like + to add or * to multiply.", "eg": "5 * 3", "mark": "*"},
    "Expression": {"word": "Expression", "say": "Values and operators that JavaScript works out to one answer.", "eg": "2 + 3 * 4", "mark": "2 + 3 * 4"},
    "Comment": {"word": "Comment", "say": "A note for people. JavaScript skips it.", "eg": "// say hello", "mark": "// say hello"},
    "Block comment": {"word": "Block comment", "say": "A comment over several lines, between /* and */.", "eg": "/* My first program */", "mark": "/* My first program */"},
    "Bug": {"word": "Bug", "say": "A mistake in code that makes it go wrong.", "eg": "consol.log(\"Hi\");", "mark": "consol"},
    "Error message": {"word": "Error message", "say": "A message that says why JavaScript could not run your code, and on which line.", "eg": "ReferenceError (line 2)", "mark": "(line 2)"},
    "SyntaxError": {"word": "SyntaxError", "say": "The code is not written in a way JavaScript understands, like a missing bracket.", "eg": "console.log(\"Hi\";", "mark": "\"Hi\";"},
    "ReferenceError": {"word": "ReferenceError", "say": "JavaScript does not know a name you used. It is often a spelling mistake.", "eg": "consol.log(\"Hi\");", "mark": "consol"},
    "Debugging": {"word": "Debugging", "say": "Finding and fixing bugs.", "eg": "consol.log becomes console.log", "mark": "console.log"},
}

REM = {
    1: ["HTML is the content, CSS is the looks, JavaScript is the actions.",
        "JavaScript runs in every web browser.",
        "In Sections 1 to 6, your code shows its results in the console."],
    2: ["<code>console.log( )</code> shows what is inside its brackets.",
        "Text goes inside quote marks.",
        "End each statement with a semicolon.",
        "JavaScript runs your lines from top to bottom."],
    3: ["Strings go in quote marks; numbers do not.",
        "<code>\"5\"</code> is a string, <code>5</code> is a number.",
        "Use the same kind of quote mark at both ends."],
    4: ["<code>+</code> adds, <code>-</code> takes away, <code>*</code> multiplies, <code>/</code> divides.",
        "<code>*</code> and <code>/</code> are worked out before <code>+</code> and <code>-</code>.",
        "Brackets are worked out first.",
        "<code>\"2\" + \"2\"</code> joins the text to make <code>\"22\"</code>."],
    5: ["<code>//</code> makes the rest of the line a comment.",
        "<code>/*</code> and <code>*/</code> wrap a comment over many lines.",
        "Put <code>//</code> in front of a line to switch it off without deleting it."],
    6: ["Read the line number first.",
        "SyntaxError means the code is written wrongly.",
        "ReferenceError means a name is unknown, often misspelt.",
        "Fix the first error, then run again."],
    7: ["A program is a list of statements, run from top to bottom.",
        "Test your code often: run it after each new line."],
}

lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "what-javascript-is", "title": "What JavaScript Is",
 "summary": "Find out what JavaScript does on a web page, meet the console where your code writes its output, and run your first program.",
 "steps": [
  {"type": "learn", "title": "Three layers",
   "html": "<p>A web page is made of three languages, like three layers.</p>"
           "<p><strong>HTML</strong> holds the content: the words, pictures and buttons. You met it in HTML Basic.</p><!--term-->"
           "<p><strong>CSS</strong> sets the looks: colours, sizes and layout.</p><!--term-->"
           "<p><strong>JavaScript</strong> adds the actions. It makes a page do things: show a message, add up a score, or react when someone clicks a button.</p><!--term-->",
   "terms": [T["HTML"], T["CSS"], T["JavaScript"]],
   "image": img("js-three-layers", ALT["layers"]),
   "code": L('console.log("Hi!");', 'console.log("I am code!");'),
   "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>Run</strong>.</li><li>Your two messages appear in the <strong>Console</strong> under the code.</li><li>Change <code>Hi!</code> to <code>Hello!</code> and press Run again.</li></ul>",
   "cheat": [{"code": "console.log(\"Hi!\");", "say": "JavaScript. Shows Hi! in the console."}]},
  {"type": "quiz", "ask": "Which layer of a web page reacts when someone clicks a button?",
   "options": ["JavaScript", "HTML", "CSS", "The browser tab"], "answer": 0,
   "explain": "JavaScript is the actions layer. HTML holds the button, and CSS colours it, but JavaScript decides what happens when it is clicked."},
  {"type": "learn", "title": "The console",
   "html": "<p>Programmers test their ideas in the <strong>console</strong>. It is a panel where your code can write messages.</p><!--term-->"
           "<p>Every web browser has a console built in, for checking code. In this course the console sits right under the editor, so you can see it at once.</p>"
           "<p>In Sections 1 to 6 your code writes in the console. In Sections 7 to 9 it changes a real web page.</p>",
   "terms": [T["Console"]],
   "image": img("js-console", ALT["console"]),
   "code": L('console.log("Hello!");', 'console.log("I can count:");', "console.log(1 + 2 + 3);"),
   "after": "<ul><li>Try it and press Run. The console shows three lines.</li><li>The last line shows <code>6</code>: JavaScript worked out 1 + 2 + 3 for you.</li><li>Change it to <code>1 + 2 + 3 + 4</code> and run it again.</li></ul>",
   "cheat": [{"code": "console.log(1 + 2);", "say": "Works out the sum and shows 3."}],
   "remember": REM[1]},
  {"type": "quiz", "predict": True, "ask": "Predict what the console shows. Choose your answer, then run the code to check.",
   "code": L('console.log("Robots");', 'console.log("rule!");'),
   "options": ["Robots on one line, then rule! on the next line", "Robots rule! on one line", "rule! on one line, then Robots on the next line", "Nothing, because there is no web page"], "answer": 0,
   "explain": "Each console.log writes its own line, and JavaScript runs the lines from top to bottom. A program does not need a web page to use the console."},
  {"type": "fill", "ask": "Complete the line so the console shows Hello!",
   "code": L('[[console]].[[log]]("Hello!");'),
   "extra": ["Console", "print", "write"],
   "explain": "The command is console.log, all in small letters. JavaScript cares about capital letters, so Console does not work."},
  {"type": "code", "title": "Spot the bug: a capital letter",
   "html": "<p>This program should show <code>I am code!</code>, but it stops with an error. Press <strong>Run</strong> and read the yellow box. Then fix the bug.</p>",
   "starter": L('Console.log("I am code!");'),
   "hint": "JavaScript cares about capital letters. Change Console to console.",
   "checks": [RUNS, shows("I am code!")],
   "solution": L('console.log("I am code!");')},
  {"type": "code", "title": "Your turn: about me",
   "html": "<p>Write two lines of code with <code>console.log</code>:</p><ul><li>one that shows your name, like <code>I am Sam.</code></li><li>one that shows your favourite food, like <code>I like pizza.</code></li></ul><p>Press Run to see your lines, then Submit.</p>",
   "starter": L("// Write your code here"),
   "hint": "Write console.log(\"I am Sam.\"); on one line and console.log(\"I like pizza.\"); on the next. Use your own words.",
   "checks": [uses("console.log", 2, "Uses console.log at least twice", "Write two lines, each with <code>console.log( );</code>."),
              lines_min(2, "The console shows at least two lines", "Your code must show two lines in the console. Did you press Run?"), RUNS],
   "solution": L('console.log("I am Sam.");', 'console.log("I like pizza.");')},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "your-first-line", "title": "Your First Line",
 "summary": "Write console.log statements, learn the parts of a line of JavaScript, and see that code runs from top to bottom.",
 "steps": [
  {"type": "learn", "title": "console.log",
   "html": "<p><strong>console.log</strong> shows a message in the console. Whatever you put inside its brackets is what it shows.</p><!--term-->"
           "<p>A line like <code>console.log(\"Hi\");</code> is a <strong>statement</strong>: one instruction for the computer.</p><!--term-->"
           "<p>What your code shows when it runs is called its <strong>output</strong>.</p><!--term-->",
   "terms": [T["console.log"], T["Statement"], T["Output"]],
   "image": img("js-first-line", ALT["first"]),
   "code": L('console.log("Hi");'),
   "after": "<ul><li>Try it and press Run. The output is <code>Hi</code>, without the quote marks.</li><li>The quote marks tell JavaScript where the text starts and ends.</li><li>Change <code>Hi</code> to your name and run it again.</li></ul>",
   "cheat": [{"code": "console.log(\"Hi\");", "say": "A statement that shows Hi."}]},
  {"type": "quiz", "ask": "What does console.log(\"Good luck\"); show in the console?",
   "options": ["Good luck", "\"Good luck\"", "console.log", "Nothing until the page loads"], "answer": 0,
   "explain": "console.log shows what is inside the brackets. The quote marks only mark where the text starts and ends, so they are not shown."},
  {"type": "learn", "title": "Top to bottom",
   "html": "<p>A program is a list of statements. JavaScript runs them one at a time, from the top line to the bottom line.</p>"
           "<p>Each statement ends with a <strong>semicolon</strong>. It works like a full stop at the end of a sentence.</p><!--term-->"
           "<p>Put each statement on its own line. It makes your code easy to read.</p>",
   "terms": [T["Semicolon"]],
   "code": L('console.log("Ready");', 'console.log("Steady");', 'console.log("Go!");'),
   "after": "<ul><li>Try it and press Run. The lines appear in the same order as the code.</li><li>Move the <code>Go!</code> line to the top and run it again.</li></ul>",
   "cheat": [{"code": "console.log(\"A\");\nconsole.log(\"B\");", "say": "Two statements: A is shown, then B."}],
   "remember": REM[2]},
  {"type": "quiz", "predict": True, "ask": "Predict what the console shows. Choose your answer, then run the code to check.",
   "code": L('console.log("3");', 'console.log("2");', 'console.log("1");', 'console.log("Go!");'),
   "options": ["3, 2, 1 and Go! on four lines", "Go!, 1, 2 and 3 on four lines", "3 2 1 Go! on one line", "Only Go!, because it is the last line"], "answer": 0,
   "explain": "JavaScript runs the statements from top to bottom, and each console.log writes a new line."},
  {"type": "fill", "ask": "Complete the statement so it shows Hi.",
   "code": L('console.log[[(]]"Hi"[[)]][[;]]'),
   "extra": ["{", "}", ":"],
   "explain": "Round brackets go round what to show, and a semicolon ends the statement."},
  {"type": "code", "title": "Spot the bug: a missing bracket",
   "html": "<p>This should show <code>Ready</code>, but nothing appears. Press <strong>Run</strong> and read the yellow box. Then fix the bug.</p>",
   "starter": L('console.log("Ready";'),
   "hint": "Every ( needs a ). Put a ) after \"Ready\", before the semicolon.",
   "checks": [RUNS, shows("Ready")],
   "solution": L('console.log("Ready");')},
  {"type": "code", "title": "Your turn: countdown",
   "html": "<p>Make a rocket countdown. The console should show these four lines, in this order:</p><ul><li><code>3</code></li><li><code>2</code></li><li><code>1</code></li><li><code>Blast off!</code></li></ul>",
   "starter": L('console.log("3");'),
   "hint": "Add three more lines under the first one: console.log(\"2\"); then console.log(\"1\"); then console.log(\"Blast off!\");",
   "checks": [shows("3", "2", "1", "Blast off!"), RUNS],
   "solution": L('console.log("3");', 'console.log("2");', 'console.log("1");', 'console.log("Blast off!");')},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "text-and-numbers", "title": "Text and Numbers",
 "summary": "Tell strings and numbers apart: text goes in quote marks, numbers do not.",
 "steps": [
  {"type": "learn", "title": "Strings",
   "html": "<p>Each piece of data in a program is a <strong>value</strong>. Words and numbers are both values.</p><!--term-->"
           "<p>Text is called a <strong>string</strong>, because it is a string of letters. A string goes inside quote marks.</p><!--term-->"
           "<p>You can use double quotes <code>\"</code> or single quotes <code>'</code>. Use the same kind at both ends.</p>",
   "terms": [T["Value"], T["String"]],
   "image": img("js-string-number", ALT["types"]),
   "code": L('console.log("Hello");', "console.log('Hi there');", 'console.log("I am 12.");'),
   "after": "<ul><li>Try it and press Run. Both kinds of quote marks work.</li><li>A string can hold numbers too, like <code>\"I am 12.\"</code>. They are just text.</li></ul>",
   "cheat": [{"code": "\"Hello\"\n'Hello'", "say": "Strings: text in quote marks."}]},
  {"type": "quiz", "ask": "Which of these values is a string?",
   "options": ["\"cat\"", "7", "3.5", "100"], "answer": 0,
   "explain": "\"cat\" is in quote marks, so it is a string. The others have no quote marks, so they are numbers."},
  {"type": "learn", "title": "Numbers",
   "html": "<p>A <strong>number</strong> has no quote marks. JavaScript can do maths with numbers.</p><!--term-->"
           "<p>Numbers can be whole, like <code>42</code>, or have a decimal point, like <code>3.5</code>. Never put a comma in a number: write <code>1000</code>, not 1,000.</p>"
           "<p><code>42</code> and <code>\"42\"</code> look the same in the console, but they are not the same. You will see why in the next lesson.</p>",
   "terms": [T["Number"]],
   "code": L("console.log(42);", "console.log(3.5);", 'console.log("42");'),
   "after": "<ul><li>Try it and press Run. <code>42</code> and <code>\"42\"</code> both show 42.</li><li>Change the first line to <code>console.log(40 + 2);</code>. JavaScript works it out.</li></ul>",
   "cheat": [{"code": "console.log(42);", "say": "Shows the number 42. No quote marks."}],
   "remember": REM[3]},
  {"type": "quiz", "predict": True, "ask": "Predict what the console shows. Choose your answer, then run the code to check.",
   "code": L('console.log("7 + 1");'),
   "options": ["7 + 1", "8", "71", "An error"], "answer": 0,
   "explain": "Everything inside the quote marks is text, so JavaScript shows it exactly as written. It does no maths on a string."},
  {"type": "fill", "ask": "Complete the code: show the text Hello, then the number 42 (a number, not text).",
   "code": L("console.log([[\"Hello\"]]);", "console.log([[42]]);"),
   "extra": ["Hello", "\"42\"", "'Hello\""],
   "explain": "Text needs quote marks, the same kind at both ends. A number has no quote marks."},
  {"type": "code", "title": "Spot the bug: odd quote marks",
   "html": "<p>This should show <code>Good morning</code>, but it stops with an error. Press <strong>Run</strong> and read the yellow box. Then fix the bug.</p>",
   "starter": L("console.log(\"Good morning');"),
   "hint": "The string starts with \" but ends with '. Use the same quote mark at both ends.",
   "checks": [RUNS, shows("Good morning")],
   "solution": L('console.log("Good morning");')},
  {"type": "code", "title": "Your turn: planet facts",
   "html": "<p>Write two lines:</p><ul><li>one that shows the name of a planet as a <strong>string</strong>, like <code>\"Mars\"</code></li><li>one that shows how many moons it has as a <strong>number</strong>, with no quote marks, like <code>2</code></li></ul>",
   "starter": L("// Planet name, then moons"),
   "hint": "Write console.log(\"Mars\"); then console.log(2); Mars has 2 moons, and Earth has 1.",
   "checks": [code_has("console\\.log\\(\\s*[\"'][^\"']+[\"']\\s*\\)", "One console.log shows a string", "Show the planet's name in quote marks, like <code>console.log(\"Mars\");</code>."),
              code_has("console\\.log\\(\\s*\\d+(\\.\\d+)?\\s*\\)", "One console.log shows a number with no quote marks", "Show the number of moons with no quote marks, like <code>console.log(2);</code>."),
              lines_min(2, "The console shows two lines", "Your code must show two lines in the console."), RUNS],
   "solution": L('console.log("Mars");', "console.log(2);")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "simple-maths", "title": "Simple Maths",
 "summary": "Add, take away, multiply and divide in the console, learn which part is worked out first, and see what + does to strings.",
 "steps": [
  {"type": "learn", "title": "Maths operators",
   "html": "<p>JavaScript can do maths. A symbol that does a job is called an <strong>operator</strong>.</p><!--term-->"
           "<ul><li><code>+</code> adds</li><li><code>-</code> takes away</li><li><code>*</code> multiplies (a star, not an x)</li><li><code>/</code> divides</li></ul>"
           "<p>Put the sum inside console.log with no quote marks. JavaScript works it out and shows the answer.</p>",
   "terms": [T["Operator"]],
   "image": img("js-maths", ALT["maths"]),
   "code": L("console.log(5 + 3);", "console.log(10 - 4);", "console.log(6 * 7);", "console.log(20 / 4);"),
   "after": "<ul><li>Try it and press Run. The console shows 8, 6, 42 and 5.</li><li>Change <code>20 / 4</code> to <code>7 / 2</code>. Division can give a decimal: 3.5.</li></ul>",
   "cheat": [{"code": "+  -  *  /", "say": "Add, take away, multiply, divide."}]},
  {"type": "quiz", "ask": "Which operator multiplies two numbers?",
   "options": ["*", "x", "/", "%"], "answer": 0,
   "explain": "JavaScript uses a star, *, to multiply. The letter x is not an operator, and / divides."},
  {"type": "learn", "title": "Which part first?",
   "html": "<p>A sum like <code>2 + 3 * 4</code> is an <strong>expression</strong>. JavaScript works it out to one answer.</p><!--term-->"
           "<p>It uses the same order as maths lessons: <code>*</code> and <code>/</code> come before <code>+</code> and <code>-</code>. Brackets come first of all.</p>"
           "<p>Watch out: with strings, <code>+</code> does not add. It joins the text together.</p>",
   "terms": [T["Expression"]],
   "code": L("console.log(2 + 3 * 4);", "console.log((2 + 3) * 4);", 'console.log("2" + "2");', "console.log(2 + 2);"),
   "after": "<ul><li>Try it and press Run. The first line shows 14, the second shows 20.</li><li><code>\"2\" + \"2\"</code> shows 22: the two strings are joined. <code>2 + 2</code> shows 4.</li></ul>",
   "cheat": [{"code": "(2 + 3) * 4", "say": "Brackets first, so this is 20."},
             {"code": "\"2\" + \"2\"", "say": "Joins two strings: \"22\"."}],
   "remember": REM[4]},
  {"type": "quiz", "predict": True, "ask": "Predict what the console shows. Choose your answer, then run the code to check.",
   "code": L("console.log(10 - 2 * 3);"),
   "options": ["4", "24", "10 - 2 * 3", "7"], "answer": 0,
   "explain": "* comes before -, so JavaScript works out 2 * 3 = 6 first, then 10 - 6 = 4."},
  {"type": "fill", "ask": "Complete the code to show 6 times 7, then 10 divided by 2.",
   "code": L("console.log(6 [[*]] 7);", "console.log(10 [[/]] 2);"),
   "extra": ["x", "+", "\\"],
   "explain": "* multiplies and / divides. The letter x and the backslash \\ are not operators in JavaScript."},
  {"type": "code", "title": "Spot the bug: 105 instead of 15",
   "html": "<p>This should show <code>15</code>, but it shows <code>105</code>. Press <strong>Run</strong> to see it. Then fix the bug.</p>",
   "starter": L('console.log("10" + 5);'),
   "hint": "\"10\" is a string, so + joins it to 5. Take away the quote marks so 10 is a number.",
   "checks": [shows("15", label="The console shows 15", fail="The console must show 15. Check that both values are numbers, with no quote marks."),
              code_lacks("[\"']10[\"']", "10 is a number, not a string", "Take the quote marks away from 10."), RUNS],
   "solution": L("console.log(10 + 5);")},
  {"type": "code", "title": "Your turn: pizza party",
   "html": "<p>A pizza has 8 slices. You buy 3 pizzas.</p><ul><li>Show how many slices there are in total.</li><li>Let JavaScript work it out with an operator. Do not type the answer yourself.</li></ul>",
   "starter": L("// 3 pizzas, 8 slices each"),
   "hint": "Write console.log(3 * 8); under the comment.",
   "checks": [has("24", "The console shows 24", "The console must show the total number of slices: 24."),
              code_has("\\d\\s*\\*\\s*\\d", "Uses * to multiply", "Use the * operator to multiply the two numbers."),
              code_lacks("\\b24\\b", "JavaScript works out the answer", "Do not type 24 yourself. Let JavaScript multiply 3 by 8."), RUNS],
   "solution": L("// 3 pizzas, 8 slices each", "console.log(3 * 8);")},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "comments", "title": "Comments",
 "summary": "Write notes in your code with // and /* */, and switch a line off without deleting it.",
 "steps": [
  {"type": "learn", "title": "Notes for people",
   "html": "<p>A <strong>comment</strong> is a note in your code for people to read. JavaScript skips it.</p><!--term-->"
           "<p>Two slashes <code>//</code> start a comment. Everything after them, to the end of the line, is skipped.</p>"
           "<p>A comment can be on its own line, or at the end of a line of code.</p>",
   "terms": [T["Comment"]],
   "image": img("js-comments", ALT["comments"]),
   "code": L("// Say hello", 'console.log("Hello!");', 'console.log("Bye!"); // end'),
   "after": "<ul><li>Try it and press Run. Only Hello! and Bye! appear. The comments are not shown.</li><li>Add a comment of your own on a new line and run it again.</li></ul>",
   "cheat": [{"code": "// a note", "say": "A comment to the end of the line."}]},
  {"type": "quiz", "ask": "What does JavaScript do with a comment?",
   "options": ["It skips it", "It shows it in the console", "It shows it as an error", "It runs it last"], "answer": 0,
   "explain": "Comments are for people, so JavaScript skips them. They never appear in the console."},
  {"type": "learn", "title": "Longer notes and switching lines off",
   "html": "<p>A <strong>block comment</strong> can cover many lines. It starts with <code>/*</code> and ends with <code>*/</code>.</p><!--term-->"
           "<p>Coders also use <code>//</code> to switch a line off for a while, to test something. This is called commenting out. Delete the <code>//</code> to switch the line back on.</p>",
   "terms": [T["Block comment"]],
   "code": L("/* My first program", "   by Sam */", 'console.log("One");', '// console.log("Two");', 'console.log("Three");'),
   "after": "<ul><li>Try it and press Run. Two is not shown, because its line is commented out.</li><li>Delete the <code>//</code> in front of the Two line and run it again.</li></ul>",
   "cheat": [{"code": "/* a note\n   on two lines */", "say": "A block comment."},
             {"code": "// console.log(\"Two\");", "say": "A line switched off."}],
   "remember": REM[5]},
  {"type": "quiz", "predict": True, "ask": "Predict what the console shows. Choose your answer, then run the code to check.",
   "code": L('console.log("A");', '// console.log("B");', 'console.log("C");'),
   "options": ["A, then C", "A, then B, then C", "Only B", "An error on line 2"], "answer": 0,
   "explain": "Line 2 starts with //, so the whole line is a comment and JavaScript skips it. Only A and C are shown."},
  {"type": "fill", "ask": "Complete the comments: one to the end of a line, and one over two lines.",
   "code": L("[[//]] show the score", "[[/*]] Game by Ana", "   Version 1 [[*/]]"),
   "extra": ["<!--", "#", "-->"],
   "explain": "// starts a one-line comment. A block comment starts with /* and ends with */. <!-- and # are comments in other languages, not JavaScript."},
  {"type": "code", "title": "Spot the bug: a note with no slashes",
   "html": "<p>The first line is meant to be a note, but JavaScript tries to run it as code. Press <strong>Run</strong> and read the yellow box. Then make the first line a comment.</p>",
   "starter": L("Say hello to everyone", 'console.log("Hello!");'),
   "hint": "Put // at the start of the first line.",
   "checks": [RUNS, shows("Hello!"),
              code_has("^\\s*//", "The first line is a comment", "Put <code>//</code> at the start of the first line.", comments=True, flags="")],
   "solution": L("// Say hello to everyone", 'console.log("Hello!");')},
  {"type": "code", "title": "Your turn: secret line",
   "html": "<p>Change this program:</p><ul><li>Add a comment on a new first line that says what the program does.</li><li>Switch off the line that shows <code>Secret</code> by commenting it out. Do not delete it.</li></ul><p>The console should show only <code>Hi</code> and <code>Bye</code>.</p>",
   "starter": L('console.log("Hi");', 'console.log("Secret");', 'console.log("Bye");'),
   "hint": "Add a line like // Says hi and bye at the top. Then put // in front of console.log(\"Secret\");",
   "checks": [shows("Hi", "Bye"),
              lacks("Secret", "The console does not show Secret", "Put <code>//</code> in front of the Secret line to switch it off."),
              code_has("//\\s*console\\.log\\(\\s*[\"']Secret", "The Secret line is still there, commented out", "Do not delete the Secret line. Put <code>//</code> in front of it.", comments=True),
              code_has("^\\s*(//|/\\*)", "The program starts with a comment", "Add a comment on a new first line that says what the program does.", comments=True, flags=""),
              RUNS],
   "solution": L("// Says hi and bye", 'console.log("Hi");', '// console.log("Secret");', 'console.log("Bye");')},
 ]})

# ---------- Lesson 6 ----------
lessons.append({"id": "reading-errors", "title": "Reading an Error Message",
 "summary": "Read an error message: find the line, see what kind of error it is, fix it and run again.",
 "steps": [
  {"type": "learn", "title": "Bugs and error messages",
   "html": "<p>Everyone makes mistakes in code, even experts. A mistake that makes code go wrong is called a <strong>bug</strong>.</p><!--term-->"
           "<p>When JavaScript cannot carry on, it writes an <strong>error message</strong> in the console, in red. It says what went wrong and on which line.</p><!--term-->"
           "<p>The editor also explains the error in plain words in a yellow box.</p>",
   "terms": [T["Bug"], T["Error message"]],
   "image": img("js-error-message", ALT["error"]),
   "code": L('console.log("Line 1 works");', 'consol.log("Line 2");', 'console.log("Line 3");'),
   "after": "<ul><li>Try it and press Run. Line 1 runs. Then line 2 stops the program, so line 3 never runs.</li><li>Read the red message: it says <code>ReferenceError</code> and <code>line 2</code>.</li><li>Fix <code>consol</code> to <code>console</code> and run it again.</li></ul>",
   "cheat": [{"code": "Uncaught ReferenceError: ... (line 2)", "say": "An error message: its type, what is wrong, and the line."}]},
  {"type": "quiz", "ask": "An error message appears. What should you read first?",
   "options": ["The line number", "The last word of the message", "Your first line of code", "Nothing: press Run again"], "answer": 0,
   "explain": "The line number tells you where to look. Then read the type of error and what is wrong."},
  {"type": "learn", "title": "Two kinds of error",
   "html": "<p>A <strong>SyntaxError</strong> means the code is not written in a way JavaScript understands, like a missing bracket or quote mark. JavaScript checks every line before it starts, so with a SyntaxError no line runs at all.</p><!--term-->"
           "<p>A <strong>ReferenceError</strong> means JavaScript does not know a name you used. It is often a spelling mistake. The lines before it do run.</p><!--term-->"
           "<p>Finding and fixing bugs is called <strong>debugging</strong>. Different browsers word their messages a little differently, but the type and the line number are always there.</p><!--term-->",
   "terms": [T["SyntaxError"], T["ReferenceError"], T["Debugging"]],
   "code": L('console.log("Start");', 'console.log("Hi";'),
   "after": "<ul><li>Try it and press Run. Nothing is shown, not even <code>Start</code>, because line 2 has a SyntaxError.</li><li>Add the missing <code>)</code> on line 2 and run it again.</li></ul>",
   "cheat": [{"code": "SyntaxError", "say": "Code written wrongly. Nothing runs."},
             {"code": "ReferenceError", "say": "An unknown name, often misspelt."}],
   "remember": REM[6]},
  {"type": "quiz", "predict": True, "ask": "Predict what the console shows. Choose your answer, then run the code to check.",
   "code": L('console.log("One");', 'console.log("Two");', 'Console.log("Three");'),
   "options": ["One and Two, then a ReferenceError on line 3", "One, Two and Three", "A SyntaxError, and nothing else", "Only an error on line 1"], "answer": 0,
   "explain": "Lines 1 and 2 run. Line 3 uses Console with a capital C, a name JavaScript does not know, so it stops with a ReferenceError."},
  {"type": "quiz", "ask": "Which kind of error comes from a missing bracket?",
   "options": ["SyntaxError", "ReferenceError", "A comment", "There is no error"], "answer": 0,
   "explain": "A missing bracket means the code is not written correctly, so it is a SyntaxError. A ReferenceError is about an unknown name."},
  {"type": "fill", "ask": "Fix both bugs: the spelling of console and the missing bracket.",
   "code": L('[[console]].log("Fixed!"[[)]];'),
   "extra": ["Console", "consol", "}"],
   "explain": "console is spelt with a small c and an e at the end, and every ( needs a )."},
  {"type": "code", "title": "Spot the bug: two bugs",
   "html": "<p>This program has two bugs. It should show <code>Debugging</code>, <code>is fun</code> and <code>for me!</code>. Fix the first error, run again, then fix the next one.</p>",
   "starter": L('console.log("Debugging");', 'consle.log("is fun");', 'console.log("for me!";'),
   "hint": "Line 3 is missing a ) before the semicolon. Line 2 should say console, not consle.",
   "checks": [RUNS, shows("Debugging", "is fun", "for me!")],
   "solution": L('console.log("Debugging");', 'console.log("is fun");', 'console.log("for me!");')},
  {"type": "code", "title": "Your turn: fix and add",
   "html": "<p>The robot's list of skills has two bugs.</p><ul><li>Fix both bugs.</li><li>Then add a third skill of your own on a new line, like <code>- dance</code>.</li></ul>",
   "starter": L('console.log("My robot can:");', 'console.log("- walk";', 'Console.log("- talk");'),
   "hint": "Line 2 needs a ) before the semicolon. Line 3 needs a small c in console. Then add console.log(\"- dance\"); at the end.",
   "checks": [RUNS, shows("My robot can:", "- walk", "- talk"),
              lines_min(4, "The console shows a third skill", "Add a fourth line that shows one more skill.")],
   "solution": L('console.log("My robot can:");', 'console.log("- walk");', 'console.log("- talk");', 'console.log("- dance");')},
 ]})

# ---------- Lesson 7 ----------
lessons.append({"id": "section-1-quiz-and-project", "title": "Section 1 Quiz and Project",
 "summary": "Check what you know about console.log, strings, numbers, maths, comments and errors, then build Robot says hello.",
 "steps": [
  {"type": "learn", "title": "Section 1 review",
   "html": "<p>Time to check what you have learned in Section 1.</p><ol><li>Answer seven quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: Robot says hello.</li></ol><p>Look at the picture to remember the parts of a line of JavaScript.</p>",
   "image": img("js-first-line", ALT["first"]),
   "remember": REM[7]},
  {"type": "quiz", "ask": "Which line shows the text Hello in the console?",
   "options": ["console.log(\"Hello\");", "console.log(Hello);", "Console.log(\"Hello\");", "log.console(\"Hello\");"], "answer": 0,
   "explain": "console.log is in small letters, and text goes inside quote marks. Without quote marks, Hello would be an unknown name."},
  {"type": "quiz", "ask": "True or false? JavaScript runs your lines from the bottom to the top.",
   "options": ["True", "False"], "answer": 1,
   "explain": "JavaScript runs the statements from top to bottom, one at a time."},
  {"type": "quiz", "ask": "What does console.log(2 + 3); show?",
   "options": ["5", "2 + 3", "23", "An error"], "answer": 0,
   "explain": "2 and 3 are numbers with no quote marks, so + adds them: 5."},
  {"type": "quiz", "ask": "What does console.log(\"2\" + \"3\"); show?",
   "options": ["23", "5", "2 + 3", "An error"], "answer": 0,
   "explain": "\"2\" and \"3\" are strings, so + joins them together: 23."},
  {"type": "quiz", "ask": "Which of these lines is a comment?",
   "options": ["// I like dogs", "console.log(\"// I like dogs\");", "I like dogs", "\"I like dogs\""], "answer": 0,
   "explain": "A line that starts with // is a comment. Inside quote marks, // is just text in a string."},
  {"type": "quiz", "predict": True, "ask": "Predict what the console shows. Choose your answer, then run the code to check.",
   "code": L("console.log(10 / 2);", 'console.log("10 / 2");'),
   "options": ["5, then 10 / 2", "5, then 5", "10 / 2, then 5", "10 / 2, then 10 / 2"], "answer": 0,
   "explain": "The first line has numbers, so JavaScript divides: 5. The second line is a string, so it is shown exactly as written."},
  {"type": "quiz", "ask": "consol.log(\"Hi\"); gives an error. Which kind?",
   "options": ["ReferenceError", "SyntaxError", "There is no error", "A comment error"], "answer": 0,
   "explain": "consol is a name JavaScript does not know, so it is a ReferenceError. The code is written in the right shape, so it is not a SyntaxError."},
  {"type": "fill", "ask": "Complete the code so it shows the answer to 4 times 5, with a comment above it.",
   "code": L("[[//]] Work out 4 x 5", "[[console]].log(4 [[*]] 5);"),
   "extra": ["#", "Console", "x"],
   "explain": "// starts a comment, console.log is in small letters, and * multiplies."},
  {"type": "fill", "ask": "Complete the code so it shows the string Hi and then the number 7.",
   "code": L('console.log([["Hi"]])[[;]]', "console.log([[7]]);"),
   "extra": ["Hi", "\"7\"", ":"],
   "explain": "Text goes in quote marks, a number does not, and each statement ends with a semicolon."},
  {"type": "code", "title": "Project: Robot says hello", "project": True,
   "html": "<p>Write a program for a friendly robot that says hello in the console.</p><ul>"
           "<li>Start with a <strong>comment</strong> that says what the program does.</li>"
           "<li>Use <strong>five</strong> <code>console.log</code> lines.</li>"
           "<li>One line must greet the reader and give the robot's name with the words <strong>I am</strong>, like <code>Hi, I am Robo!</code></li>"
           "<li>One line must show a sum that JavaScript works out, like <code>3 * 365</code> for the robot's age in days.</li>"
           "<li>The program must run with no error.</li></ul>"
           "<p>Keep each line short, so it fits on a phone. <strong>Extra challenge:</strong> join two strings with <code>+</code>, like <code>\"Ro\" + \"bo\"</code>.</p>",
   "starter": L("// Robot says hello", 'console.log("Hi, I am Robo!");'),
   "hint": "Add four more console.log lines under the first one. One could be console.log(\"My age in days:\"); and the next console.log(3 * 365);",
   "checks": [code_has("^\\s*(//|/\\*)", "Starts with a comment", "Start your program with a comment that says what it does.", comments=True, flags=""),
              uses("console.log", 5, "Uses console.log five times", "Write five lines that each use <code>console.log</code>."),
              has("I am", "Says who the robot is, with the words I am", "One line must give the robot's name with the words I am, like <code>Hi, I am Robo!</code>."),
              code_has("console\\.log\\(\\s*\\(?\\s*\\d+(\\.\\d+)?\\s*[-+*/]\\s*\\(?\\s*\\d", "Shows a sum that JavaScript works out", "Add a line like <code>console.log(3 * 365);</code>: numbers and an operator, with no quote marks."),
              lines_min(5, "The console shows at least five lines", "Your program must show five lines in the console."), RUNS],
   "solution": L("// Robot says hello", 'console.log("Hi, I am Robo!");', 'console.log("I am a robot.");', 'console.log("Age in days:");', "console.log(3 * 365);", 'console.log("Ro" + "bo");')},
 ]})


if __name__ == "__main__":
    for l in lessons:   # keep code lines short (phone width), and no alert or prompt
        for s in l["steps"]:
            for key in ("code", "starter", "solution"):
                for line in s.get(key) or []:
                    if len(line) > MAX:
                        print("LONG", l["id"], key, repr(line))
                    if "alert(" in line or "prompt(" in line:
                        print("ALERT/PROMPT", l["id"], repr(line))
    json.dump({"lessons": lessons}, open(JC / "section-1.json", "w"), indent=1, ensure_ascii=False)
    open(JC / "section-1.json", "a").write("\n")
    print("lessons", len(lessons))
