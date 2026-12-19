"""Builds content/js-course/notes-1.json (JavaScript Basic Section 1 notes; key word cards, alt text and Remember points come from
make_js_section1.py). Run: python3 scripts/make_js_notes1.py
Console mode: every example, starter and solution is script.js (no "files"). Code lines stay at about 30 characters."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_js_section1 import T, ALT, REM, JC, MAX, L   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], "say": T[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"js-course/{name}.svg", "alt": ALT[key]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def task(level, title, text, starter, solution, explain):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solution, "explain": pts(*explain)}


concepts = [
 {"id": "what-javascript-is", "lesson": "what-javascript-is", "title": "What JavaScript is",
  "intro": "<p>A web page is built from three languages. <strong>HTML</strong> holds the content, <strong>CSS</strong> sets the looks, and <strong>JavaScript</strong> adds the actions: it makes the page do things, like react to a click. Programmers test their JavaScript in the <strong>console</strong>, a panel where code can write messages. In Sections 1 to 6 of this course, your code writes in the console under the editor.</p>",
  "terms": terms("HTML", "CSS", "JavaScript", "Console"),
  "steps": ["Click <strong>Try it</strong> to open the code in an editor.",
            "Press <strong>Run</strong>. JavaScript runs your lines from the top.",
            "Read the output in the <strong>Console</strong> panel.",
            "Change something in the code and press Run again."],
  "images": [im("js-three-layers", "layers"), im("js-console", "console")],
  "example": {"title": "your first program", "intro": "<p>Click <strong>Try it</strong>, press Run, then change the text inside the quote marks and run it again.</p>",
              "code": L('console.log("Hi!");', 'console.log("I am code!");', "console.log(1 + 2 + 3);"),
              "explain": ["Each console.log writes one line in the console.", "Text in quote marks is shown as it is.", "1 + 2 + 3 has no quote marks, so JavaScript works it out: 6."]},
  "mistakes": [
    {"wrong": "Console.log(\"Hi\");", "why": "JavaScript cares about capital letters. Console with a capital C is a name it does not know.", "right": "console.log(\"Hi\");"},
    {"wrong": "console.log(\"Hi\")\n(nothing shows)", "why": "Code only runs when you press Run. Typing it is not enough.", "right": "Type the code, then press ▶ Run."}],
  "remember": REM[1],
  "practice": [
    task("Easy", "Say hi", "<p>Show the message <code>Hi, world!</code> in the console.</p>",
         L("// Show Hi, world!"), L('console.log("Hi, world!");'), ["console.log shows what is inside its brackets.", "The text goes in quote marks."]),
    task("Medium", "Three lines", "<p>Show three lines: your name, your age, and the name of your school or town.</p>",
         L("// Three lines about you"), L('console.log("Sam");', 'console.log("I am 12.");', 'console.log("Leeds");'),
         ["Each console.log makes a new line.", "Your words will be different. That is fine."]),
    task("Challenge", "Quick sum", "<p>Show the text <code>Total:</code> on one line, then let JavaScript add up 15, 27 and 8 on the next line.</p>",
         L("// Total of 15, 27 and 8"), L('console.log("Total:");', "console.log(15 + 27 + 8);"),
         ["The sum has no quote marks, so JavaScript works it out: 50.", "Do not type the answer yourself."])]},

 {"id": "your-first-line", "lesson": "your-first-line", "title": "Your first line",
  "intro": "<p><strong>console.log</strong> shows a message in the console. What you put inside its brackets is what it shows: this is the <strong>output</strong> of your code. A line like <code>console.log(\"Hi\");</code> is a <strong>statement</strong>, one instruction for the computer. It ends with a <strong>semicolon</strong>, like a full stop ends a sentence. JavaScript runs your statements one at a time, from top to bottom.</p>",
  "terms": terms("console.log", "Statement", "Semicolon", "Output"),
  "steps": ["Type <code>console.log</code> in small letters.",
            "Add round brackets <code>( )</code>.",
            "Inside the brackets, put what to show, such as text in quote marks.",
            "End the statement with a semicolon <code>;</code>.",
            "Put the next statement on a new line."],
  "images": [im("js-first-line", "first")],
  "example": {"title": "lines in order", "intro": "<p>Click <strong>Try it</strong> and press Run. Then move the Go! line to the top and run it again.</p>",
              "code": L('console.log("Ready");', 'console.log("Steady");', 'console.log("Go!");'),
              "explain": ["The lines are shown in the same order as the code.", "Moving a line changes when it runs."]},
  "mistakes": [
    {"wrong": "console.log(\"Hi\";", "why": "Every ( needs a ). Without it JavaScript cannot read the line, so nothing runs.", "right": "console.log(\"Hi\");"},
    {"wrong": "console.log{\"Hi\"};", "why": "console.log uses round brackets, not curly ones.", "right": "console.log(\"Hi\");"}],
  "remember": REM[2],
  "practice": [
    task("Easy", "Hello", "<p>Show <code>Hello!</code> in the console.</p>", L("// Show Hello!"), L('console.log("Hello!");'),
         ["Round brackets, quote marks, then a semicolon."]),
    task("Medium", "Traffic lights", "<p>Show <code>Red</code>, <code>Amber</code> and <code>Green</code> on three lines, in that order.</p>",
         L('console.log("Red");'), L('console.log("Red");', 'console.log("Amber");', 'console.log("Green");'),
         ["One statement for each line of output.", "JavaScript runs them from top to bottom."]),
    task("Challenge", "Fix the order", "<p>The days are in the wrong order. Move the lines so the console shows Monday, Tuesday, Wednesday.</p>",
         L('console.log("Wednesday");', 'console.log("Monday");', 'console.log("Tuesday");'),
         L('console.log("Monday");', 'console.log("Tuesday");', 'console.log("Wednesday");'),
         ["The order of the lines in the code is the order of the output."])]},

 {"id": "text-and-numbers", "lesson": "text-and-numbers", "title": "Text and numbers",
  "intro": "<p>Each piece of data in a program is a <strong>value</strong>. Text is a <strong>string</strong>: it goes inside quote marks, and JavaScript shows it exactly as written. A <strong>number</strong> has no quote marks, so JavaScript can do maths with it. <code>\"5\"</code> is a string and <code>5</code> is a number. They look the same in the console, but they act differently.</p>",
  "terms": terms("Value", "String", "Number"),
  "steps": ["For text, use quote marks at both ends: <code>\"Hello\"</code> or <code>'Hello'</code>.",
            "Use the same kind of quote mark at both ends.",
            "For a number, use no quote marks: <code>42</code> or <code>3.5</code>.",
            "Do not put commas in numbers: write <code>1000</code>."],
  "images": [im("js-string-number", "types")],
  "example": {"title": "string or number?", "intro": "<p>Click <strong>Try it</strong> and press Run. The first two lines look the same. The last two do not.</p>",
              "code": L("console.log(5);", 'console.log("5");', "console.log(5 + 5);", 'console.log("5" + "5");'),
              "explain": ["5 and \"5\" both show 5.", "5 + 5 adds the numbers: 10.", "\"5\" + \"5\" joins the strings: 55."]},
  "mistakes": [
    {"wrong": "console.log(\"Hi');", "why": "The string starts with \" but ends with '. JavaScript cannot see where it ends.", "right": "console.log(\"Hi\");"},
    {"wrong": "console.log(Hello);", "why": "Without quote marks, Hello is treated as a name, not text. JavaScript does not know it.", "right": "console.log(\"Hello\");"}],
  "remember": REM[3],
  "practice": [
    task("Easy", "A string", "<p>Show the word <code>banana</code> as a string.</p>", L("// Show banana"), L('console.log("banana");'),
         ["Text goes in quote marks."]),
    task("Medium", "A string and a number", "<p>Show <code>Spider legs:</code> as a string, then the number <code>8</code> as a number, on the next line.</p>",
         L("// Spider legs"), L('console.log("Spider legs:");', "console.log(8);"),
         ["The label is a string.", "8 has no quote marks, so it is a number."]),
    task("Challenge", "Fix the quotes", "<p>The code has two quote mistakes. Fix them so it shows <code>Apple</code> and then <code>Pear</code>.</p>",
         L('console.log("Apple\');', "console.log(Pear);"), L('console.log("Apple");', 'console.log("Pear");'),
         ["Line 1 starts with \" and ends with ', so both ends need the same mark.", "Line 2 needs quote marks round Pear."])]},

 {"id": "simple-maths", "lesson": "simple-maths", "title": "Simple maths",
  "intro": "<p>JavaScript can do maths with an <strong>operator</strong>: <code>+</code> adds, <code>-</code> takes away, <code>*</code> multiplies and <code>/</code> divides. Values joined by operators make an <strong>expression</strong>, which JavaScript works out to one answer. It works out <code>*</code> and <code>/</code> before <code>+</code> and <code>-</code>, and brackets first of all. With strings, <code>+</code> joins the text instead of adding.</p>",
  "terms": terms("Operator", "Expression"),
  "steps": ["Put the sum inside console.log, with no quote marks.",
            "Use <code>*</code> to multiply, not the letter x.",
            "Work out the order: brackets, then <code>*</code> and <code>/</code>, then <code>+</code> and <code>-</code>.",
            "Press Run and check the answer."],
  "images": [im("js-maths", "maths")],
  "example": {"title": "the order of a sum", "intro": "<p>Click <strong>Try it</strong> and press Run. Then add brackets round <code>2 + 3</code> on the first line and run it again.</p>",
              "code": L("console.log(2 + 3 * 4);", "console.log(20 / 4 - 1);", "console.log(7 / 2);"),
              "explain": ["2 + 3 * 4 is 14: the * comes first.", "20 / 4 - 1 is 4: the / comes first.", "7 / 2 is 3.5: division can give a decimal."]},
  "mistakes": [
    {"wrong": "console.log(3 x 4);", "why": "x is a letter, not an operator. JavaScript gives a SyntaxError.", "right": "console.log(3 * 4);"},
    {"wrong": "console.log(\"3\" + 4);", "why": "\"3\" is a string, so + joins it to 4 and shows 34.", "right": "console.log(3 + 4);"}],
  "remember": REM[4],
  "practice": [
    task("Easy", "Add up", "<p>Let JavaScript add 125 and 75.</p>", L("// 125 + 75"), L("console.log(125 + 75);"),
         ["The answer is 200.", "No quote marks round the sum."]),
    task("Medium", "Share the sweets", "<p>36 sweets are shared between 4 friends. Show how many each friend gets.</p>",
         L("// 36 sweets, 4 friends"), L("console.log(36 / 4);"), ["/ divides: 36 / 4 is 9."]),
    task("Challenge", "Ticket money", "<p>2 adult tickets cost 10 each, and 3 child tickets cost 4 each. Show the total cost in one expression.</p>",
         L("// 2 adults at 10", "// 3 children at 4"), L("console.log(2 * 10 + 3 * 4);"),
         ["The two * are worked out first: 20 and 12.", "Then 20 + 12 = 32."])]},

 {"id": "comments", "lesson": "comments", "title": "Comments",
  "intro": "<p>A <strong>comment</strong> is a note for people. JavaScript skips it. <code>//</code> makes the rest of the line a comment. A <strong>block comment</strong> covers several lines, from <code>/*</code> to <code>*/</code>. Coders also put <code>//</code> in front of a line to switch it off for a while without deleting it. This is called commenting out.</p>",
  "terms": terms("Comment", "Block comment"),
  "steps": ["To explain a line, write <code>//</code> and a short note above it.",
            "For a longer note, start with <code>/*</code> and end with <code>*/</code>.",
            "To switch a line off, put <code>//</code> at its start.",
            "To switch it back on, delete the <code>//</code>."],
  "images": [im("js-comments", "comments")],
  "example": {"title": "notes and a switched-off line", "intro": "<p>Click <strong>Try it</strong> and press Run. Then delete the <code>//</code> in front of the Two line and run it again.</p>",
              "code": L("/* Counting", "   by Ana */", 'console.log("One");', '// console.log("Two");', 'console.log("Three"); // end'),
              "explain": ["The block comment and the end-of-line comment are skipped.", "The Two line is commented out, so it does not run."]},
  "mistakes": [
    {"wrong": "<!-- a note -->", "why": "That is an HTML comment. In JavaScript use // or /* */.", "right": "// a note"},
    {"wrong": "/* a note", "why": "A block comment needs */ at its end. Without it, the rest of the code is skipped too.", "right": "/* a note */"}],
  "remember": REM[5],
  "practice": [
    task("Easy", "Add a note", "<p>Add a comment above the line that says what it does.</p>", L('console.log("Hi!");'), L("// Say hi", 'console.log("Hi!");'),
         ["// starts a comment.", "The output does not change."]),
    task("Medium", "Switch a line off", "<p>Comment out the line that shows <code>Oops</code>, so the console shows only <code>Yes</code> and <code>No</code>.</p>",
         L('console.log("Yes");', 'console.log("Oops");', 'console.log("No");'), L('console.log("Yes");', '// console.log("Oops");', 'console.log("No");'),
         ["// in front of the line switches it off.", "The line is still there for later."]),
    task("Challenge", "A header", "<p>Add a block comment at the top over two lines: the program's name on one, and your name on the other.</p>",
         L('console.log("Game on!");'), L("/* Game starter", "   by Sam */", 'console.log("Game on!");'),
         ["A block comment starts with /* and ends with */.", "It can cover as many lines as you like."])]},

 {"id": "reading-errors", "lesson": "reading-errors", "title": "Reading an error message",
  "intro": "<p>A mistake that makes code go wrong is a <strong>bug</strong>. When JavaScript cannot carry on, it shows an <strong>error message</strong> in red, with the type of error and the line. A <strong>SyntaxError</strong> means the code is written wrongly, like a missing bracket, so no line runs at all. A <strong>ReferenceError</strong> means a name is unknown, often a spelling mistake, so the lines before it do run. Finding and fixing bugs is called <strong>debugging</strong>.</p>",
  "terms": terms("Bug", "Error message", "SyntaxError", "ReferenceError", "Debugging"),
  "steps": ["Read the line number in the error message.",
            "Read the type: SyntaxError or ReferenceError.",
            "Look at that line, and the line just before it, for the mistake.",
            "Fix it and press Run again.",
            "If there is another error, fix that one next."],
  "images": [im("js-error-message", "error")],
  "example": {"title": "an error stops the program", "intro": "<p>Click <strong>Try it</strong> and press Run. Read the red message and the yellow box. Then fix line 2 and run it again.</p>",
              "code": L('console.log("Start");', 'consol.log("Middle");', 'console.log("End");'),
              "explain": ["Line 1 runs and shows Start.", "Line 2 has a ReferenceError: consol is not defined.", "Line 3 never runs, because the program stopped."]},
  "mistakes": [
    {"wrong": "Fixing the last error first", "why": "One mistake can cause more errors further down. Fix the first one, then run again.", "right": "Fix the first error, then press Run."},
    {"wrong": "console.log(\"Hi\")\n// line 1: works, but no ;", "why": "JavaScript can often add a missing semicolon itself, so this is not an error. It is still good to end every statement with one.", "right": "console.log(\"Hi\");"}],
  "remember": REM[6],
  "practice": [
    task("Easy", "One bug", "<p>Fix the bug so the console shows <code>Fixed</code>.</p>", L('consol.log("Fixed");'), L('console.log("Fixed");'),
         ["consol is misspelt: it is a ReferenceError.", "Add the e: console."]),
    task("Medium", "A SyntaxError", "<p>Fix the bug so the console shows <code>Bracket</code>.</p>", L('console.log("Bracket";'), L('console.log("Bracket");'),
         ["The ) is missing: it is a SyntaxError.", "Nothing ran until it was fixed."]),
    task("Challenge", "Three bugs", "<p>Fix all three bugs so the console shows <code>A</code>, <code>B</code> and <code>C</code>.</p>",
         L('Console.log("A");', 'console.log("B";', "console.log(C);"), L('console.log("A");', 'console.log("B");', 'console.log("C");'),
         ["Line 1: console needs a small c.", "Line 2: add the missing ).", "Line 3: C needs quote marks to be text."])]},
]

notes = {"title": "Section 1 notes: Meet JavaScript",
         "summary": "Step-by-step notes for Section 1: what JavaScript is, console.log, strings and numbers, maths, comments and error messages, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

if __name__ == "__main__":
    for c in concepts:
        blocks = [c["example"]["code"]] + [t["starter"] for t in c["practice"]] + [t["solution"] for t in c["practice"]]
        for b in blocks:
            for line in b:
                if len(line) > MAX:
                    print("LONG", c["id"], repr(line))
    json.dump(notes, open(JC / "notes-1.json", "w"), indent=1, ensure_ascii=False)
    open(JC / "notes-1.json", "a").write("\n")
    print("concepts", len(concepts))
