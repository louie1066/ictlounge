"""Builds content/css-course/section-1.json (CSS Basic, Section 1 Meet CSS). Run: python3 scripts/make_css_section1.py
Diagrams come from scripts/make_css_diagrams.py (section_1). Notes: scripts/make_css_notes1.py reuses T, ALT, REM and the helpers here.

CSS Basic tasks: "starter" / "code" / "solution" is index.html (the given page, locked in the editor) and "files" /
"solution_files" hold styles.css, which the learner writes. Code lines stay at about 30 characters (phone width)."""
import json
from pathlib import Path

CC = Path(__file__).resolve().parent.parent / "content" / "css-course"
CSS = "styles.css"
VALID = {"type": "valid", "label": "Has no mistakes for Check your code to point out",
         "fail": "Check your code found a problem. Read the yellow box under your code to fix it."}


def img(name, alt):
    return {"src": f"css-course/{name}.svg", "alt": alt, "width": 640, "height": 480}


def L(*lines):
    return list(lines)


def page(body, title="My page", link=True):
    """index.html: the head links styles.css (on two lines, to fit a phone), and the body lines are indented 4 spaces."""
    head = ["<!DOCTYPE html>", "<html>", "  <head>", f"    <title>{title}</title>"]
    if link:
        head += ['    <link rel="stylesheet"', '      href="styles.css">']
    return head + ["  </head>", "  <body>"] + ["    " + b if b else "" for b in body] + ["  </body>", "</html>"]


def css(*lines):
    return {CSS: list(lines)}


def rule(sel, prop, value=None, contains=None, label=None):
    """css_rule check on styles.css: the selector has the property (and the value)."""
    shown = f"{sel} {{ {prop}: {value}; }}" if value else f"{prop} in the {sel} rule"
    c = {"type": "css_rule", "file": CSS, "selector": sel, "prop": prop,
         "label": label or (f"styles.css has {shown}" if value else f"The {sel} rule sets {prop}"),
         "fail": f"In styles.css, add <code>{prop}: {value or '...'};</code> to the <code>{sel}</code> rule."}
    if value is not None:
        c["value"] = value
    if contains is not None:
        c["contains"] = contains
    return c


def shows(sel, prop, value, label, fail):
    """computed check: the page really shows it, with styles.css."""
    return {"type": "computed", "selector": sel, "prop": prop, "is": value, "label": label, "fail": fail}


def readable(sel, label):
    return {"type": "computed", "selector": sel, "prop": "color", "contrast": 3, "label": label,
            "fail": "The text and its background are too alike. Choose colours that stand out from each other."}


def comment_check():
    return {"type": "code_has", "file": CSS, "comments": True, "pattern": "/\\*[\\s\\S]*?\\*/", "label": "styles.css has a CSS comment",
            "fail": "Add a CSS comment between <code>/*</code> and <code>*/</code>."}


ALT = {
    "plain": "The same HTML page twice. On the left, HTML only: a black heading Pet Club and black text on white. On the right, the same HTML with CSS: a white heading on a teal band and centred teal text on a pale blue page. HTML says what is on the page, and CSS says how it looks.",
    "first": "The rule h1 { color: red; } in the file styles.css, and the page it makes: the heading Hello is red, and the plain paragraph under it is not changed. A rule picks what to style, then says how to style it.",
    "parts": "The parts of the rule h1 { color: red; }. The selector h1 picks what to style. The property color is the thing to change. The colon joins the property to its value. The value red is its setting. The semicolon ends the declaration. color: red; is a declaration. The curly brackets hold the declarations. Every rule follows the pattern selector { property: value; }.",
    "places": "Three places to write CSS. 1, an inline style: a style attribute on one tag, which styles only that tag. 2, a style tag in the head, which styles one page. 3, a stylesheet file called styles.css, which every page of a website can share. This course uses styles.css.",
    "link": "The head of index.html with a link tag: link rel equals stylesheet, href equals styles.css. An arrow joins it to the file styles.css, which holds a rule that makes h1 teal. href is the stylesheet's file name. The link goes in the head, and one stylesheet can style every page.",
    "layers": "Three layers of a web page. At the bottom, HTML is the structure: what is on the page. In the middle, CSS is the presentation: how it looks. On top, JavaScript is the behaviour: what the page does. This course teaches the CSS layer.",
    "comment": "CSS comments. A comment between slash star and star slash, such as Main heading, is a note for people: the browser skips it. Putting a whole rule inside a comment switches it off while you test, so the paragraph is not red. HTML comments do not work in CSS.",
}

