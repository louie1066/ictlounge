"""Builds content/js-course/section-7.json (JavaScript Basic, Section 7 Talking to the Page). Run: python3 scripts/make_js_section7.py
The first section in page mode: web() and page_task() put index.html in "code" / "starter" and styles.css and script.js in "files"
(both given files are locked; the learner changes script.js). Diagrams: make_js_diagrams.py (section_7). Notes: make_js_notes7.py
reuses T, ALT, REM and the helpers here. Key word cards and Remember points approved by Mark 22 Dec 2026.
Code lines are 33 characters max: page-mode examples are 15px on phones, so 33 fits at 390px. Put querySelector( ) on its own line, after the =.
Output checks: use says(), not only(): page mode does not read "exact"."""
import html
import json

import make_js_section2 as s2
from make_js_section1 import JC, L, RUNS, uses
from make_js_section2 import NOVAR, T_, fill, lesson, quiz, task
from make_js_section3 import c, cond
from make_js_section5 import makes

MAX = 33   # longest script.js line, in characters

ALT = {
    "tree": "The page as a tree. body is at the top. It is the parent of h1 and ul. ul is the parent of two li elements. Each li is a child of ul. The word document is the way in to the whole tree.",
    "select": "Three selectors and what they find. \"h1\" has no sign in front and finds a tag: the h1 heading. \"#hi\" starts with a hash sign and finds an id: the paragraph with id hi. \".hot\" starts with a dot and finds a class: the paragraph with class hot.",
    "null": "The first match or null. A list has two li elements. document.querySelector(\"li\") gives the first li only. document.querySelector(\"#no\") finds nothing, because no element has that id, so it gives null.",
    "text": "Changing text. Before, the page has a heading that says Old title. The line title.textContent = \"New title\"; runs. After, the same heading says New title.",
    "style": "CSS names in JavaScript. font-size becomes fontSize. background-color becomes backgroundColor. border-radius becomes borderRadius. Take out the dash and make the next letter a capital.",
    "classes": "Classes switch styles on and off. The CSS rule for .hot sets a red background and white text. box.classList.add(\"hot\") turns a plain box into a red box. box.classList.remove(\"hot\") turns the red box back into a plain box.",
    "toggle": "toggle works like a light switch. At the start, the box has no class. After the first toggle, it has the class hot. After the second toggle, the class is gone again.",
    "create": "Making a new element in three steps. Step 1, create: document.createElement(\"li\") makes an empty li. Step 2, give it text: item.textContent = \"Eggs\"; Step 3, append: list.append(item); puts it at the end of the list, under Milk. Only after step 3 is it on the page.",
    "append": "A list from an array. The array pets holds \"cat\", \"dog\" and \"hen\". A loop runs three times. Each time it creates an li, gives it text and appends it. The page then shows a list with cat, dog and hen.",
}

T = {t["word"]: t for t in [
    T_("DOM", "The browser's copy of your page, stored as a tree that JavaScript can change.", "document.body"),
    T_("document", "The name JavaScript uses for the whole page.", "document.title", "document"),
    T_("Element", "One part of the page, such as a heading, a paragraph or a list.", "h1"),
    T_("Parent", "An element that has other elements inside it.", "ul"),
    T_("Child", "An element directly inside another element.", "li"),
    T_(".querySelector()", "Finds the first element that matches a selector.", 'document.querySelector("h1")', ".querySelector"),
    T_("Selector", "Text that says which element you want, just like in CSS.", '"#hi"'),
    T_("null", "Means nothing was found.", "null"),
    T_(".textContent", "The text inside an element. You can read it or change it.", 'title.textContent = "Hi";', ".textContent"),
    T_(".style", "Sets a CSS style on one element.", 'title.style.color = "red";', ".style"),
    T_("Style property", "A CSS name written in camelCase, with no dash.", "backgroundColor"),
    T_(".classList", "The list of classes on an element.", "title.classList", ".classList"),
    T_(".add()", "Puts a class on an element.", 'title.classList.add("hot");', ".add"),
    T_(".remove()", "Takes a class off an element.", 'title.classList.remove("hot");', ".remove"),
    T_(".toggle()", "Adds the class if it is missing, or removes it if it is there.", 'title.classList.toggle("hot");', ".toggle"),
    T_(".createElement()", "Makes a new element. It is not on the page yet.", 'document.createElement("li")', ".createElement"),
    T_(".append()", "Puts an element inside another one, at the end.", "list.append(item);", ".append"),
]}

REM = {n: [c(x) for x in pts] for n, pts in {
    1: ["The browser turns your HTML into a tree of elements called the DOM.", "JavaScript changes the page you see. It does not change your HTML file.",
        "Start with `document` to reach anything on the page."],
    2: ['Use `"h1"` for a tag, `"#hi"` for an id and `".hot"` for a class.', "`querySelector` gives you only the first match.",
        "If you get `null`, check the spelling and the `#` or `.` in your selector."],
    3: ["`title.textContent` reads the text. Add `=` and a new value to change it.", "New text replaces everything inside the element, even other elements.",
        "HTML tags in `textContent` show up as plain text."],
    4: ["Write CSS names in camelCase: `background-color` becomes `backgroundColor`.", 'Put the value in quote marks, and give sizes a unit: `"40px"`.',
        "If the value is wrong, nothing changes and you do not get an error."],
    5: ['Do not put a dot in `classList.add("hot")`. The dot is only for selectors.', "Toggle a class twice and you are back where you started.",
        "Keep the looks in your CSS. Let JavaScript switch the class on and off."],
    6: ["Follow three steps: create the element, give it text, then append it.", "You cannot see a new element until you append it to the page.",
        "In a loop, create a new element each time. Appending the same one again only moves it."],
    7: ["Find the element first, then change it.", "One class can change many styles at once, so night mode needs only one class."],
}.items()}

