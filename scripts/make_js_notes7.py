"""Builds content/js-course/notes-7.json (JavaScript Basic Section 7 notes; key word cards, alt text, Remember points and the page
helpers come from make_js_section7.py). Page mode: every example and practice task has its own index.html, styles.css and script.js.
Run: python3 scripts/make_js_notes7.py"""
import json

import make_js_notes3 as n3
import make_js_notes2 as n2   # after Section 3, which swaps in its own cards
from make_js_section7 import T, ALT, REM, JC, MAX, L, CSS, HOT, BOX, page, find, c

n2.T, n2.ALT, n2.REM, n2.c = T, ALT, REM, c   # concept() and task() from Sections 2 and 3, with this section's cards


def files(script, css):
    return {"styles.css": css, "script.js": script}


def task(level, title, text, index, starter, solution, *explain, css=CSS):
    return {**n2.task(level, title, text, index, index, *explain), "files": files(starter, css), "solution_files": files(solution, css)}


def concept(n, id, title, intro, terms, steps, image, ex, mistakes, practice, css=CSS):
    """ex: (title, intro, index.html, script.js, points). The points may hold < > and `code`."""
    ex_title, ex_intro, index, script, points = ex
    k = n3.concept(n, id, title, intro, terms, steps, image, (ex_title, ex_intro, index, [c(p) for p in points]), mistakes, practice)
    k["example"]["files"] = files(script, css)
    return k


ZOO = page("Zoo", "<h1>Zoo</h1>", "<p>Open today</p>", "<ul>", "  <li>Lion</li>", "  <li>Bear</li>", "  <li>Seal</li>", "</ul>")
INFO = page("Club", "<h1>Art club</h1>", '<p id="day">Monday</p>', '<p class="hot">Room 4</p>')
LIST = page("List", "<h1>List</h1>", "<ul></ul>")