T = {
    "Layer": {"word": "Layer", "say": "One job in a web page. The layers are structure (HTML), look (CSS) and behaviour (JavaScript).", "eg": "HTML, then CSS, then JavaScript", "mark": "CSS"},
    "HTML": {"word": "HTML", "say": "The language for the structure of a page: what is on it.", "eg": "<h1>Pet Club</h1>", "mark": "<h1>"},
    "JavaScript": {"word": "JavaScript", "say": "The language that makes a page do things when you click or type.", "eg": "alert(\"Hi!\");", "mark": "alert"},
    "CSS": {"word": "CSS", "say": "The language that says how a web page looks: colours, sizes and spacing.", "eg": "h1 { color: red; }", "mark": "color: red;"},
    "Style": {"word": "Style", "say": "How something looks: its colour, size, font and the space around it.", "eg": "color: blue;", "mark": "blue"},
    "Rule": {"word": "Rule", "say": "One CSS instruction. It picks what to style and says how to style it.", "eg": "h1 { color: red; }", "mark": "h1 { color: red; }"},
    "color": {"word": "color", "say": "The property for text colour. CSS uses the US spelling, with no u.", "eg": "color: red;", "mark": "color"},
    "Selector": {"word": "Selector", "say": "Picks which elements the rule styles.", "eg": "h1 { color: red; }", "mark": "h1"},
    "Property": {"word": "Property", "say": "The thing you want to change, like colour or size.", "eg": "color: red;", "mark": "color"},
    "Value": {"word": "Value", "say": "The setting you give the property.", "eg": "color: red;", "mark": "red"},
    "Declaration": {"word": "Declaration", "say": "One property and its value. It ends with a semicolon.", "eg": "h1 { color: red; }", "mark": "color: red;"},
    "Colon": {"word": "Colon", "say": "Joins a property to its value. Read it as \"is set to\".", "eg": "color: red;", "mark": ":"},
    "Semicolon": {"word": "Semicolon", "say": "Ends a declaration. Never leave it out.", "eg": "color: red;", "mark": ";"},
    "Curly brackets": {"word": "Curly brackets", "say": "Hold the declarations for one selector.", "eg": "h1 { color: red; }", "mark": "{ color: red; }"},
    "Inline style": {"word": "Inline style", "say": "A style attribute on one tag. It styles only that tag.", "eg": "<p style=\"color: red;\">", "mark": "style=\"color: red;\""},
    "style tag": {"word": "style tag", "say": "Holds rules in the head of one page.", "eg": "<style> ... </style>", "mark": "<style>"},
    "Stylesheet": {"word": "Stylesheet", "say": "A separate .css file of rules. Many pages can share it.", "eg": "styles.css", "mark": "styles.css"},
    "link tag": {"word": "link tag", "say": "Joins a stylesheet to a page. It goes in the head.", "eg": "<link rel=\"stylesheet\" href=\"styles.css\">", "mark": "href=\"styles.css\""},
    "CSS comment": {"word": "CSS comment", "say": "A note in your CSS. The browser skips it.", "eg": "/* Main heading */", "mark": "/* Main heading */"},
}

REM = {
    0: ["A web page has three layers: HTML, CSS and JavaScript.",
        "HTML is the structure, CSS is the look and JavaScript is the behaviour.",
        "CSS sits on top of HTML. It changes only how the page looks."],
    1: ["HTML says what is on the page. CSS says how it looks.",
        "The same HTML can look very different with different CSS."],
    2: ["A rule starts with what to style, then the style inside curly brackets.",
        "CSS spells colour as <code>color</code>, with no u.",
        "Change the CSS and press Run to see the page change."],
    3: ["A rule is <code>selector { property: value; }</code>.",
        "Every declaration ends with a semicolon.",
        "One pair of curly brackets can hold many declarations."],
    4: ["CSS can go in three places: a style attribute, a style tag, or a stylesheet file.",
        "One stylesheet can style every page of a website, so this course uses styles.css.",
        "The link tag in the head joins styles.css to the page."],
    5: ["A CSS comment starts with <code>/*</code> and ends with <code>*/</code>.",
        "The browser ignores comments, so use them to explain your CSS.",
        "HTML comments (<code>&lt;!-- --&gt;</code>) do not work in CSS."],
    6: ["Write one rule for each kind of element you want to style.",
        "Compare your page with the Goal picture, then fix the CSS until they match."],
}

PET = page(["<h1>Pet Club</h1>", "<p>We meet on Mondays.</p>", "<p>Bring a photo of", "  your pet!</p>"], "Pet Club")

lessons = []

# ---------- Lesson 0: the layers of a web page ----------
lessons.append({"id": "web-layers", "title": "The Layers of a Web Page",
 "summary": "See the three layers of a web page, HTML, CSS and JavaScript, and where CSS fits.",
 "steps": [
  {"type": "learn", "title": "A page is built in layers",
   "html": "<p>A web page is built in <strong>layers</strong>. Each layer has one job.</p><!--term-->"
           "<p><strong>HTML</strong> is the bottom layer. It is the <strong>structure</strong>: the headings, text, pictures and links.</p><!--term-->"
           "<p><strong>JavaScript</strong> is the top layer. It is the <strong>behaviour</strong>: what the page does when you click or type.</p><!--term-->"
           "<p>In the middle is <strong>CSS</strong>. It is the <strong>presentation</strong>: how the page looks. CSS is the layer you learn in this course.</p>",
   "terms": [T["Layer"], T["HTML"], T["JavaScript"]],
   "image": img("css-web-layers", ALT["layers"]),
   "cheat": [{"code": "<h1>Hello</h1>", "say": "HTML layer: what is on the page."},
             {"code": "h1 { color: red; }", "say": "CSS layer: how the page looks."},
             {"code": "alert(\"Hi!\");", "say": "JavaScript layer: what the page does."}]},
  {"type": "quiz", "ask": "Which layer says how a web page looks?",
   "options": ["HTML", "CSS", "JavaScript", "The web browser"], "answer": 1,
   "explain": "CSS is the look layer: colours, fonts, sizes and spacing. HTML holds what is on the page, and JavaScript makes it do things."},
  {"type": "learn", "title": "Where CSS fits",
   "html": "<p>The browser reads the <strong>HTML</strong> first, because the page needs its content before anything else. Then <strong>CSS</strong> styles that content. <strong>JavaScript</strong> adds actions last.</p>"
           "<p>CSS never adds words or pictures to the page, and it does not make things happen. It only changes how the HTML looks.</p>",
   "code": PET,
   "files": css("body {", "  background-color: azure;", "}", "h1 {", "  color: teal;", "}"),
   "after": "<ul><li>Try it. The HTML is the same on the index.html tab. The look comes from styles.css.</li>"
            "<li>In styles.css, delete everything and press Run. The words are still there, because that is the HTML layer, but the look is gone.</li>"
            "<li>Press <strong>Reset code</strong> to bring the CSS back.</li></ul>",
   "cheat": [{"code": "body { background-color: azure; }", "say": "CSS changes the look. The HTML stays the same."}],
   "remember": REM[0]},
  {"type": "quiz", "ask": "A page has a button that adds 1 to a score each time you click it. Which layer makes the button work?",
   "options": ["HTML", "CSS", "JavaScript", "SQL queries"], "answer": 2,
   "explain": "JavaScript is the behaviour layer. HTML can show the button and CSS can colour it, but JavaScript makes the score change."},
  {"type": "quiz", "ask": "All the CSS is taken away from a web page. What happens?",
   "options": ["The words and pictures stay, but the page looks plain", "The words stay, but all of the pictures disappear", "The page goes blank because the HTML cannot be shown", "The browser shows the HTML tags instead of the page"], "answer": 0,
   "explain": "The content comes from the HTML, so it stays. Without CSS the browser uses plain default styles."},
 ]})