# learn() and P() from Section 2, pointed at this section's cards, alt text, Remember points and safe c()
s2.T, s2.ALT, s2.REM, s2.c = T, ALT, REM, c
learn, P = s2.learn, s2.P

# ---------- the given page ----------
CSS = L("body {", "  font-family: Arial, sans-serif;", "  margin: 16px;", "}")
HOT = CSS + L(".hot {", "  background-color: #b91c1c;", "  color: white;", "  padding: 10px;", "}")


def page(title, *body):
    """index.html, with these lines in its body. script.js comes last, so the elements exist before it runs."""
    return L("<!DOCTYPE html>", '<html lang="en">', "<head>", '  <meta charset="utf-8">', f"  <title>{title}</title>",
             '  <link rel="stylesheet" href="styles.css">', "</head>", "<body>", *("  " + b for b in body),
             '  <script src="script.js"></script>', "</body>", "</html>")


def web(step, index, script, css=CSS):
    """Puts a page and its script.js into a learn or quiz step."""
    step["code"], step["files"] = index, {"styles.css": css, "script.js": script}
    return step


def page_task(title, text, index, starter, hint, checks, solution, css=CSS, **more):
    """A code task in page mode. text: HTML. starter and solution: script.js."""
    return task(title, text, index, hint, checks, index, files={"styles.css": css, "script.js": starter},
                solution_files={"styles.css": css, "script.js": solution}, **more)


def predict(index, script, options, explain, ask=None, css=CSS):
    s = web(quiz(ask or "", options, explain, code=["x"]), index, script, css)
    if ask:
        s["ask"] = ask
    return s


def find(name, selector):
    """let name = (new line) document.querySelector("selector");"""
    return [f"let {name} =", f'  document.querySelector("{selector}");']


# ---------- page checks ----------
def says(*lines):
    """The console shows these lines, in this order. They may hold < and >."""
    code = ", then ".join(f"<code>{html.escape(l)}</code>" for l in lines)
    return {"type": "output", "lines": list(lines), "label": f"The console shows {', then '.join(lines)}", "fail": f"The console must show {code}, in that order."}


def text_is(selector, what, text):
    return {"type": "dom_text", "selector": selector, "is": text, "label": f"{what} says {text}", "fail": f"{what} must say <code>{html.escape(text)}</code>. Check the spelling."}


def style_is(selector, what, prop, value, name):
    return {"type": "dom_style", "selector": selector, "prop": prop, "is": value, "label": f"{what} has {name} {value}",
            "fail": f"Set <code>{name}</code> to <code>\"{value}\"</code> with <code>.style</code>."}


def has_class(selector, what, name):
    return {"type": "dom_class", "selector": selector, "has": name, "label": f"{what} has the class {name}", "fail": f"{what} must have the class <code>{name}</code>. Do not put a dot in front of the name."}


def no_class(selector, what, name):
    return {"type": "dom_class", "selector": selector, "lacks": name, "label": f"{what} does not have the class {name}", "fail": f"{what} must not have the class <code>{name}</code>."}


def count_is(selector, n, what, fail):
    return {"type": "dom_count", "selector": selector, "min": n, "max": n, "label": f"The page has {n} {what}", "fail": fail}


def tool(name, n=1):
    return uses(name, n, f"Uses {name}" + (f" {n} times" if n > 1 else ""), f"Use <code>{name}</code>" + (f" {n} times." if n > 1 else ". Check the capital letters."))


PETS = page("My pets", "<h1>My pets</h1>", "<ul>", "  <li>Cat</li>", "  <li>Dog</li>", "</ul>")
SALE = page("Shop", "<h1>Shop</h1>", '<p id="hi">Hello!</p>', '<p class="hot">Big sale</p>')
TITLE = page("Changing text", "<h1>Old title</h1>", "<p>Score: 0</p>")
BOX = page("A box", "<h1>My box</h1>", "<p>I am a box.</p>")