concepts = [
 concept(1, "page-as-a-tree", "The page as a tree",
  "The browser reads your HTML and builds a tree of elements. This tree is the DOM. Your code reaches it through `document`.",
  ["DOM", "document", "Element", "Parent", "Child"], ["Start with `document.body`.", "Use `.children` to get the elements inside it.", "Pick one with an index, such as `kids[0]`.", "Use `.children` again to go one level down."],
  ("js-dom-tree", "tree"), ("walking down the tree", "Press Try it and Run. Then change the last index to 2.", ZOO,
   L("let kids =", "  document.body.children;", "let list = kids[2];", "let item = list.children[0];", "console.log(list);", "console.log(item.textContent);"),
   ["The list is the third element in the body, so its index is 2.", "Its first child is the `<li>` that says Lion. `.textContent` gives its text."]),
  [("Document.body", "The name starts with a small d.", "document.body"),
   ("document.body.child[0]", "The name is children, because there can be many.", "document.body.children[0]")],
  [task("Easy", "What is it called?", "Show the title of the page in the console.", ZOO, L("// The title"), L("console.log(document.title);"), "The console shows Zoo."),
   task("Medium", "Second in line", "Show the second element in the body.", ZOO, L("let kids =", "  document.body.children;"), L("let kids =", "  document.body.children;", "console.log(kids[1]);"), "The second element has index 1. The console shows `<p>`."),
   task("Challenge", "How many animals?", "Count the items in the list. Show `3 animals` in the console.", ZOO, L("let kids =", "  document.body.children;"), L("let kids =", "  document.body.children;", "let list = kids[2];", "let n = list.children.length;", "console.log(`${n} animals`);"), "The list is at index 2. Its `.children.length` is 3.")]),

 concept(2, "finding-an-element", "Finding an element",
  "`document.querySelector` finds the first element that matches a selector. The selector is a string, and it works just as in CSS. If nothing matches, you get `null`.",
  [".querySelector()", "Selector", "null"], ["Look at the HTML and choose the element.", "Choose the selector: a tag, `#` and an id, or `.` and a class.", "Write `document.querySelector( )` with the selector in quote marks.", "Store the result in a variable.", "If you get `null`, check the selector."],
  ("js-query-selector", "select"), ("finding by id", "Press Try it and Run. Then find the element with the class hot.", INFO,
   L(*find("day", "#day"), "console.log(day);", "console.log(day.textContent);"), ["`#day` finds the element with the id day.", "The console shows the element, and then the text inside it."]),
  [("document.querySelector(h1)", "Without quote marks, JavaScript looks for a variable called h1.", 'document.querySelector("h1")'),
   ('document.querySelector("day")', "day is an id, so it needs a # in front.", 'document.querySelector("#day")'),
   ('document.queryselector("h1")', "The S in the middle is a capital.", 'document.querySelector("h1")')],
  [task("Easy", "Find the heading", "Find the `h1` and show it in the console.", INFO, L("// Find the h1"), L(*find("title", "h1"), "console.log(title);"), "A tag name needs no sign in front."),
   task("Medium", "Find by class", "Find the element with the class `hot`. Show its text.", INFO, L("// Find .hot"), L(*find("room", ".hot"), "console.log(room.textContent);"), "The console shows Room 4.", css=HOT),
   task("Challenge", "Is it there?", "Look for an element with the id `map`. If you get `null`, show `No map`. If not, show `Map found`.", INFO, L("// Look for #map"), L(*find("map", "#map"), "if (map === null) {", '  console.log("No map");', "} else {", '  console.log("Map found");', "}"), "The page has no element with the id map, so the console shows No map.")], css=HOT),

 concept(3, "changing-text", "Changing text",
  "`textContent` is the text inside an element. Read it to find out what the page says. Give it a new value to change what the page says.",
  [".textContent"], ["Find the element and store it.", "To read the text, use `box.textContent`.", "To change it, write `box.textContent = newText;`.", "To show a variable, build the text with a template string first."],
  ("js-text-content", "text"), ("a birthday message", "Press Try it and Run. Then change the name.", page("Party", "<h1>Hello</h1>"),
   L('let name = "Mia";', "let msg = `Happy day, ${name}!`;", *find("title", "h1"), "title.textContent = msg;"), ["The template string builds the message first.", "The last line replaces Hello with the message."]),
  [('title = "Hi";', "This changes the variable, not the page.", 'title.textContent = "Hi";'),
   ('title.textContent("Hi");', "textContent is not a function. Use = to change it.", 'title.textContent = "Hi";'),
   ('title.textcontent = "Hi";', "The C is a capital. With a small c, nothing changes and there is no error.", 'title.textContent = "Hi";')],
  [task("Easy", "New heading", "Change the heading to `My zoo`.", ZOO, L("// Change the h1"), L(*find("title", "h1"), 'title.textContent = "My zoo";'), "Find the heading first, then change its text."),
   task("Medium", "Show the answer", "Work out 12 * 12 and show the answer in the paragraph.", page("Maths", "<h1>12 x 12</h1>", "<p>?</p>"), L("let answer = 12 * 12;"), L("let answer = 12 * 12;", *find("box", "p"), "box.textContent = answer;"), "The paragraph shows 144. A number is changed to text for you."),
   task("Challenge", "Shout it", "Read the text in the heading, change it to capital letters and put it back.", ZOO, L("// Read, change, put back"), L(*find("title", "h1"), "let t = title.textContent;", "let big = t.toUpperCase();", "title.textContent = big;"), "`.toUpperCase()` makes a new string. The heading shows ZOO.")]),

 concept(4, "changing-style", "Changing style",
  "`.style` sets a CSS style on one element. Write the CSS name in camelCase and put the value in quote marks. This is useful when your code must work out the value.",
  [".style", "Style property"], ["Find the element and store it.", "Write `.style` and a dot.", "Write the CSS name without the dash.", "Give it a string, with a unit if it is a size."],
  ("js-style-names", "style"), ("a size from a variable", "Press Try it and Run. Then change the size.", BOX,
   L("let size = 40;", *find("box", "p"), "let px = `${size}px`;", "box.style.fontSize = px;"), ["size is a number, so the template string adds the unit.", "The value becomes `40px`."]),
  [("box.style.font-size = \"40px\";", "The dash is read as a minus sign, so this is an error.", "box.style.fontSize = \"40px\";"),
   ("box.style.fontSize = 40;", "The unit is missing, so nothing happens.", "box.style.fontSize = \"40px\";"),
   ('box.color = "red";', "The word style is missing, so the colour does not change.", 'box.style.color = "red";')],
  [task("Easy", "Green text", "Make the text of the paragraph `green`.", BOX, L("// Find the p"), L(*find("box", "p"), 'box.style.color = "green";'), "Use the name `color`, with the American spelling."),
   task("Medium", "Draw a frame", "Give the paragraph a border of `4px solid red` and a padding of `12px`.", BOX, L("// Find the p"), L(*find("box", "p"), 'let line = "4px solid red";', "box.style.border = line;", 'box.style.padding = "12px";'), "`border` has no dash, so the name is the same as in CSS."),
   task("Challenge", "Hot or cold", "Show the temperature in the paragraph. Make the text `red` if it is over 25, or `blue` if it is not.", BOX, L("let temp = 31;"), L("let temp = 31;", *find("box", "p"), "box.textContent = temp;", "if (temp > 25) {", '  box.style.color = "red";', "} else {", '  box.style.color = "blue";', "}"), "31 is over 25, so the text is red. Test your code with 10 as well.")]),

 concept(5, "switching-classes", "Switching classes",
  "Put your styles in a CSS class. Then use `classList` to put the class on an element, take it off, or toggle it.",
  [".classList", ".add()", ".remove()", ".toggle()"], ["Write the class in `styles.css`, such as `.hot`.", "Find the element and store it.", "Use `add` to put the class on.", "Use `remove` to take it off.", "Use `toggle` to switch it."],
  ("js-class-list", "classes"), ("mark a winner", "Press Try it and Run. Then change score to 40.", BOX,
   L("let score = 90;", *find("box", "p"), "if (score > 50) {", '  box.classList.add("hot");', "}"), ["The score is more than 50, so the class is added.", "The `.hot` rule in `styles.css` makes the box red."]),
  [('box.classList.add(".hot");', "The dot is only for CSS and selectors.", 'box.classList.add("hot");'),
   ('box.classlist.add("hot");', "The L is a capital. This is a TypeError.", 'box.classList.add("hot");')],
  [task("Easy", "Turn it red", "Add the class `hot` to the heading.", BOX, L("// Find the h1"), L(*find("title", "h1"), 'title.classList.add("hot");'), "The heading gets every style in the `.hot` rule.", css=HOT),
   task("Medium", "Swap them", "The first paragraph has the class `hot`. Take it off, and put it on the second one.", page("Swap", '<p id="a" class="hot">One</p>', '<p id="b">Two</p>'), L("// Find #a and #b"), L(*find("a", "#a"), *find("b", "#b"), 'a.classList.remove("hot");', 'b.classList.add("hot");'), "`remove` changes the first one and `add` changes the second one.", css=HOT),
   task("Challenge", "Odd or even?", "Use a loop to toggle the class `hot` on the paragraph 7 times. First, predict: will it be red at the end?", BOX, L("// Find the p, then loop"), L(*find("box", "p"), "for (let i = 1; i <= 7; i++) {", '  box.classList.toggle("hot");', "}"), "7 is odd, so the class is on at the end and the box is red. After an even number of toggles, it would be off.", css=HOT)], css=HOT),

 concept(6, "making-new-elements", "Making new elements",
  "`createElement` makes a new element, and `append` puts it on the page. With a loop, you can turn a whole array into a list on the page.",
  [".createElement()", ".append()"], ["Find the element that will be the parent.", "Create the new element.", "Give it text.", "Append it to the parent.", "For an array, do steps 2 to 4 inside a loop."],
  ("js-create-append", "create"), ("add a note", "Press Try it and Run. Then add a second note.", page("Notes", "<h1>Notes</h1>"),
   L("let note =", '  document.createElement("p");', 'note.textContent = "Buy milk";', "document.body.append(note);"), ["The new paragraph is a child of the body.", "`append` puts it at the end of the page."]),
  [('list.append("item");', "With quote marks, this adds the word item. Use the variable.", "list.append(item);"),
   ("item.append(list);", "This is the wrong way round. The parent comes first.", "list.append(item);"),
   ('document.createElement("<li>")', "Write only the tag name.", 'document.createElement("li")')],
  [task("Easy", "One more animal", "Add `Wolf` to the end of the list.", ZOO, L(*find("list", "ul")), L(*find("list", "ul"), "let item =", '  document.createElement("li");', 'item.textContent = "Wolf";', "list.append(item);"), "Wolf is now the fourth item."),
   task("Medium", "Count to five", "Use a loop to put the numbers 1 to 5 in the list.", LIST, L(*find("list", "ul")), L(*find("list", "ul"), "for (let i = 1; i <= 5; i++) {", "  let item =", '    document.createElement("li");', "  item.textContent = i;", "  list.append(item);", "}"), "The loop makes a new `li` in each turn."),
   task("Challenge", "Passes in red", "Show every mark in the list. Add the class `hot` to each item that is 50 or more.", LIST, L("let marks = [45, 70, 50];"), L("let marks = [45, 70, 50];", *find("list", "ul"), "for (let m of marks) {", "  let item =", '    document.createElement("li");', "  item.textContent = m;", "  if (m >= 50) {", '    item.classList.add("hot");', "  }", "  list.append(item);", "}"), "70 and 50 are red. You can add a class before the element is on the page.", css=HOT)]),
]

notes = {"title": "Section 7 notes: Talking to the Page",
         "summary": "Step-by-step notes for Section 7: the page as a tree, finding elements with querySelector, changing text, style and classes, and making new elements.",
         "concepts": concepts}

if __name__ == "__main__":
    for k in concepts:
        for b in [k["example"]["files"]["script.js"]] + [t[x]["script.js"] for t in k["practice"] for x in ("files", "solution_files")] + [m[x].split("\n") for m in k["mistakes"] for x in ("wrong", "right")]:
            for line in b:
                if len(line) > MAX:
                    print("LONG", k["id"], repr(line))
    json.dump(notes, open(JC / "notes-7.json", "w"), indent=1, ensure_ascii=False)
    open(JC / "notes-7.json", "a").write("\n")
    print("concepts", len(concepts))