# ---------- Lesson 1 ----------
lessons.append({"id": "what-css-is", "title": "What CSS Is",
 "summary": "See how CSS changes the look of a page that is already written in HTML, and make your first change.",
 "steps": [
  {"type": "learn", "title": "HTML and CSS work together",
   "html": "<p>In HTML Basic you wrote the <strong>content</strong> of a page: headings, paragraphs, pictures and links. HTML says <strong>what</strong> is on the page.</p>"
           "<p><strong>CSS</strong> says <strong>how</strong> it looks. It sets colours, sizes, fonts and spacing.</p><!--term-->"
           "<p>The look of something is its <strong>style</strong>. In this course the HTML is already written for you, so you only write the style.</p><!--term-->",
   "terms": [T["CSS"], T["Style"]],
   "image": img("css-plain-vs-styled", ALT["plain"]),
   "code": PET,
   "files": css("body {", "  background-color: azure;", "}", "h1 {", "  color: white;", "  background-color: teal;", "  text-align: center;", "}",
                "p {", "  color: teal;", "  text-align: center;", "}"),
   "after": "<ul><li>Try it. The editor opens on <strong>styles.css</strong>, where the CSS lives. Press Run to see the page.</li>"
            "<li>Click the <strong>index.html</strong> tab to see the HTML. It has a lock, because you do not need to change it.</li>"
            "<li>Back in styles.css, change <code>teal</code> to <code>purple</code> in the h1 rule and press Run.</li></ul>",
   "cheat": [{"code": "h1 { color: red; }", "say": "CSS. It changes how every h1 looks."}]},
  {"type": "quiz", "ask": "What does CSS do?",
   "options": ["It sets how the page looks: colours, sizes and spacing", "It adds the words and pictures to the page", "It puts the page on the internet", "It checks the HTML for spelling mistakes"], "answer": 0,
   "explain": "CSS is about the look of the page. The words and pictures come from the HTML."},
  {"type": "learn", "title": "Same HTML, new look",
   "html": "<p>Here is the same Pet Club page with different CSS. The HTML has not changed at all. Only styles.css is different.</p>"
           "<p>Web designers use this all the time. They can give a whole website a new look by changing the CSS, without touching the HTML.</p>",
   "code": PET,
   "files": css("body {", "  background-color: black;", "}", "h1 {", "  color: gold;", "}", "p {", "  color: white;", "}"),
   "after": "<ul><li>Try it. The page is dark, with a gold heading.</li><li>Click the index.html tab. It is the same HTML as before.</li><li>Change <code>gold</code> to <code>orange</code> and press Run.</li></ul>",
   "cheat": [{"code": "body { background-color: black; }", "say": "Colours the whole page."}],
   "remember": REM[1]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(["<h1>Fruit</h1>", "<p>Apples are crunchy.</p>"], "Fruit"),
   "files": css("p {", "  color: green;", "}"),
   "options": ["A black heading and a green paragraph", "A green heading and a green paragraph", "A green heading and a black paragraph", "Black text, because the CSS is in a different file"], "answer": 0,
   "explain": "The rule starts with p, so it only styles the paragraph. The heading stays black. The link tag in index.html joins the two files."},
  {"type": "fill", "ask": "Complete the CSS so every paragraph is green.",
   "code": L("p {", "  [[color]]: [[green]];", "}"),
   "extra": ["colour", "paint", "p"],
   "explain": "color is the word for text colour in CSS. The value green comes after the colon."},
  {"type": "code", "title": "Spot the bug: the wrong heading",
   "html": "<p>The heading should be purple, but it stays black. The rule styles <code>h2</code>. Click the index.html tab to see which heading tag the page really uses. Then fix the rule in styles.css.</p>",
   "starter": page(["<h1>Art Club</h1>", "<p>Paint and draw.</p>"], "Art Club"),
   "files": css("h2 {", "  color: purple;", "}"),
   "hint": "The page uses h1, not h2. Change h2 to h1 in styles.css.",
   "checks": [rule("h1", "color", "purple"), shows("h1", "color", "purple", "The heading is purple", "The heading is not purple yet. The rule must start with the tag the page uses."), VALID],
   "solution": page(["<h1>Art Club</h1>", "<p>Paint and draw.</p>"], "Art Club"),
   "solution_files": css("h1 {", "  color: purple;", "}")},
  {"type": "code", "title": "Your turn: make it yours",
   "html": "<p>Give the Pet Club page a new look in styles.css:</p><ul><li>Give the <strong>body</strong> a background colour.</li><li>Give the <strong>h1</strong> a text colour that is easy to read on that background.</li></ul><p>The Goal shows one way to do it. Your colours can be different.</p>",
   "starter": PET,
   "files": css("/* Write your CSS here */"),
   "hint": "Write body { background-color: lavender; } and h1 { color: indigo; }. Choose your own colours.",
   "checks": [rule("body", "background-color"), rule("h1", "color"), readable("h1", "The heading is easy to read on the background"), VALID],
   "solution": PET,
   "solution_files": css("body {", "  background-color: lavender;", "}", "h1 {", "  color: indigo;", "}")},
 ]})