lessons = [
 lesson("page-as-a-tree", "The Page as a Tree", "See how JavaScript sees a web page.",
  web(learn("From the console to the page",
        P("Until now, your code wrote in the console. From here on, it works with a real web page.",
          "Each example has three files. `index.html` holds the content and `styles.css` holds the looks. Both are given. You write the actions in `script.js`.",
          "In your code, the whole page is called `document`.*"),
        ["document"], None,
        ["Try it and press Run. The preview shows the page, and the console shows `My pets` and `<body>`.", "`document.title` is the text on the browser tab.",
         "Open the `index.html` tab. Its last line before `</body>` loads `script.js`. It comes last, so that the page is there before your code runs."],
        None, [("document.title", "The text on the browser tab."), ("document.body", "The part of the page you can see.")]),
      PETS, L("console.log(document.title);", "console.log(document.body);")),
  web(learn("Elements inside elements",
        P("Each heading, paragraph or list on the page is an element.*",
          "Elements can hold other elements. This list, `ul`, holds two list items, so it is their parent.*",
          "Each list item, `li`, is a child of the list.*",
          "If you draw the page this way, it looks like a family tree. This tree is called the DOM, which is short for Document Object Model.*"),
        ["Element", "Parent", "Child", "DOM"], None,
        ["`.children` gives you the elements inside an element. Use an index, just as you do with an array.", "Try it and press Run. The console shows `<h1>`, then `<ul>`, then `2`.",
         "`kids[0]` is the heading and `kids[1]` is the list. The list has 2 children."],
        ("js-dom-tree", "tree"), [("document.body.children", "The elements directly inside the body.")], rem=1),
      PETS, L("let kids =", "  document.body.children;", "console.log(kids[0]);", "let list = kids[1];", "console.log(list);", "let n = list.children.length;", "console.log(n);")),
  quiz("A ul element has three li elements inside it. What is the parent of each li?", ["The ul", "The body", "The first li", "The script"], "The parent is the element that the li is directly inside. That is the ul."),
  predict(page("Space", "<h1>Space</h1>", "<p>Hello, Mars!</p>"), L("let kids =", "  document.body.children;", "console.log(kids[1]);"), ["<p>", "<h1>", "<body>", "undefined"],
          "Index 0 is the h1, so index 1 is the second element, the paragraph.", "The body holds an h1 and then a p. Predict what the console shows. Then run the code to check."),
  fill("Get the first element in the body and show it.", L("let kids =", "  [[document]].body.[[children]];", "let first = [[kids]][0];", "console.log(first);"), ["page", "childs", "body"],
       "Start with document. body.children holds the elements in the body, and index 0 is the first one."),
  page_task("Spot the bug: a capital letter", P("This should show `<h1>` in the console, but it stops with an error. Fix line 2."), PETS,
       L("let kids =", "  Document.body.children;", "console.log(kids[0]);"), "JavaScript cares about capital letters. The name for the page starts with a small d.",
       [RUNS, says("<h1>")], L("let kids =", "  document.body.children;", "console.log(kids[0]);")),
  page_task("Your turn: count the list", P("Look at `index.html` first. The body holds a heading, a paragraph and then a list. Show the title of the page. Then use `.children` to count the items in the list, and show the number. The console should show `Shopping` and `4`."),
       page("Shopping", "<h1>My list</h1>", "<p>Do not forget!</p>", "<ul>", "  <li>Milk</li>", "  <li>Eggs</li>", "  <li>Rice</li>", "  <li>Jam</li>", "</ul>"),
       L("// Show the title", "", "// Count the list items"), "The list is the third element in the body, so its index is 2. Its number of items is list.children.length.",
       [cond("\\bdocument\\s*\\.\\s*title\\b", "Uses document.title", "Use <code>document.title</code> to get the title."), tool("children"), says("Shopping", "4"), NOVAR, RUNS],
       L("console.log(document.title);", "let kids =", "  document.body.children;", "let list = kids[2];", "let n = list.children.length;", "console.log(n);"))),

 lesson("finding-an-element", "Finding an Element", "Use querySelector to get the part of the page you want.",
  web(learn("Ask for it with a selector",
        P("Counting children is slow, and it breaks when the page changes. There is a better way.",
          "`querySelector` finds an element for you. Store what it finds in a variable.*",
          "In the brackets, write a selector. It works as it does in CSS: a tag name on its own, `#` for an id and `.` for a class.*",
          "The line is long, so the code here starts a new line after the `=`. JavaScript reads both lines as one."),
        [".querySelector()", "Selector"], None,
        ["Try it and press Run. The console shows the three elements: `<h1>`, `<p id=\"hi\">` and `<p class=\"hot\">`.", "Look at `index.html` to see where each one comes from."],
        ("js-query-selector", "select"), [('document.querySelector("h1")', "Finds the first h1."), ('document.querySelector("#hi")', "Finds the element with id hi."), ('document.querySelector(".hot")', "Finds the first element with class hot.")]),
      SALE, L(*find("title", "h1"), *find("hello", "#hi"), *find("sale", ".hot"), "console.log(title);", "console.log(hello);", "console.log(sale);"), HOT),
  web(learn("The first match, or nothing",
        P("What if two elements match? `querySelector` gives you the first one on the page, and stops looking.",
          "What if there is no match? Then you get `null`.*",
          "`null` is not an error by itself. But if you try to change `null`, your code stops with a TypeError."),
        ["null"], None,
        ["Try it and press Run. The console shows `<li id=\"a\">` and then `null`.", "Change `#no` to `#b` and run it again. Now the second item is found."],
        ("js-query-null", "null"), [("null", "Nothing was found.")], rem=2),
      page("Two items", "<ul>", '  <li id="a">Ant</li>', '  <li id="b">Bee</li>', "</ul>"), L(*find("item", "li"), *find("none", "#no"), "console.log(item);", "console.log(none);")),
  quiz('Which selector finds the element <p id="top">?', ['"#top"', '".top"', '"top"', '"id top"'], "A # in front means an id. A dot means a class, and no sign means a tag."),
  predict(page("Sale", "<h1>Shop</h1>", '<p class="hot">Big sale</p>'), L(*find("sale", "hot"), "console.log(sale);"), ["null", '<p class="hot">', "<h1>", "undefined"],
          'The dot is missing. "hot" looks for a tag called hot, and there is no such tag.', 'The page has a paragraph with class="hot". Predict what the console shows. Then run the code to check.', HOT),
  fill("Find the element with the id hi.", L("let sel = [[\"#hi\"]];", "let hello =", "  document.[[querySelector]](sel);", "console.log([[hello]]);"), ["findElement", '".hi"', "hi"],
       "querySelector finds the element, and # means an id. The variable hello now holds the element."),
  page_task("Spot the bug: not a function", P("This should show `<h1>`, but the error says that something is not a function. Fix line 2."), SALE,
       L("let title =", '  document.queryselector("h1");', "console.log(title);"), "The name is in camelCase: a capital S in the middle.",
       [tool("querySelector"), says("<h1>"), RUNS], L(*find("title", "h1"), "console.log(title);"), HOT),
  page_task("Your turn: find all three", P("Look at `index.html`. Use `querySelector` to find the `h2`, then the element with the id `me`, then the element with the class `new`. Show each one in the console, in that order."),
       page("Players", "<h2>Players</h2>", '<p id="me">Sam</p>', '<p class="new">Kim</p>'),
       L("// The h2", "", "// The id me", "", "// The class new"), 'Use "h2", "#me" and ".new" as the selectors.',
       [tool("querySelector", 3), says("<h2>", '<p id="me">', '<p class="new">'), NOVAR, RUNS],
       L(*find("title", "h2"), *find("player", "#me"), *find("other", ".new"), "console.log(title);", "console.log(player);", "console.log(other);"))),

 lesson("changing-text", "Changing Text", "Read the words on the page and replace them.",
  web(learn("Read it and change it",
        P("Once you have an element, you can work with its text.",
          "`textContent` is the text inside an element. Use it on its own to read the text.*",
          "Put `=` and a new value after it to change the text. The page changes straight away."),
        [".textContent"], None,
        ["Try it and press Run. The console shows `Old title`, but the page shows `New title`.", "The console line ran first, before the text was changed.", "Open the `index.html` tab. It still says `Old title`, because only the page in the browser has changed."],
        ("js-text-content", "text"), [("title.textContent", "Reads the text."), ('title.textContent = "Hi";', "Changes the text.")]),
      TITLE, L(*find("title", "h1"), "console.log(title.textContent);", 'title.textContent = "New title";')),
  web(learn("Put a variable on the page",
        P("Most of the time, the new text comes from your code: a score, a name or an answer.",
          "Build the text with a template string first, and then put it on the page.",
          "Everything that was inside the element goes. If the paragraph held a picture or a link, that would go too."),
        (), None,
        ["Try it and press Run. The paragraph shows `Score: 7`.", "Change `score` to 100 and run it again.", "Now change line 2 to `let msg = \"<b>Hi</b>\";`. The page shows the tags as plain text."],
        None, [("box.textContent = msg;", "Shows the value of msg on the page.")], rem=3),
      TITLE, L("let score = 7;", "let msg = `Score: ${score}`;", *find("box", "p"), "box.textContent = msg;")),
  quiz('What does title.textContent = "Hi"; do?', ["Replaces the text in the element", "Adds Hi after the old text", "Shows Hi in the console", "Checks if the text is Hi"], "One = puts a new value in. The old text is replaced."),
  predict(page("Greeting", "<p>Hello</p>"), L(*find("box", "p"), 'box.textContent = "Bye";', "let t = box.textContent;", "console.log(t);"), ["Bye", "Hello", "HelloBye", "null"],
          "The text was changed to Bye before it was read.", "The page has a paragraph that says Hello. Predict what the console shows. Then run the code to check."),
  fill("Change the heading to Hello.", L(*find("title", "h1"), "let msg = [[\"Hello\"]];", "title.[[textContent]] [[=]] msg;"), ["textcontent", "===", "Hello"],
       "textContent has a capital C. One = changes the value, and text needs quote marks."),
  page_task("Spot the bug: null again", P("The paragraph should say `Welcome!`, but the code stops with a TypeError about `null`. Look at the paragraph in `index.html`, then fix line 2."),
       page("Welcome", "<h1>My club</h1>", '<p id="hi">Loading...</p>'), L("let box =", '  document.querySelector("hi");', 'box.textContent = "Welcome!";'),
       "hi is an id, so the selector needs a # in front.", [text_is("#hi", "The paragraph", "Welcome!"), RUNS], L(*find("box", "#hi"), 'box.textContent = "Welcome!";')),
  page_task("Your turn: game screen", P("Change the heading to `Space Race`. Then change the paragraph with the id `lv` so that it says `Level 3`. Use the variable `level` to build that text."),
       page("Game", "<h1>My game</h1>", '<p id="lv">Level 1</p>'), L("let level = 3;"), "Find the h1 and the #lv element first. Build the second text with `Level ${level}`.",
       [text_is("h1", "The heading", "Space Race"), text_is("#lv", "The paragraph", "Level 3"), cond("\\blevel\\b[\\s\\S]*\\blevel\\b", "Uses the variable level", "Put <code>level</code> in the text, such as <code>`Level ${level}`</code>."),
        tool("textContent", 2), NOVAR, RUNS],
       L("let level = 3;", *find("title", "h1"), 'title.textContent = "Space Race";', *find("box", "#lv"), "let msg = `Level ${level}`;", "box.textContent = msg;"))),

 lesson("changing-style", "Changing Style", "Change colours and sizes from your code.",
  web(learn("CSS from JavaScript",
        P("`style` lets you set a CSS style on one element.*",
          "The names are the same as in CSS, but a dash would look like a minus sign. So JavaScript uses camelCase instead: `font-size` becomes `fontSize`.*",
          "The value is a string, such as `\"red\"` or `\"40px\"`."),
        [".style", "Style property"], None,
        ["Try it and press Run. The heading is large and dark blue, on a gold background.", "Change `\"navy\"` to another colour name and run it again.", "The gold colour is stored in `bg` first, only to keep the last line short."],
        ("js-style-names", "style"), [('title.style.color = "red";', "Changes the text colour."), ('title.style.fontSize = "40px";', "Changes the text size.")]),
      page("Style", "<h1>Hello</h1>", "<p>I stay the same.</p>"), L(*find("title", "h1"), 'title.style.color = "navy";', 'title.style.fontSize = "40px";', 'let bg = "gold";', "title.style.backgroundColor = bg;")),
  web(learn("Style with a decision",
        P("Why not just write this in the CSS? Because code can decide. Here, the text turns red only when the score is low.",
          "Take care with sizes. `\"30px\"` works, but `30` or `\"30\"` does nothing.",
          "The browser skips a value it does not understand. It does not tell you, so check for a missing unit or a spelling mistake."),
        (), None,
        ["Try it and press Run. The score is low, so the text is red and larger.", "Change `score` to 9. The text stays as it was.", "Set `score` back to 3 and delete `px`. The text is red, but it does not grow."],
        None, [('box.style.padding = "20px";', "Sizes need a unit.")], rem=4),
      TITLE, L("let score = 3;", *find("box", "p"), "box.textContent = score;", "if (score < 5) {", '  box.style.color = "red";', '  box.style.fontSize = "30px";', "}")),
  quiz("How do you write the CSS name font-size in JavaScript?", ["fontSize", "font-size", "FontSize", "fontsize"], "Take out the dash and give the next word a capital letter."),
  predict(page("Colours", "<p>What colour am I?</p>"), L(*find("box", "p"), 'box.style.color = "red";'), ["Red", "Green", "Black", "Half red, half green"],
          "A style set with .style goes on the element itself, so it beats the rule in styles.css.", "In styles.css, the paragraph is green. What colour is it after this code runs? Choose your answer, then run the code to check.",
          CSS + L("p {", "  color: green;", "}")),
  fill("Put the heading in the middle of the page.", L(*find("title", "h1"), "let mid = [[\"center\"]];", "title.[[style]].[[textAlign]] = mid;"), ["css", "text-align", "center"],
       "text-align becomes textAlign. The value is a string, so it needs quote marks."),
  page_task("Spot the bug: it will not grow", P("The heading text should have a size of 50 pixels, but nothing changes and there is no error. Fix line 3."), BOX,
       L(*find("title", "h1"), "title.style.fontSize = 50;"), "A size needs a unit, and the value must be a string.",
       [style_is("h1", "The heading", "font-size", "50px", "fontSize"), RUNS], L(*find("title", "h1"), 'title.style.fontSize = "50px";')),
  page_task("Your turn: design a box", P("Style the paragraph with JavaScript. Make its text `white`, its background `navy` and its padding `20px`."), BOX,
       L("// Find the paragraph", "", "// Set three styles"), 'Find "p" first. The three names are color, backgroundColor and padding.',
       [style_is("p", "The paragraph", "color", "white", "color"), style_is("p", "The paragraph", "background-color", "navy", "backgroundColor"), style_is("p", "The paragraph", "padding-top", "20px", "padding"), tool("style", 3), NOVAR, RUNS],
       L(*find("box", "p"), 'box.style.color = "white";', 'let bg = "navy";', "box.style.backgroundColor = bg;", 'box.style.padding = "20px";'))),

 lesson("switching-classes", "Switching Classes", "Change many styles at once with one word.",
  web(learn("Let the CSS do the work",
        P("Setting five styles takes five lines of JavaScript. There is a neater way: put the five styles in a CSS class, and let your code switch the class on.",
          "Every element has a `classList`. It holds the names of the classes on that element.*",
          "`add` puts a class on.*", "`remove` takes a class off.*"),
        [".classList", ".add()", ".remove()"], None,
        ["Try it and press Run. The first line is now red, and the second line is plain.", "Look at the `.hot` rule in `styles.css`. One class sets the background, the text colour and the padding.", "In CSS you write `.hot` with a dot. In `classList` you write only the name, `\"hot\"`."],
        ("js-class-list", "classes"), [('box.classList.add("hot");', "Puts the class on."), ('box.classList.remove("hot");', "Takes the class off.")]),
      page("Classes", '<p id="a">Pizza</p>', '<p id="b" class="hot">Salad</p>'), L(*find("a", "#a"), *find("b", "#b"), 'a.classList.add("hot");', 'b.classList.remove("hot");'), HOT),
  web(learn("On, off, on, off",
        P("A light switch has one job: if the light is off, turn it on, and if it is on, turn it off.",
          "`toggle` does this with a class.*",
          "You will use it for menus, night mode and anything else that opens and closes."),
        [".toggle()"], None,
        ["Try it and press Run. The console shows `<p class=\"hot\">` and then `<p>`.", "The box ends up plain, because it was toggled twice.", "Add a third toggle at the end. Now the box stays red."],
        ("js-class-toggle", "toggle"), [('box.classList.toggle("hot");', "Switches the class on or off.")], rem=5),
      BOX, L(*find("box", "p"), 'box.classList.toggle("hot");', "console.log(box);", 'box.classList.toggle("hot");', "console.log(box);"), HOT),
  quiz("You want a box to change its colour, border and padding together. What is the best way?", ["Put the styles in a CSS class and add the class", "Write a long string in textContent", "Make a new HTML file for the box", "Put the styles in the console"],
       "One class can hold many styles. Your code only has to switch the class on."),
  predict(BOX, L(*find("box", "p"), 'box.classList.add("hot");', 'box.classList.toggle("hot");', 'box.classList.toggle("hot");', "console.log(box);"), ['<p class="hot">', "<p>", '<p class="hot hot">', "null"],
          "add puts the class on. The first toggle takes it off, and the second toggle puts it back.", "The paragraph starts with no class. Predict what the console shows. Then run the code to check.", HOT),
  fill("Put the class hot on the box.", L(*find("box", "p"), "box.[[classList]].[[add]]([[\"hot\"]]);"), ["style", "push", '".hot"'],
       "classList holds the classes and add puts one on. The name has no dot."),
  page_task("Spot the bug: one dot too many", P("The paragraph should turn red, but nothing happens. Fix line 3."), BOX, L(*find("box", "p"), 'box.classList.add(".hot");'),
       "The dot belongs in CSS and in selectors. classList needs only the name.", [has_class("p", "The paragraph", "hot"), RUNS], L(*find("box", "p"), 'box.classList.add("hot");'), HOT),
  page_task("Your turn: to-do list", P("Look at `index.html` and `styles.css`. The class `done` puts a line through a job. The first job is finished, so add `done` to the item with the id `a`. The second job is not finished, so remove `done` from the item with the id `b`. Then toggle the class `big` on the `h1`."),
       page("Jobs", "<h1>Jobs</h1>", "<ul>", '  <li id="a">Feed the cat</li>', '  <li id="b" class="done">Tidy up</li>', "</ul>"),
       L("// Job a: add done", "", "// Job b: remove done", "", "// Heading: toggle big"), 'Find "#a", "#b" and "h1" first. Then use classList.add, classList.remove and classList.toggle.',
       [has_class("#a", "The first job", "done"), no_class("#b", "The second job", "done"), has_class("h1", "The heading", "big"), tool("classList", 3), tool("toggle"), NOVAR, RUNS],
       L(*find("a", "#a"), 'a.classList.add("done");', *find("b", "#b"), 'b.classList.remove("done");', *find("title", "h1"), 'title.classList.toggle("big");'),
       CSS + L(".done {", "  text-decoration: line-through;", "  color: #4b5563;", "}", ".big {", "  font-size: 48px;", "}"))),

 lesson("making-new-elements", "Making New Elements", "Add new parts to the page while it is open.",
  web(learn("Create, fill, append",
        P("Your code can also add things that were never in the HTML file.",
          "First, `createElement` makes a new, empty element. Give it the tag name you want.*",
          "Next, give the element some text with `textContent`.",
          "Last, choose where it goes. `append` puts it inside another element, after everything that is already there.*"),
        [".createElement()", ".append()"], None,
        ["Try it and press Run. `Eggs` is now under `Milk` in the list.", "Put `//` in front of the last line and run it again. The new item is made, but it is not on the page."],
        ("js-create-append", "create"), [('document.createElement("li")', "Makes a new li."), ("list.append(item);", "Puts it at the end of the list.")]),
      page("Shopping", "<h1>Shopping</h1>", "<ul>", "  <li>Milk</li>", "</ul>"), L(*find("list", "ul"), "let item =", '  document.createElement("li");', 'item.textContent = "Eggs";', "list.append(item);")),
  web(learn("A list from an array",
        P("Now put your skills together. An array holds the data, a loop goes through it, and the page shows it.",
          "Each time round, the loop makes one new `li`, fills it and appends it.",
          "Shops, games and message apps all build their pages in this way."),
        (), None,
        ["Try it and press Run. The empty list now has three items.", "Add another animal to the array. The page grows by itself.", "The line that makes `item` is inside the loop, so each animal gets its own `li`."],
        ("js-append-loop", "append"), [("for (let pet of pets) { }", "Make, fill and append one element in each turn.")], rem=6),
      page("Pets", "<h1>Pets</h1>", "<ul></ul>"), L('let pets = ["cat", "dog", "hen"];', *find("list", "ul"), "for (let pet of pets) {", "  let item =", '    document.createElement("li");', "  item.textContent = pet;", "  list.append(item);", "}")),
  quiz("Your code makes a new paragraph and gives it text, but you cannot see it on the page. What is missing?", ["It has not been appended", "It has no class", "It has no id", "It is not in the console"],
       "A new element is not on the page until you append it to something that is."),
  predict(page("Count", "<ul>", "  <li>Ant</li>", "  <li>Bee</li>", "</ul>"), L(*find("list", "ul"), "let item =", '  document.createElement("li");', 'item.textContent = "Fly";', "let n = list.children.length;", "console.log(n);"), ["2", "3", "1", "0"],
          "The new li was made, but it was never appended. The list still has 2 children.", "The list on the page has 2 items. Predict what the console shows. Then run the code to check."),
  fill("Add a new paragraph to the end of the page.", L("let note =", "  document.[[createElement]](\"p\");", 'note.textContent = "The end";', "document.body.[[append]]([[note]]);"), ["makeElement", "push", '"note"'],
       "createElement makes the paragraph and append puts it at the end of the body. note is a variable, so it has no quote marks."),
  page_task("Spot the bug: only one item", P("The page should show all three colours, but it shows only `blue`. The same `li` is used again and again, so it just moves and changes. Move lines 6 and 7 into the loop."),
       page("Colours", "<h1>Colours</h1>", "<ul></ul>"), L("let all = [", '  "red", "tan", "blue"', "];", *find("list", "ul"), "let item =", '  document.createElement("li");', "for (let col of all) {", "  item.textContent = col;", "  list.append(item);", "}"),
       "The loop must create a new li each time, so put the createElement lines straight after the {.",
       [count_is("ul li", 3, "list items", "The list must have 3 items. Create a new <code>li</code> inside the loop."), text_is("ul li", "The first item", "red"), RUNS],
       L("let all = [", '  "red", "tan", "blue"', "];", *find("list", "ul"), "for (let col of all) {", "  let item =", '    document.createElement("li");', "  item.textContent = col;", "  list.append(item);", "}")),
  page_task("Your turn: top games", P("Show every game from the array in the numbered list, `ol`. Use a loop. Then change the heading to say how many games there are: `3 games`. Use `.length`, so that it still works for a longer array."),
       page("Games", "<h1>Games</h1>", "<ol></ol>"), L("let games = [", '  "Chess", "Tag", "Snap"', "];"), "In the loop, create an li, set its textContent and append it to the ol. For the heading, use `${games.length} games`.",
       [count_is("ol li", 3, "list items", "The <code>ol</code> must have 3 items, one for each game."), text_is("ol li:first-child", "The first item", "Chess"), text_is("ol li:last-child", "The last item", "Snap"), text_is("h1", "The heading", "3 games"),
        uses("for", 1, "Uses a for loop", "Go through <code>games</code> with a <code>for</code> loop."), cond("\\.length\\b", "Uses .length", "Use <code>games.length</code> to get the number of games."), NOVAR, RUNS],
       L("let games = [", '  "Chess", "Tag", "Snap"', "];", *find("list", "ol"), "for (let game of games) {", "  let item =", '    document.createElement("li");', "  item.textContent = game;", "  list.append(item);", "}",
         *find("title", "h1"), "let n = games.length;", "title.textContent = `${n} games`;"))),

 lesson("section-7-quiz-and-project", "Quiz and Project: Night Mode Page", "Check what you know, then build a page with a night mode button.",
  learn("Section 7 review", "<p>Time to check what you have learned in Section 7.</p><ol><li>Answer five quiz questions.</li><li>Fill in the gaps in one piece of code.</li><li>Build the project: Night mode page.</li></ol>",
        pic=("js-dom-tree", "tree"), rem=7),
  quiz("What is the DOM?", ["The page stored as a tree of elements", "A file that holds your CSS", "A tool that finds spelling mistakes", "The name of the script file"], "The browser builds the tree from your HTML, and JavaScript works with it."),
  predict(page("Two lines", "<p>One</p>", "<p>Two</p>"), L(*find("box", "p"), "console.log(box.textContent);"), ["One", "Two", "OneTwo", "null"],
          "querySelector gives only the first match, so the second paragraph is not used.", "The page has two paragraphs, One and then Two. Predict what the console shows. Then run the code to check."),
  quiz("Your code stops with a TypeError that says null. What should you check first?", ["The selector you gave to querySelector", "The number of lines in your code", "The colours in your CSS", "The title of the page"], "null means querySelector found nothing. Check the spelling and the # or the dot."),
  quiz("Which line makes the text of box bigger?", ['box.style.fontSize = "30px";', 'box.style.font-size = "30px";', "box.style.fontSize = 30;", 'box.fontSize = "30px";'], "The name is in camelCase, it comes after .style, and the size has a unit."),
  predict(page("List", "<ul>", "  <li>Pen</li>", "</ul>"), L(*find("list", "ul"), "for (let i = 1; i <= 2; i++) {", "  let item =", '    document.createElement("li");', "  item.textContent = i;", "  list.append(item);", "}", "let n = list.children.length;", "console.log(n);"), ["3", "2", "1", "0"],
          "The list starts with 1 item. The loop runs twice and adds a new item each time.", "The list on the page has 1 item. Predict what the console shows. Then run the code to check."),
  fill("Switch the class dark on or off for the whole page.", L("let page = document.[[body]];", 'page.[[classList]].[[toggle]]("dark");'), ["title", "style", "append"],
       "document.body is the visible page. toggle adds the class if it is missing, and removes it if it is there."),
  page_task("Project: Night mode page", "<p>Build a page about night animals, with a button that switches between day and night.</p><ul>"
       "<li>Change the heading to <code>Night Zoo</code>.</li>"
       "<li>Show the three animals from the array in the list on the page. Use a loop.</li>"
       "<li>Define a function called <code>swap()</code>. Each time it runs, it toggles the class <code>dark</code> on <code>document.body</code>.</li>"
       "<li><code>swap()</code> also changes the text on the button. When the page is dark, the button says <code>Day mode</code>. When it is not, the button says <code>Night mode</code>. Use the variable <code>night</code> to remember which one it is.</li></ul>"
       "<p>The last lines are given. They tell the browser to run <code>swap</code> when someone clicks the button. You will learn how they work in Section 8. Until you define <code>swap</code>, they cause an error.</p>"
       "<p>Press <strong>Run</strong>, then click the button in the preview to test it. <strong>Submit</strong> clicks the button too.</p>"
       "<p><strong>Extra challenge:</strong> add a paragraph to the page with <code>createElement</code>. Make <code>swap()</code> change its text to <code>The owls are awake</code> or <code>The owls are asleep</code>.</p>",
       page("Night mode", "<h1>Animals</h1>", '<button id="go">Night mode</button>', "<ul></ul>"),
       L("let zoo = [", '  "Owl", "Bat", "Fox"', "];", "let night = false;", *find("btn", "#go"), "", "// Change the heading", "", "// Show the animals", "", "// Define swap()", "", "// Given: a click runs swap", "btn.addEventListener(", '  "click", swap', ");"),
       "In swap, write night = !night; to change false to true and back again. Then toggle the class, and use if (night) to choose the text for the button.",
       [text_is("h1", "The heading", "Night Zoo"), count_is("ul li", 3, "animals in the list", "The list must have 3 items, one for each animal in <code>zoo</code>."), text_is("ul li", "The first animal", "Owl"), makes("swap"), tool("toggle"),
        no_class("body", "At the start, the page", "dark"),
        {"type": "click_then", "click": "#go", "times": 1, "checks": [{"type": "dom_class", "selector": "body", "has": "dark"}, {"type": "dom_text", "selector": "#go", "is": "Day mode"}],
         "label": "After 1 click, the page is dark and the button says Day mode", "fail": "The checker clicked the button once. The body must have the class <code>dark</code>, and the button must say <code>Day mode</code>."},
        {"type": "click_then", "click": "#go", "times": 2, "checks": [{"type": "dom_class", "selector": "body", "lacks": "dark"}, {"type": "dom_text", "selector": "#go", "is": "Night mode"}],
         "label": "After 2 clicks, the page is light and the button says Night mode", "fail": "The checker clicked the button twice. The class <code>dark</code> must be gone, and the button must say <code>Night mode</code> again."},
        NOVAR, RUNS],
       L("let zoo = [", '  "Owl", "Bat", "Fox"', "];", "let night = false;", *find("btn", "#go"), *find("title", "h1"), 'title.textContent = "Night Zoo";', *find("list", "ul"), "for (let animal of zoo) {", "  let item =", '    document.createElement("li");', "  item.textContent = animal;", "  list.append(item);", "}",
         "function swap() {", "  night = !night;", "  let page = document.body;", '  page.classList.toggle("dark");', '  let msg = "Night mode";', "  if (night) {", '    msg = "Day mode";', "  }", "  btn.textContent = msg;", "}", "btn.addEventListener(", '  "click", swap', ");"),
       CSS + L("button {", "  font-size: 18px;", "  padding: 10px 16px;", "}", ".dark {", "  background-color: #111827;", "  color: #f9fafb;", "}"), project=True)),
]

# The right answer's letter for each quiz, in order: all four letters are used, and never three in a row
QUIZZES = [s for l in lessons for s in l["steps"] if s["type"] == "quiz"]
for s, letter in zip(QUIZZES, "ACBDCADBACDABDACB", strict=True):
    s["pos"] = "ABCD".index(letter)


if __name__ == "__main__":
    for l in lessons:
        for s in l["steps"]:
            assert s.get("html", "").count("<!--term-->") == len(s.get("terms", [])), (l["id"], s.get("title"))
            scripts = [f["script.js"] for f in (s.get("files"), s.get("solution_files")) if f] + ([s["code"]] if s["type"] == "fill" or not s.get("files") and s.get("code") else [])
            for lines in scripts:
                for line in lines:
                    if len(line.replace("[[", "").replace("]]", "")) > MAX:
                        print("LONG", l["id"], repr(line))
    json.dump({"lessons": lessons}, open(JC / "section-7.json", "w"), indent=1, ensure_ascii=False)
    open(JC / "section-7.json", "a").write("\n")
    print("lessons", len(lessons))