# ---------- Lesson 2 ----------
HELLO = page(["<h1>Hello!</h1>", "<p>A plain paragraph.</p>"], "Hello")
lessons.append({"id": "your-first-rule", "title": "Your First Rule",
 "summary": "Write a CSS rule that changes the colour of a heading, then add a rule of your own.",
 "steps": [
  {"type": "learn", "title": "One rule, one change",
   "html": "<p>CSS is written as <strong>rules</strong>. A rule picks what to style, then says how to style it.</p><!--term-->"
           "<p>The rule <code>h1 { color: red; }</code> makes every h1 heading red. <strong>color</strong> sets the colour of the text. Watch the spelling: CSS uses <code>color</code>, not colour.</p><!--term-->",
   "terms": [T["Rule"], T["color"]],
   "image": img("css-first-rule", ALT["first"]),
   "code": HELLO,
   "files": css("h1 { color: red; }"),
   "after": "<ul><li>Try it. The heading is red. The paragraph is not changed, because the rule only picks h1.</li><li>Change <code>red</code> to <code>blue</code> and press Run.</li><li>Try <code>darkorange</code> too. CSS knows 148 colour names.</li></ul>",
   "cheat": [{"code": "h1 { color: red; }", "say": "A rule that makes every h1 red."}]},
  {"type": "quiz", "ask": "Which word does CSS use for the colour of text?",
   "options": ["color", "colour", "text-color", "font-colour"], "answer": 0,
   "explain": "CSS uses the US spelling color. The other words are not CSS properties, so the browser ignores them."},
  {"type": "learn", "title": "A rule for each tag",
   "html": "<p>Write one rule for each kind of tag you want to style. Put each rule on its own line.</p>"
           "<p>The rule only changes the tags it picks. Here, the h1 rule does not touch the paragraph, and the p rule does not touch the heading.</p>",
   "code": HELLO,
   "files": css("h1 { color: red; }", "p { color: blue; }"),
   "after": "<ul><li>Try it. The heading is red and the paragraph is blue.</li><li>Change <code>blue</code> to <code>green</code> and press Run.</li><li>Delete the p rule and press Run. The paragraph goes back to black.</li></ul>",
   "cheat": [{"code": "p { color: blue; }", "say": "A rule that makes every paragraph blue."}],
   "remember": REM[2]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(["<h1>Big news</h1>", "<h2>Small news</h2>"], "News"),
   "files": css("h1 { color: orange; }"),
   "options": ["The h1 is orange and the h2 is black", "Both headings are orange", "Only the h2 is orange", "Nothing is orange, because there is no h2 rule"], "answer": 0,
   "explain": "The rule picks h1, so only the h1 is orange. The h2 is a different tag, so it keeps its normal colour."},
  {"type": "fill", "ask": "Complete the rule so every h1 is red.",
   "code": L("[[h1]] [[{]] color: red; [[}]]"),
   "extra": ["<h1>", "(", ")"],
   "explain": "A rule starts with the tag name, with no angle brackets. The style goes inside curly brackets."},
  {"type": "code", "title": "Spot the bug: British spelling",
   "html": "<p>The heading should be green, but it stays black. Press <strong>Check your code</strong> to see why, then fix the rule.</p>",
   "starter": page(["<h1>Green Team</h1>", "<p>We plant trees.</p>"], "Green Team"),
   "files": css("h1 { colour: green; }"),
   "hint": "CSS uses the US spelling. Change colour to color.",
   "checks": [rule("h1", "color", "green"), VALID],
   "solution": page(["<h1>Green Team</h1>", "<p>We plant trees.</p>"], "Green Team"),
   "solution_files": css("h1 { color: green; }")},
  {"type": "code", "title": "Your turn: two rules",
   "html": "<p>Write two rules in styles.css:</p><ul><li>One that gives the <strong>h1</strong> a colour.</li><li>One that gives the <strong>p</strong> a different colour.</li></ul>",
   "starter": page(["<h1>Space Facts</h1>", "<p>Mars has two moons.</p>"], "Space"),
   "files": css(""),
   "hint": "Write h1 { color: navy; } on one line and p { color: purple; } on the next. Pick your own colours.",
   "checks": [rule("h1", "color"), rule("p", "color"), VALID],
   "solution": page(["<h1>Space Facts</h1>", "<p>Mars has two moons.</p>"], "Space"),
   "solution_files": css("h1 { color: navy; }", "p { color: purple; }")},
 ]})

# ---------- Lesson 3 ----------
CAFE = page(["<h1>Cafe Menu</h1>", "<p>Soup of the day:", "  tomato.</p>"], "Cafe")
lessons.append({"id": "parts-of-a-rule", "title": "The Parts of a Rule",
 "summary": "Name the selector, property, colon, value, semicolon, declaration and curly brackets of a rule, and write a rule with several declarations.",
 "steps": [
  {"type": "learn", "title": "Seven parts",
   "html": "<p>Every rule is made of the same parts. Look at <code>h1 { color: red; }</code>.</p>"
           "<p>The <strong>selector</strong> comes first. It picks which elements to style.</p><!--term-->"
           "<p>The <strong>property</strong> is what you want to change.</p><!--term-->"
           "<p>The <strong>colon</strong> joins the property to its value. Read it as \"is set to\".</p><!--term-->"
           "<p>The <strong>value</strong> is the new setting for the property.</p><!--term-->"
           "<p>The <strong>semicolon</strong> ends the declaration.</p><!--term-->"
           "<p>A property, a colon, a value and a semicolon make a <strong>declaration</strong>.</p><!--term-->"
           "<p>The <strong>curly brackets</strong> hold the declarations.</p><!--term-->",
   "terms": [T["Selector"], T["Property"], T["Colon"], T["Value"], T["Semicolon"], T["Declaration"], T["Curly brackets"]],
   "image": img("css-rule-parts", ALT["parts"]),
   "code": CAFE,
   "files": css("h1 { color: brown; }"),
   "after": "<ul><li>Try it. The selector is <code>h1</code>, the property is <code>color</code> and the value is <code>brown</code>.</li><li>Change the selector to <code>p</code> and press Run. Now the paragraph is brown instead.</li></ul>",
   "cheat": [{"code": "selector { property: value; }", "say": "The parts of every rule."},
            {"code": "h1", "say": "selector: what to style."},
            {"code": "{ }", "say": "curly brackets: hold the declarations."},
            {"code": "color", "say": "property: what to change."},
            {"code": ":", "say": "colon: joins the property to its value."},
            {"code": "red", "say": "value: the setting."},
            {"code": ";", "say": "semicolon: ends the declaration."}]},
  {"type": "quiz", "ask": "In the rule <code>p { color: green; }</code>, which part is the value?",
   "options": ["green", "p", "color", "{ }"], "answer": 0,
   "explain": "The value is the setting after the colon. p is the selector, color is the property, and { } are the curly brackets."},
  {"type": "quiz", "ask": "What does the colon do in <code>color: red;</code>?",
   "options": ["It ends the declaration", "It joins the property to its value", "It starts the rule", "It marks a comment"], "answer": 1,
   "explain": "The colon joins the property to its value, so color: red; reads as color is set to red. The semicolon is what ends the declaration."},
  {"type": "learn", "title": "Many declarations",
   "html": "<p>One rule can hold many declarations. Put each one on its own line and indent it with two spaces. It is easier to read.</p>"
           "<p>Every declaration ends with a <strong>semicolon</strong>. The browser uses it to see where one declaration stops and the next one starts.</p>",
   "code": CAFE,
   "files": css("h1 {", "  color: white;", "  background-color: brown;", "  text-align: center;", "}"),
   "after": "<ul><li>Try it. The heading is white, on a brown band, in the middle.</li><li><code>background-color</code> colours the space behind the text. <code>text-align: center</code> puts the text in the middle.</li><li>Add <code>font-size: 50px;</code> on a new line and press Run.</li></ul>",
   "cheat": [{"code": "h1 {\n  color: white;\n  background-color: brown;\n}", "say": "One rule, two declarations."}],
   "remember": REM[3]},
  {"type": "quiz", "predict": True, "ask": "Predict how the paragraph looks. Choose your answer, then run it to check.",
   "code": page(["<p>Night mode</p>"], "Night"),
   "files": css("p {", "  color: white;", "  background-color: black;", "}"),
   "options": ["White text on a black band", "Black text on a white band", "White text on a white page, so you cannot see it", "Black text on a black band"], "answer": 0,
   "explain": "color sets the text colour, so the text is white. background-color sets the space behind it, so that is black."},
  {"type": "fill", "ask": "Complete the rule so every h1 is navy.",
   "code": L("h1 [[{]]", "  [[color]][[:]] navy[[;]]", "[[}]]"),
   "extra": ["(", "=", "colour"],
   "explain": "The curly brackets open and close the rule. The declaration is the property color, a colon, the value navy and a semicolon."},
  {"type": "code", "title": "Spot the bug: a missing semicolon",
   "html": "<p>The heading should be navy and 40px, but the browser cannot read the rule. Press <strong>Check your code</strong> to find the line, then fix it.</p>",
   "starter": page(["<h1>Book Week</h1>", "<p>Bring a book.</p>"], "Book Week"),
   "files": css("h1 {", "  color: navy", "  font-size: 40px;", "}"),
   "hint": "The first declaration needs a semicolon after navy.",
   "checks": [rule("h1", "color", "navy"), rule("h1", "font-size", "40px"), VALID],
   "solution": page(["<h1>Book Week</h1>", "<p>Bring a book.</p>"], "Book Week"),
   "solution_files": css("h1 {", "  color: navy;", "  font-size: 40px;", "}")},
  {"type": "code", "title": "Your turn: a heading band",
   "html": "<p>Write <strong>one</strong> rule for the h1 with three declarations:</p><ul><li>a text colour</li><li>a background colour</li><li><code>text-align: center</code></li></ul><p>Make sure the text is easy to read on its background.</p>",
   "starter": page(["<h1>Sports Day</h1>", "<p>On Friday.</p>"], "Sports Day"),
   "files": css(""),
   "hint": "Write h1 { then color: white; then background-color: green; then text-align: center; then }. Put each declaration on its own line.",
   "checks": [rule("h1", "color"), rule("h1", "background-color"),
              shows("h1", "text-align", "center", "The heading is in the middle", "Add <code>text-align: center;</code> to the h1 rule."),
              readable("h1", "The heading is easy to read on its background"), VALID],
   "solution": page(["<h1>Sports Day</h1>", "<p>On Friday.</p>"], "Sports Day"),
   "solution_files": css("h1 {", "  color: white;", "  background-color: green;", "  text-align: center;", "}")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "where-css-lives", "title": "Where CSS Lives",
 "summary": "Find the three places CSS can go, see why a stylesheet is best, and use the link tag that joins it to a page.",
 "steps": [
  {"type": "learn", "title": "Inside the HTML",
   "html": "<p>CSS can go in three places. The first two are inside the HTML file.</p>"
           "<p>An <strong>inline style</strong> is a style attribute on one tag. You used these in HTML Basic.</p><!--term-->"
           "<p>A <strong>style tag</strong> in the head holds rules for that one page.</p><!--term-->"
           "<p>This example has no styles.css, so you can change the HTML. Find both in the code.</p>",
   "terms": [T["Inline style"], T["style tag"]],
   "image": img("css-three-places", ALT["places"]),
   "code": page(["<h1>Hello</h1>", '<p style="color: red;">', "  Only I am red.", "</p>", "<p>I am not red.</p>"], "Places", link=False)[:4]
           + ["    <style>", "      h1 { color: navy; }", "    </style>"] + page(["<h1>Hello</h1>", '<p style="color: red;">', "  Only I am red.", "</p>", "<p>I am not red.</p>"], "Places", link=False)[4:],
   "after": "<ul><li>Try it. The style tag makes the h1 navy. The inline style makes only the first paragraph red.</li><li>An inline style styles one tag. A style tag styles one page.</li></ul>",
   "cheat": [{"code": "<p style=\"color: red;\">", "say": "An inline style: one tag only."},
             {"code": "<style>\n  h1 { color: navy; }\n</style>", "say": "A style tag in the head: one page."}]},
  {"type": "quiz", "ask": "Which method writes CSS directly inside one HTML tag?",
   "options": ["An inline style", "A style tag", "A stylesheet", "A link tag"], "answer": 0,
   "explain": "An inline style is the style attribute written inside one tag, so it only styles that tag. A style tag styles one page, and a stylesheet can style many pages."},
  {"type": "learn", "title": "A stylesheet file",
   "html": "<p>The third place is a separate file of rules called a <strong>stylesheet</strong>. Its name ends in .css. In this course it is always <code>styles.css</code>.</p><!--term-->"
           "<p>A <strong>link tag</strong> in the head of the page joins the stylesheet to the page. <code>href</code> holds the file name.</p><!--term-->"
           "<p>A website can have many pages that all link to the same stylesheet. Change one rule and every page changes. That is why this course uses styles.css.</p>",
   "terms": [T["Stylesheet"], T["link tag"]],
   "image": img("css-link-tag", ALT["link"]),
   "code": page(["<h1>Chess Club</h1>", "<p>Tuesdays in room 4.</p>"], "Chess Club"),
   "files": css("h1 { color: teal; }"),
   "after": "<ul><li>Try it, then click the index.html tab. The link tag is in the head, on two lines so it fits a phone.</li><li>The h1 rule in styles.css makes the heading teal.</li></ul>",
   "cheat": [{"code": "<link rel=\"stylesheet\"\n  href=\"styles.css\">", "say": "The link tag joins styles.css to the page."}],
   "remember": REM[4]},
  {"type": "quiz", "predict": True, "ask": "The link tag says style.css, but the file is called styles.css. Predict what the page shows, then run it.",
   "code": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Robots</title>", '    <link rel="stylesheet"', '      href="style.css">', "  </head>", "  <body>", "    <h1>Robots</h1>", "  </body>", "</html>"],
   "files": css("h1 { color: red; }"),
   "options": ["A black heading, because the link names a file that is not there", "A red heading, because the browser finds styles.css anyway", "A red heading and an error message", "An empty page"], "answer": 0,
   "explain": "The browser looks for a file called style.css. There is no file with that name, so none of the rules are used and the heading stays black."},
  {"type": "fill", "ask": "Complete the link tag that joins styles.css to the page.",
   "code": L("<link [[rel]]=\"stylesheet\"", "  [[href]]=\"[[styles.css]]\">"),
   "extra": ["src", "style", "index.html"],
   "explain": "rel=\"stylesheet\" says what kind of file it is, and href gives its name: styles.css."},
  {"type": "code", "title": "Spot the bug: the wrong file name", "unlock": True,
   "html": "<p>The heading should be green, but the page has no style at all. This time the <strong>index.html</strong> tab is unlocked. Look at the link tag and fix the file name so it matches the styles.css tab.</p>",
   "starter": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Bake Sale</title>", '    <link rel="stylesheet"', '      href="style.css">', "  </head>", "  <body>", "    <h1>Bake Sale</h1>", "    <p>Cakes at lunch.</p>", "  </body>", "</html>"],
   "files": css("h1 { color: green; }"),
   "hint": "In index.html, change href=\"style.css\" to href=\"styles.css\": the name must match the tab exactly.",
   "checks": [{"type": "file_link", "href": "styles.css", "label": "index.html links to styles.css", "fail": "In the head of index.html, change the link to <code>href=\"styles.css\"</code>."},
              shows("h1", "color", "green", "The heading is green", "The heading is not green yet. Check the file name in the link tag."), VALID],
   "solution": page(["<h1>Bake Sale</h1>", "<p>Cakes at lunch.</p>"], "Bake Sale"),
   "solution_files": css("h1 { color: green; }")},
  {"type": "code", "title": "Your turn: move the styles", "unlock": True,
   "html": "<p>This page uses inline styles. Move them into the stylesheet:</p><ul><li>In styles.css, write rules that make the <strong>h1 red</strong> and the <strong>p green</strong>.</li><li>In index.html, delete both <code>style</code> attributes.</li></ul><p>The page should look the same as before, like the Goal.</p>",
   "starter": page(['<h1 style="color: red;">', "  Bake Sale", "</h1>", '<p style="color: green;">', "  Friday at lunch.", "</p>"], "Bake Sale"),
   "files": css(""),
   "hint": "In styles.css write h1 { color: red; } and p { color: green; }. Then delete style=\"color: red;\" and style=\"color: green;\" from the tags.",
   "checks": [rule("h1", "color", "red"), rule("p", "color", "green"),
              {"type": "code_lacks", "pattern": "<[a-z0-9]+[^>]*\\sstyle\\s*=", "label": "No tag in index.html has a style attribute", "fail": "Delete the style attribute from both tags in index.html. The rules in styles.css do the work now."},
              VALID],
   "solution": page(["<h1>", "  Bake Sale", "</h1>", "<p>", "  Friday at lunch.", "</p>"], "Bake Sale"),
   "solution_files": css("h1 { color: red; }", "p { color: green; }")},
 ]})

# ---------- Lesson 5 ----------
GARDEN = page(["<h1>Garden Club</h1>", "<p>We meet on Tuesday.</p>"], "Garden Club")
lessons.append({"id": "css-comments", "title": "CSS Comments",
 "summary": "Write notes in your CSS that the browser skips, and use a comment to switch a rule off while you test.",
 "steps": [
  {"type": "learn", "title": "Notes for people",
   "html": "<p>A <strong>CSS comment</strong> is a note for people who read your code. It starts with <code>/*</code> and ends with <code>*/</code>. The browser skips everything between them.</p><!--term-->"
           "<p>Use comments to label the parts of your stylesheet, such as <code>/* Headings */</code>. When the file gets long, they help you find things.</p>",
   "terms": [T["CSS comment"]],
   "image": img("css-comment", ALT["comment"]),
   "code": GARDEN,
   "files": css("/* Main heading */", "h1 { color: green; }", "", "/* Paragraphs */", "p { color: brown; }"),
   "after": "<ul><li>Try it. The comments do not show on the page.</li><li>A comment can go on its own line, above the rule it explains.</li></ul>",
   "cheat": [{"code": "/* Main heading */", "say": "A CSS comment. The browser skips it."}]},
  {"type": "quiz", "ask": "Which of these is a CSS comment?",
   "options": ["/* Header */", "<!-- Header -->", "// Header", "# Header"], "answer": 0,
   "explain": "CSS comments use /* and */. <!-- --> is an HTML comment, and // and # are comments in other languages."},
  {"type": "learn", "title": "Switch a rule off",
   "html": "<p>A comment can also hide a whole rule. Put <code>/*</code> before it and <code>*/</code> after it. The browser skips the rule, as if it was not there.</p>"
           "<p>This is handy when you test. You can switch a rule off, press Run, and switch it back on by taking the comment marks away.</p>",
   "code": GARDEN,
   "files": css("h1 { color: green; }", "/* p { color: red; } */"),
   "after": "<ul><li>Try it. The paragraph is black, because its rule is switched off.</li><li>Delete <code>/*</code> and <code>*/</code> and press Run. The paragraph turns red.</li></ul>",
   "cheat": [{"code": "/* p { color: red; } */", "say": "A rule switched off with a comment."}],
   "remember": REM[5]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": GARDEN,
   "files": css("/* h1 { color: red; } */", "p { color: blue; }"),
   "options": ["A black heading and a blue paragraph", "A red heading and a blue paragraph", "A red heading and a black paragraph", "Everything is black"], "answer": 0,
   "explain": "The h1 rule is inside a comment, so the browser skips it. The p rule is not, so the paragraph is blue."},
  {"type": "fill", "ask": "Complete the comment above the rule.",
   "code": L("[[/*]] Page colours [[*/]]", "body {", "  background-color: ivory;", "}"),
   "extra": ["<!--", "-->", "//"],
   "explain": "A CSS comment starts with /* and ends with */."},
  {"type": "code", "title": "Spot the bug: an HTML comment",
   "html": "<p>The heading should be maroon, but it stays black. The comment above the rule is an HTML comment, and the browser does not read it as a comment in CSS. Change it to a CSS comment.</p>",
   "starter": page(["<h1>Music Club</h1>", "<p>Bring your guitar.</p>"], "Music Club"),
   "files": css("<!-- Heading -->", "h1 { color: maroon; }"),
   "hint": "Change <!-- Heading --> to /* Heading */.",
   "checks": [{"type": "code_lacks", "file": CSS, "pattern": "<!--|-->", "label": "styles.css has no HTML comment", "fail": "Take out <code>&lt;!--</code> and <code>--&gt;</code>. They do not work in CSS."},
              comment_check(), shows("h1", "color", "maroon", "The heading is maroon", "The heading is not maroon yet. Fix the comment above the rule."), VALID],
   "solution": page(["<h1>Music Club</h1>", "<p>Bring your guitar.</p>"], "Music Club"),
   "solution_files": css("/* Heading */", "h1 { color: maroon; }")},
  {"type": "code", "title": "Your turn: label and switch off",
   "html": "<p>In styles.css:</p><ul><li>Add a comment above the h1 rule that says what it styles.</li><li>Switch the p rule off with a comment, so the paragraph is black again.</li></ul><p>Keep the h1 navy.</p>",
   "starter": GARDEN,
   "files": css("h1 { color: navy; }", "p { color: red; }"),
   "hint": "Write /* Heading */ above the h1 rule. Then put /* before the p rule and */ after it.",
   "checks": [comment_check(), rule("h1", "color", "navy"),
              shows("p", "color", "black", "The paragraph is black again", "The paragraph is still red. Put the p rule between <code>/*</code> and <code>*/</code>."), VALID],
   "solution": GARDEN,
   "solution_files": css("/* Heading */", "h1 { color: navy; }", "/* p { color: red; } */")},
 ]})

# ---------- Lesson 6 ----------
RUN = page(["<h1>Fun Run</h1>", "<h2>When</h2>", "<p>Saturday at 9 am.</p>", "<h2>Where</h2>", "<p>Round the park.</p>"], "Fun Run")
lessons.append({"id": "section-1-quiz-and-project", "title": "Section 1 Quiz and Project",
 "summary": "Check what you know about CSS rules, then colour a whole page to match the Goal.",
 "steps": [
  {"type": "learn", "title": "Section 1 review",
   "html": "<p>Time to check what you have learned in Section 1.</p><ol><li>Answer six quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: colour my page.</li></ol><p>Look at the picture to remember the parts of a rule.</p>",
   "image": img("css-rule-parts", ALT["parts"]),
   "remember": REM[6]},
  {"type": "quiz", "ask": "Which part of <code>h2 { color: blue; }</code> is the selector?",
   "options": ["h2", "color", "blue", "color: blue;"], "answer": 0,
   "explain": "The selector comes before the curly brackets and picks what to style. color is the property, blue is the value, and color: blue; is the declaration."},
  {"type": "quiz", "ask": "True or false? CSS changes the words on the page.",
   "options": ["True", "False"], "answer": 1,
   "explain": "The words come from the HTML. CSS only changes how they look."},
  {"type": "quiz", "ask": "What ends every declaration?",
   "options": ["A semicolon ;", "A colon :", "A comma ,", "A full stop ."], "answer": 0,
   "explain": "Every declaration ends with a semicolon. The colon goes between the property and the value."},
  {"type": "quiz", "ask": "Where does the link tag go?",
   "options": ["In the head of index.html", "In styles.css", "At the end of the body", "Inside the h1 tag"], "answer": 0,
   "explain": "The link tag goes in the head of the page. It tells the browser to use styles.css."},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(["<h1>Quiz</h1>", "<p>Good luck!</p>"], "Quiz"),
   "files": css("h1 {", "  color: yellow;", "  background-color: navy;", "}", "/* p { color: red; } */"),
   "options": ["A yellow heading on navy, and a black paragraph", "A navy heading on yellow, and a red paragraph", "A yellow heading on navy, and a red paragraph", "A black heading and a black paragraph"], "answer": 0,
   "explain": "The h1 rule gives yellow text on a navy band. The p rule is inside a comment, so the paragraph stays black."},
  {"type": "quiz", "ask": "Why does this course put CSS in styles.css?",
   "options": ["One stylesheet can style every page of a website", "Inline styles do not work in browsers", "A style tag can only hold one rule", "CSS files make the HTML shorter to download"], "answer": 0,
   "explain": "A stylesheet is shared by every page that links to it, so one change restyles the whole website. Inline styles and style tags work, but they only style one tag or one page."},
  {"type": "fill", "ask": "Complete the rule for every p.",
   "code": L("[[p]] [[{]]", "  color[[:]] teal[[;]]", "[[}]]"),
   "extra": ["<p>", "(", "="],
   "explain": "The selector is p, the curly brackets hold the declaration, and the declaration is color, a colon, teal and a semicolon."},
  {"type": "fill", "ask": "Complete the comment and the background rule.",
   "code": L("[[/*]] Whole page [[*/]]", "[[body]] {", "  [[background-color]]: ivory;", "}"),
   "extra": ["<!--", "html", "color"],
   "explain": "A CSS comment is between /* and */. The body rule with background-color colours the whole page."},
  {"type": "code", "title": "Project: colour my page", "project": True,
   "html": "<p>Style the Fun Run page in styles.css. Make your page look like the Goal. Use these exact colours.</p><ol>"
           "<li>Start with a <strong>comment</strong> that says what the file is for.</li>"
           "<li><strong>body</strong>: background colour <code>honeydew</code>.</li>"
           "<li><strong>h1</strong>: text <code>white</code>, background colour <code>darkgreen</code> and <code>text-align: center</code>.</li>"
           "<li><strong>h2</strong> headings: text colour <code>darkgreen</code>.</li>"
           "<li><strong>p</strong> paragraphs: text colour <code>darkslategray</code>.</li></ol>"
           "<p>Tick off each item as you go. <strong>Extra challenge:</strong> add a second declaration to the p rule, such as <code>font-size: 20px;</code>.</p>",
   "starter": RUN,
   "files": css(""),
   "hint": "Write a comment, then four rules: body, h1, h2 and p. The h1 rule has three declarations. Check the Goal, then press Run and compare.",
   "checks": [comment_check(), rule("body", "background-color"), rule("h1", "color"), rule("h1", "background-color"),
              shows("h1", "text-align", "center", "The h1 is in the middle", "Add <code>text-align: center;</code> to the h1 rule."),
              rule("h2", "color"), rule("p", "color"),
              readable("h1", "The h1 is easy to read on its background"), readable("h2", "The h2 headings are easy to read"),
              readable("p", "The paragraphs are easy to read"), VALID],
   "solution": RUN,
   "solution_files": css("/* Fun Run page colours */", "body {", "  background-color: honeydew;", "}", "h1 {", "  color: white;", "  background-color: darkgreen;",
                         "  text-align: center;", "}", "h2 {", "  color: darkgreen;", "}", "p {", "  color: darkslategray;", "  font-size: 20px;", "}")},
 ]})

if __name__ == "__main__":
    for l in lessons:   # keep code lines to about 30 characters (phone width)
        for s in l["steps"]:
            for key in ("code", "starter", "solution"):
                for line in s.get(key) or []:
                    if len(line) > 30:
                        print("LONG", l["id"], key, repr(line))
            for key in ("files", "solution_files"):
                for line in (s.get(key) or {}).get(CSS, []):
                    if len(line) > 30:
                        print("LONG", l["id"], key, repr(line))
    json.dump({"lessons": lessons}, open(CC / "section-1.json", "w"), indent=1, ensure_ascii=False)
    open(CC / "section-1.json", "a").write("\n")
    print("lessons", len(lessons))
