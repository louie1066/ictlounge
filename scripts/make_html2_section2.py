"""Builds content/html-course-2/section-2.json (HTML Course 2, Section 2 CSS Style Rules). Run: python3 scripts/make_html2_section2.py
Diagrams come from scripts/make_html2_diagrams.py (section_2). Notes: scripts/make_html2_notes2.py reuses T, ALT, REM, C2 and L from here."""
import json
from pathlib import Path

C2 = Path(__file__).resolve().parent.parent / "content" / "html-course-2"
VALID = {"type": "valid", "label": "Has no mistakes for Check your code to point out",
         "fail": "Check your code found a problem. Read the yellow box under your code to fix it."}


def img(name, alt):
    return {"src": f"html-course-2/{name}.svg", "alt": alt, "width": 640, "height": 480}


def L(*lines):
    return list(lines)


def page(css, body, title="My page"):
    """A whole page with a style block in the head. css and body are lists of lines."""
    return (["<!DOCTYPE html>", "<html>", "  <head>", f"    <title>{title}</title>", "    <style>"] + ["      " + c if c else "" for c in css] +
            ["    </style>", "  </head>", "  <body>"] + ["    " + b if b else "" for b in body] + ["  </body>", "</html>"])


def rule(sel, prop, value=None, contains=None, label=None):
    """css_rule check: the selector has the property (and the value) in a style block."""
    shown = f"{sel} {{ {prop}: {value}; }}" if value else f"{prop} in the {sel} rule"
    c = {"type": "css_rule", "selector": sel, "prop": prop,
         "label": label or (f"Has the rule {shown}" if value else f"The {sel} rule sets {prop}"),
         "fail": f"Add <code>{prop}: {value or '...'};</code> to the <code>{sel}</code> rule in your style block."}
    if value is not None:
        c["value"] = value
    if contains is not None:
        c["contains"] = contains
    return c


def shows(sel, prop, value, label, fail):
    """computed check: the page really shows it, however it was styled."""
    return {"type": "computed", "selector": sel, "prop": prop, "is": value, "label": label, "fail": fail}


def comment_check():
    return {"type": "code_has", "pattern": "/\\*[\\s\\S]*?\\*/", "label": "Has a CSS comment", "fail": "Add a CSS comment between <code>/*</code> and <code>*/</code>."}


ALT = {
    "onerule": "Two ways to make ten headings blue. On the left, a style attribute on every h2 tag: ten styles to type, and ten edits to change the colour. On the right, one style rule, h2 with color blue, that styles all ten headings: one edit changes them all. The rule goes in one style block in the head.",
    "parts": "The parts of the style rule h1 { color: blue; }. The selector h1 says which tags to style. The curly brackets hold the declarations. The property color says what to change. The value blue is the new setting. The semicolon ends the declaration. A property and its value together make a declaration.",
    "group": "A group selector. The rule h1, h2, h3 with color navy styles an h1, an h2 and an h3, so all three headings turn navy with one rule. A comma between selectors means and.",
    "align": "Three boxes showing text-align. Left puts the text against the left edge, center puts it in the middle, and right puts it against the right edge. The text moves inside its box. The default is left.",
    "textstyle": "Ways to style letters. font-weight bold makes text thick, and font-weight normal makes it thin. font-style italic leans the letters. line-height sets the space between lines: line-height 1 packs the lines close together, and line-height 1.8 spreads them out, which is easier to read.",
    "background": "A picture behind an element. background-image with url and the picture's name puts the picture behind the element. A small picture repeats to fill the space by default. background-repeat no-repeat shows it once. background-size sets how big the picture is.",
    "liststyle": "Six samples of list-style-type. disc shows filled dots, circle shows hollow circles, square shows filled squares, decimal shows 1, 2, 3, lower-alpha shows a, b, c, and none shows no marker at all. Set it on the ul or ol, not on each li.",
    "comment": "CSS comments. A CSS comment starts with slash star and ends with star slash. The browser ignores everything between them, so a comment is a note for people, and it can also switch a rule off. Inside a style block use slash star comments, not HTML comments.",
}

T = {
    "CSS": {"word": "CSS", "say": "The language that styles a web page. The letters stand for Cascading Style Sheets.", "eg": "h1 { color: blue; }", "mark": "color: blue;"},
    "Style rule": {"word": "Style rule", "say": "One instruction that styles every tag of one kind at once.", "eg": "p { color: green; }", "mark": "p { color: green; }"},
    "style tag": {"word": "style tag", "say": "Holds your CSS rules. It goes in the head of the page.", "eg": "<style> ... </style>", "mark": "<style>"},
    "Selector": {"word": "Selector", "say": "The part before the curly brackets. It says which tags the rule styles.", "eg": "h1 { color: blue; }", "mark": "h1"},
    "Declaration": {"word": "Declaration", "say": "One property and its value, ending with a semicolon. A rule can have many.", "eg": "color: blue;", "mark": "color: blue;"},
    "Curly brackets": {"word": "Curly brackets", "say": "The signs <code>{ }</code> that hold all the declarations of a rule.", "eg": "h1 { color: blue; }", "mark": "{ color: blue; }"},
    "Group selector": {"word": "Group selector", "say": "Several selectors separated by commas, so they share one rule.", "eg": "h1, h2, h3 { color: navy; }", "mark": "h1, h2, h3"},
    "text-align": {"word": "text-align", "say": "Moves text to the left, the centre or the right of its box.", "eg": "text-align: center;", "mark": "center"},
    "font-weight": {"word": "font-weight", "say": "Makes text bold or normal.", "eg": "font-weight: bold;", "mark": "bold"},
    "font-style": {"word": "font-style", "say": "Makes text italic (leaning) or normal.", "eg": "font-style: italic;", "mark": "italic"},
    "line-height": {"word": "line-height", "say": "Sets the space between lines of text. A number such as 1.5 means one and a half times the text size.", "eg": "line-height: 1.5;", "mark": "1.5"},
    "background-image": {"word": "background-image", "say": "Puts a picture behind an element.", "eg": "background-image: url(\"star.svg\");", "mark": "url(\"star.svg\")"},
    "url()": {"word": "url()", "say": "Gives the address of a file inside a CSS rule. The name goes in quotes.", "eg": "url(\"star.svg\")", "mark": "\"star.svg\""},
    "background-repeat": {"word": "background-repeat", "say": "Chooses whether the background picture is copied to fill the space.", "eg": "background-repeat: no-repeat;", "mark": "no-repeat"},
    "background-size": {"word": "background-size", "say": "Sets how big the background picture is.", "eg": "background-size: 40px;", "mark": "40px"},
    "list-style-type": {"word": "list-style-type", "say": "Changes the bullet or number style of a list.", "eg": "list-style-type: square;", "mark": "square"},
    "CSS comment": {"word": "CSS comment", "say": "A note for people. The browser ignores it.", "eg": "/* Colours for headings */", "mark": "/* Colours for headings */"},
}

REM = {
    1: ["A style rule styles every tag of one kind. Change the rule once and the whole page changes.",
        "Put your rules between <code>&lt;style&gt;</code> and <code>&lt;/style&gt;</code> in the head.",
        "A style attribute still works, but it only styles that one tag."],
    2: ["A rule is a selector, then curly brackets with declarations inside.",
        "Every declaration is a property, a colon, a value and a semicolon.",
        "A missing semicolon or closing bracket can break the rules after it."],
    3: ["The selector for a tag is its name without the angle brackets: <code>p</code>, not <code>&lt;p&gt;</code>.",
        "Separate selectors with commas to give them one rule.",
        "Two rules for the same tag add up. If they clash, the one lower down wins."],
    4: ["Use <code>font-weight</code> for bold, <code>font-style</code> for italic and <code>text-align</code> to move text.",
        "<code>text-align</code> moves the text inside its box, not the box itself.",
        "<code>line-height: 1.5</code> makes lines one and a half times as tall as the text. It makes long text easier to read."],
    5: ["<code>background-color</code> fills the space. <code>background-image</code> puts a picture on top of it.",
        "A small picture repeats until it fills the space. <code>no-repeat</code> stops that.",
        "Choose a background that keeps the text easy to read."],
    6: ["<code>list-style-type</code> changes the bullet or number: <code>disc</code>, <code>circle</code>, <code>square</code>, <code>decimal</code>, <code>lower-alpha</code>, <code>upper-roman</code> or <code>none</code>.",
        "Set it on the <code>ul</code> or <code>ol</code>, not on each <code>li</code>."],
    7: ["A CSS comment starts with <code>/*</code> and ends with <code>*/</code>. It can cover many lines.",
        "The browser ignores comments. Use them to label parts of your rules, or to switch a rule off.",
        "HTML comments (<code>&lt;!-- --&gt;</code>) do not work inside a style block."],
    8: ["Rules go in one place, so one change fixes every tag.",
        "Move the styles out of the tags and into one style block, then check the page still looks the same."],
}

lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "why-style-rules", "title": "Why One Rule Beats Many",
 "summary": "See why a style rule in the head is better than a style on every tag, and write your first rule.",
 "steps": [
  {"type": "learn", "title": "Ten tags, ten styles",
   "html": "<p>In Course 1 you styled a tag with a <strong>style attribute</strong>, like <code>&lt;h2 style=\"color: blue\"&gt;</code>. That works. But imagine a page with ten h2 headings. You would type ten styles. To change the colour later, you would make ten edits.</p>"
           "<p><strong>CSS</strong> has a better way. You write the style once, in a <strong>style rule</strong>, and it styles every tag of that kind.</p><!--term-->"
           "<p>The rule goes in a <strong>style tag</strong> in the head of the page. Look at the rule <code>h2 { color: teal; }</code> in the example.</p><!--term-->"
           "<p>The letters CSS stand for <strong>Cascading Style Sheets</strong>.</p><!--term-->",
   "terms": [T["Style rule"], T["style tag"], T["CSS"]],
   "image": img("html2-css-one-rule", ALT["onerule"]),
   "code": page(["h2 { color: teal; }"], ["<h2>Cats</h2>", "<h2>Dogs</h2>", "<h2>Fish</h2>"], "Pets"),
   "after": "<ul><li>Try it. All three headings are teal, and the rule is only written once.</li><li>Change <code>teal</code> to <code>crimson</code> and press Run. One edit changes all three headings.</li><li>Add a fourth heading. It is styled too, and you did not change the rule.</li></ul>",
   "cheat": [{"code": "<style>\n  h2 { color: teal; }\n</style>", "say": "A style rule in a style tag. It styles every h2 on the page."}]},
  {"type": "quiz", "ask": "What is the main advantage of one style rule over a style on every tag?",
   "options": ["You change the rule once and every tag of that kind changes", "The page loads in half the time", "Tags with a rule cannot be broken", "You do not need to close the tags"], "answer": 0,
   "explain": "One rule styles every matching tag, so one edit changes them all. A style rule does not make a page faster or stop mistakes, and tags still need closing."},
  {"type": "learn", "title": "Where the rules go",
   "html": "<p>The style tag goes in the <code>&lt;head&gt;</code>, after the title. It starts with <code>&lt;style&gt;</code> and ends with <code>&lt;/style&gt;</code>.</p>"
           "<p>Inside it, write one rule for each kind of tag you want to style.</p>"
           "<p>A style attribute on a tag still works. It only styles that one tag, so use rules for most of your styling.</p>",
   "code": page(["h1 { color: darkblue; }", "p { color: green; }"], ["<h1>Pool Day</h1>", "<p>We swim every Friday.</p>", "<p>Bring a towel.</p>"], "Pool Day"),
   "after": "<ul><li>Try it. Both paragraphs are green, because one rule styles every p.</li><li>The rules are in the head, so the body only holds the content.</li><li>Add a third paragraph. It is green too.</li></ul>",
   "cheat": [{"code": "<head>\n  <title>My page</title>\n  <style>\n    p { color: green; }\n  </style>\n</head>", "say": "The style tag goes in the head."}],
   "remember": REM[1]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": L("<style>", "  p { color: red; }", "</style>", "<h1>Hello</h1>", "<p>One</p>", "<p>Two</p>", "<p>Three</p>"),
   "options": ["The three paragraphs are red and the heading is black", "Only the first paragraph is red", "Everything is red, including the heading", "Nothing is red, because the rule is not in the head"], "answer": 0,
   "explain": "The selector p styles every paragraph. The heading is an h1, so the rule does not touch it."},
  {"type": "fill", "ask": "Complete the style block so every paragraph is green.",
   "code": L("[[<style>]]", "  p [[{]]", "    color: green;", "  }", "[[</style>]]"),
   "extra": ["<css>", "(", "<script>"],
   "explain": "The style tag starts with <style> and ends with </style>. The rule opens with { after the selector p."},
  {"type": "code", "title": "Spot the bug: rules written as text",
   "html": "<p>This page should have a red heading, but the heading is black and the rule is printed on the page as text. The rule is not inside a style tag. Fix it.</p>",
   "starter": page([""], ["h1 { color: red; }", "<h1>Class Rules</h1>", "<p>Listen and learn.</p>"], "Class Rules"),
   "hint": "Move the rule into the head, between <style> and </style>. Then delete it from the body.",
   "checks": [rule("h1", "color", "red"),
              {"type": "code_lacks", "pattern": "<body>[\\s\\S]*h1 \\{", "label": "The rule is not left in the body", "fail": "Delete the rule from the body. It belongs in the style tag in the head."},
              VALID],
   "solution": page(["h1 { color: red; }"], ["<h1>Class Rules</h1>", "<p>Listen and learn.</p>"], "Class Rules")},
  {"type": "code", "title": "Your turn: one rule for three headings",
   "html": "<p>Each heading has its own style attribute. Change the page so it has <strong>no style attributes</strong>. Write one rule in the style block that makes all the h2 headings purple.</p>",
   "starter": page([""], ['<h2 style="color: purple">Cats</h2>', '<h2 style="color: purple">Dogs</h2>', '<h2 style="color: purple">Fish</h2>'], "Pets"),
   "hint": "Write h2 { color: purple; } between <style> and </style>. Then delete style=\"color: purple\" from every h2.",
   "checks": [rule("h2", "color", "purple"),
              {"type": "code_lacks", "pattern": "<h2[^>]*\\sstyle\\s*=", "label": "No h2 has a style attribute", "fail": "Delete the style attribute from every h2. The rule does the work now."},
              {"type": "count", "selector": "h2", "min": 3, "label": "Keeps all three headings", "fail": "Keep the three h2 headings: Cats, Dogs and Fish."},
              VALID],
   "solution": page(["h2 { color: purple; }"], ["<h2>Cats</h2>", "<h2>Dogs</h2>", "<h2>Fish</h2>"], "Pets")},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "parts-of-a-rule", "title": "The Parts of a Rule",
 "summary": "Name the selector, the curly brackets and the declarations of a rule, and write rules with more than one declaration.",
 "steps": [
  {"type": "learn", "title": "Selector, brackets and declarations",
   "html": "<p>Every rule has the same parts. Look at <code>h1 { color: blue; }</code>.</p>"
           "<p>The <strong>selector</strong> comes first. It says which tags the rule styles.</p><!--term-->"
           "<p>The <strong>curly brackets</strong> hold what the rule does.</p><!--term-->"
           "<p>Inside the brackets are <strong>declarations</strong>. A declaration is a property, a colon, a value and a semicolon. You met the property <code>color</code> and the value <code>blue</code> in Course 1.</p><!--term-->",
   "terms": [T["Selector"], T["Curly brackets"], T["Declaration"]],
   "image": img("html2-css-rule-parts", ALT["parts"]),
   "code": page(["p { color: green; font-size: 20px; }"], ["<p>Every paragraph gets both declarations.</p>", "<p>This one too.</p>"], "Parts"),
   "after": "<ul><li>Try it. The selector is <code>p</code>. The rule has two declarations: <code>color: green;</code> and <code>font-size: 20px;</code>.</li><li>Change <code>20px</code> to <code>30px</code> and press Run.</li><li>Each declaration ends with a semicolon.</li></ul>",
   "cheat": [{"code": "selector {\n  property: value;\n}", "say": "The parts of a rule."}]},
  {"type": "quiz", "ask": "In the rule h1 { color: blue; }, which part is the selector?",
   "options": ["h1", "color", "blue", "{ }"], "answer": 0,
   "explain": "The selector is the part before the curly brackets. It says which tags to style. color is the property and blue is the value."},
  {"type": "learn", "title": "Many declarations in one rule",
   "html": "<p>A rule can hold as many declarations as you like. Write one on each line and indent them with two spaces. The code is easier to read.</p>"
           "<p>Every declaration ends with a semicolon. The browser uses the semicolon to see where one declaration ends and the next one starts.</p>"
           "<p>The semicolon after the last declaration is not needed, but always write it. Then you cannot forget it when you add another line.</p>",
   "code": page(["h1 {", "  color: white;", "  background-color: purple;", "  font-family: Arial, sans-serif;", "}"], ["<h1>Chess Club</h1>"], "Chess Club"),
   "after": "<ul><li>Try it. The heading has white text on a purple background.</li><li>The three declarations sit on their own lines inside the curly brackets.</li><li>Add <code>font-size: 50px;</code> as a fourth line and press Run.</li></ul>",
   "cheat": [{"code": "h1 {\n  color: white;\n  background-color: purple;\n}", "say": "Many declarations in one rule, one on each line."}],
   "remember": REM[2]},
  {"type": "quiz", "predict": True, "ask": "Predict what this heading looks like. Choose your answer, then run it to check.",
   "code": L("<style>", "  h1 {", "    color: yellow;", "    background-color: black;", "  }", "</style>", "<h1>Night Mode</h1>"),
   "options": ["Yellow text on a black background", "Black text on a yellow background", "Yellow text on a white background", "Plain black text on white"], "answer": 0,
   "explain": "color sets the text colour, so the text is yellow. background-color sets the space behind it, so that is black."},
  {"type": "fill", "ask": "Complete the rule so every h2 is orange.",
   "code": L("h2 [[{]]", "  [[color]][[:]] orange[[;]]", "[[}]]"),
   "extra": ["(", "colour", "="],
   "explain": "The curly brackets open and close the rule. The declaration is the property color, a colon, the value orange and a semicolon."},
  {"type": "code", "title": "Spot the bug: a missing semicolon",
   "html": "<p>The paragraph should be green and 22px, but the browser cannot read this rule. Check your code points to the mistake. Fix it.</p>",
   "starter": page(["p {", "  color: green", "  font-size: 22px;", "}"], ["<p>Hello from the school garden.</p>"], "Garden"),
   "hint": "The first declaration needs a semicolon after green.",
   "checks": [rule("p", "color", "green"), rule("p", "font-size", "22px"), VALID],
   "solution": page(["p {", "  color: green;", "  font-size: 22px;", "}"], ["<p>Hello from the school garden.</p>"], "Garden")},
  {"type": "code", "title": "Your turn: style a notice",
   "html": "<p>Write two rules in the style block:</p><ul><li>A rule for <strong>h1</strong> with a text colour <strong>and</strong> a background colour.</li><li>A rule for <strong>p</strong> that sets a font size in px.</li></ul>",
   "starter": page([""], ["<h1>Library Notice</h1>", "<p>The library closes at four o'clock today.</p>"], "Notice"),
   "hint": "Write h1 { color: ...; background-color: ...; } and then p { font-size: ...px; }. Choose your own colours and size.",
   "checks": [rule("h1", "color"), rule("h1", "background-color"), rule("p", "font-size"),
              {"type": "computed", "selector": "h1", "prop": "color", "contrast": 3, "label": "The heading text is easy to read on its background", "fail": "The heading text and its background are too alike. Choose colours that stand out from each other."},
              VALID],
   "solution": page(["h1 {", "  color: white;", "  background-color: darkgreen;", "}", "p {", "  font-size: 20px;", "}"], ["<h1>Library Notice</h1>", "<p>The library closes at four o'clock today.</p>"], "Notice")},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "styling-tags", "title": "Styling Headings, Paragraphs and Lists",
 "summary": "Write rules for h1, h2, p and li, give several tags one rule with a group selector, and see what happens when two rules clash.",
 "steps": [
  {"type": "learn", "title": "A rule for each tag",
   "html": "<p>The selector for a tag is its name <strong>without</strong> the angle brackets. To style paragraphs, write <code>p</code>, not <code>&lt;p&gt;</code>.</p>"
           "<p>You can write a rule for any tag you know: h1 to h6, p, li and more. Each rule only styles its own tag.</p>",
   "code": page(["h1 { color: darkred; }", "h2 { color: teal; }", "p { font-size: 18px; }", "li { color: navy; }"],
                ["<h1>Our Garden</h1>", "<h2>Vegetables</h2>", "<p>We grow food at school.</p>", "<ul>", "  <li>Carrots</li>", "  <li>Beans</li>", "</ul>"], "Garden"),
   "after": "<ul><li>Try it. Each kind of tag has its own colour or size.</li><li>The rule <code>li</code> styles every list item, in every list on the page.</li><li>Add a rule of your own for <code>h2</code> with <code>font-size: 30px;</code> and press Run.</li></ul>",
   "cheat": [{"code": "h1 { color: darkred; }\np { font-size: 18px; }\nli { color: navy; }", "say": "A selector is the tag name without < >."}]},
  {"type": "quiz", "ask": "Which selector styles every paragraph?",
   "options": ["p", "<p>", "paragraph", "p()"], "answer": 0,
   "explain": "The selector is the tag name without the angle brackets. <p> is the tag, and paragraph and p() are not selectors."},
  {"type": "learn", "title": "One rule for several tags",
   "html": "<p>Say you want h1, h2 and h3 to share a colour. You could write three rules, but there is a shorter way.</p>"
           "<p>Write the selectors one after another with a <strong>comma</strong> between them. This is a <strong>group selector</strong>. The commas mean \"and\".</p><!--term-->",
   "terms": [T["Group selector"]],
   "image": img("html2-css-group", ALT["group"]),
   "code": page(["h1, h2, h3 {", "  color: navy;", "  font-family: Georgia, serif;", "}"], ["<h1>Planets</h1>", "<h2>Mars</h2>", "<h3>Moons</h3>", "<p>The paragraph is not in the group.</p>"], "Planets"),
   "after": "<ul><li>Try it. The three headings share one colour and font. The paragraph does not.</li><li>Add <code>p</code> to the group, like <code>h1, h2, h3, p</code>, and press Run.</li><li>Do not put a comma after the last selector.</li></ul>",
   "cheat": [{"code": "h1, h2, h3 {\n  color: navy;\n}", "say": "A group selector. The commas mean and."}]},
  {"type": "learn", "title": "Two rules for the same tag",
   "html": "<p>You can write two rules for the same tag. The browser uses both.</p>"
           "<p>If the two rules set <strong>different</strong> properties, they add up.</p>"
           "<p>If they set the <strong>same</strong> property, the rule lower down wins.</p>",
   "code": page(["p { color: green; font-size: 24px; }", "p { color: crimson; }"], ["<p>I am crimson and 24px.</p>"], "Two rules"),
   "after": "<ul><li>Try it. The text is crimson, because the second rule is lower down and sets the same property.</li><li>The text is also 24px. The second rule does not set a size, so the first rule's size stays.</li><li>Swap the two colour lines and press Run. The colour changes.</li></ul>",
   "cheat": [{"code": "p { color: green; }\np { color: crimson; }", "say": "Same property twice: the lower rule wins. Here the text is crimson."}],
   "remember": REM[3]},
  {"type": "quiz", "predict": True, "ask": "Predict the colour of the paragraph. Choose your answer, then run it to check.",
   "code": L("<style>", "  p { color: green; }", "  p { color: blue; }", "</style>", "<p>What colour am I?</p>"),
   "options": ["Blue", "Green", "A mix of green and blue", "Black, because the rules clash"], "answer": 0,
   "explain": "Both rules set the colour of p. When two rules set the same property, the one lower down wins, so the text is blue."},
  {"type": "fill", "ask": "Give h1 and h2 one rule, so both are purple.",
   "code": L("h1[[,]] [[h2]] {", "  color: purple;", "}"),
   "extra": [";", ".", "+"],
   "explain": "A comma between two selectors makes a group selector. The rule then styles both tags."},
  {"type": "code", "title": "Spot the bug: a space instead of a comma",
   "html": "<p>Both headings should be teal, but neither is. In CSS, a space between two selectors does not mean \"and\". Fix the rule.</p>",
   "starter": page(["h1 h2 {", "  color: teal;", "}"], ["<h1>Oceans</h1>", "<h2>The Pacific</h2>"], "Oceans"),
   "hint": "Put a comma between h1 and h2: h1, h2 { ... }",
   "checks": [rule("h1", "color", "teal"), rule("h2", "color", "teal"), VALID],
   "solution": page(["h1, h2 {", "  color: teal;", "}"], ["<h1>Oceans</h1>", "<h2>The Pacific</h2>"], "Oceans")},
  {"type": "code", "title": "Your turn: style a recipe page",
   "html": "<p>Write the rules for this page in the style block:</p><ul><li>One rule with a <strong>group selector</strong> that gives h1 and h2 the same colour.</li><li>A rule that sets a colour for <strong>p</strong>.</li><li>A rule that sets a font size in px for <strong>li</strong>.</li></ul>",
   "starter": page([""], ["<h1>Pancakes</h1>", "<p>A quick breakfast for four people.</p>", "<h2>You need</h2>", "<ul>", "  <li>Flour</li>", "  <li>Eggs</li>", "  <li>Milk</li>", "</ul>"], "Pancakes"),
   "hint": "Write h1, h2 { color: ...; } then p { color: ...; } then li { font-size: ...px; }.",
   "checks": [{"type": "code_has", "pattern": "h1\\s*,\\s*h2|h2\\s*,\\s*h1", "label": "h1 and h2 share one rule (a group selector)", "fail": "Write <code>h1, h2 {</code> so that one rule styles both headings."},
              rule("h1", "color"), rule("h2", "color"), rule("p", "color"), rule("li", "font-size"), VALID],
   "solution": page(["h1, h2 {", "  color: brown;", "}", "p {", "  color: #333333;", "}", "li {", "  font-size: 20px;", "}"],
                    ["<h1>Pancakes</h1>", "<p>A quick breakfast for four people.</p>", "<h2>You need</h2>", "<ul>", "  <li>Flour</li>", "  <li>Eggs</li>", "  <li>Milk</li>", "</ul>"], "Pancakes")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "font-and-text", "title": "Font and Text Properties",
 "summary": "Use rules to set fonts, make text bold or italic, move it left, centre or right, and space out the lines.",
 "steps": [
  {"type": "learn", "title": "Fonts in a rule",
   "html": "<p>You already know <code>font-family</code>, <code>font-size</code> and <code>color</code> from Course 1. They work the same way inside a rule. The only change is that they are now declarations with a semicolon at the end.</p>"
           "<p>Write more than one font in <code>font-family</code>. If the first is missing, the browser tries the next one. End with <code>serif</code>, <code>sans-serif</code> or <code>monospace</code> as a back-up.</p>",
   "code": page(["h1 {", "  font-family: Georgia, serif;", "  font-size: 40px;", "  color: darkslateblue;", "}", "p {", "  font-family: Arial, sans-serif;", "  font-size: 18px;", "}"],
                ["<h1>The Lighthouse</h1>", "<p>A tall white tower stands on the rocks.</p>"], "Lighthouse"),
   "after": "<ul><li>Try it. The heading uses a serif font and the paragraph a sans-serif font.</li><li>Change <code>Georgia, serif</code> to <code>'Courier New', monospace</code> and press Run.</li><li>A font name with spaces goes in single quotes.</li></ul>",
   "cheat": [{"code": "h1 {\n  font-family: Georgia, serif;\n  font-size: 40px;\n  color: navy;\n}", "say": "Font properties inside a rule."}]},
  {"type": "quiz", "ask": "Which property chooses the font?",
   "options": ["font-family", "font-style", "font-weight", "text-align"], "answer": 0,
   "explain": "font-family names the font. font-style makes text italic, font-weight makes it bold, and text-align moves it."},
  {"type": "learn", "title": "Bold, italic and alignment",
   "html": "<p><strong>font-weight</strong> makes text bold or normal. Headings are already bold. A paragraph is not.</p><!--term-->"
           "<p><strong>font-style</strong> makes text italic, which means it leans to the right.</p><!--term-->"
           "<p><strong>text-align</strong> moves text to the <code>left</code>, the <code>center</code> or the <code>right</code> of its box. The default is left.</p><!--term-->",
   "terms": [T["font-weight"], T["font-style"], T["text-align"]],
   "image": img("html2-css-text-align", ALT["align"]),
   "code": page(["h1 { text-align: center; }", "p { font-weight: bold; }", "h2 { font-style: italic; text-align: right; }"],
                ["<h1>Wise Words</h1>", "<p>Read every day.</p>", "<h2>Practice makes progress.</h2>"], "Wise Words"),
   "after": "<ul><li>Try it. The first heading is in the middle, the paragraph is bold, and the second heading is italic and on the right.</li><li>Change <code>bold</code> to <code>normal</code> and press Run.</li><li>Use the American spelling <code>center</code>. <code>centre</code> does not work in code.</li></ul>",
   "cheat": [{"code": "p { font-weight: bold; }\np { font-style: italic; }\np { text-align: center; }", "say": "Bold, italic and alignment."}]},
  {"type": "quiz", "ask": "True or false? <code>text-align: center</code> moves the whole paragraph box to the middle of the page.",
   "options": ["True", "False"], "answer": 1,
   "explain": "text-align moves the text inside its box. The box itself stays where it is. You will move boxes in Section 4."},
  {"type": "learn", "title": "Space between lines",
   "html": "<p><strong>line-height</strong> sets the space between lines. A plain number such as <code>1.5</code> means one and a half times the size of the text. Do not add a unit.</p><!--term-->"
           "<p>Lines that are packed tightly are hard to read. A <code>line-height</code> from 1.4 to 1.8 is easy on the eyes.</p>",
   "terms": [T["line-height"]],
   "image": img("html2-css-text-style", ALT["textstyle"]),
   "code": page(["p {", "  font-size: 18px;", "  line-height: 1.8;", "}"], ["<p>Long texts are easier to read when the lines have room to breathe. Try changing the number below and watch the gaps between these lines change.</p>"], "Spacing"),
   "after": "<ul><li>Try it. The lines have room to breathe.</li><li>Change <code>1.8</code> to <code>1</code> and press Run. The lines are packed together.</li><li>Then try <code>3</code>. Too much space is hard to read too.</li></ul>",
   "cheat": [{"code": "p { line-height: 1.5; }", "say": "Space between lines. A number with no unit."}],
   "remember": REM[4]},
  {"type": "quiz", "predict": True, "ask": "Predict how the paragraph looks. Choose your answer, then run it to check.",
   "code": L("<style>", "  p {", "    font-style: italic;", "    font-weight: bold;", "    text-align: right;", "  }", "</style>", "<p>Look at me</p>"),
   "options": ["Bold, leaning text on the right", "Thin, straight text on the right", "Bold, leaning text on the left", "Bold, straight text in the middle"], "answer": 0,
   "explain": "font-style: italic leans the text, font-weight: bold makes it thick, and text-align: right moves it to the right of its box."},
  {"type": "fill", "ask": "Complete the rule: centred, bold text with a line height of 1.5.",
   "code": L("p {", "  [[text-align]]: center;", "  font-[[weight]]: bold;", "  line-[[height]]: 1.5;", "}"),
   "extra": ["align", "bold", "spacing"],
   "explain": "text-align centres the text, font-weight makes it bold, and line-height sets the space between lines."},
  {"type": "code", "title": "Spot the bug: bold is not a style",
   "html": "<p>The paragraph should be bold and centred. It is centred, but not bold. <code>font-style</code> only understands <code>italic</code> and <code>normal</code>. Fix the rule.</p>",
   "starter": page(["p {", "  font-style: bold;", "  text-align: center;", "}"], ["<p>Welcome to the show!</p>"], "Show"),
   "hint": "Bold belongs to font-weight. Change font-style: bold; to font-weight: bold;",
   "checks": [shows("p", "font-weight", "bold", "The paragraph is bold", "The paragraph is not bold yet. Use <code>font-weight: bold;</code>."),
              shows("p", "text-align", "center", "The paragraph is centred", "Keep <code>text-align: center;</code> in the rule."), VALID],
   "solution": page(["p {", "  font-weight: bold;", "  text-align: center;", "}"], ["<p>Welcome to the show!</p>"], "Show")},
  {"type": "code", "title": "Your turn: a poem card",
   "html": "<p>Style the poem card in the style block:</p><ul><li>Centre the <strong>h1</strong>.</li><li>Give the <strong>h1</strong> a font family.</li><li>Make the <strong>p</strong> italic.</li><li>Give the <strong>p</strong> a line-height.</li></ul>",
   "starter": page([""], ["<h1>Rain</h1>", "<p>Soft drops tap the glass,<br>the street is shining grey,<br>and I stay warm inside.</p>"], "Rain"),
   "hint": "Write h1 { text-align: center; font-family: Georgia, serif; } and p { font-style: italic; line-height: 1.6; }.",
   "checks": [shows("h1", "text-align", "center", "The heading is centred", "Add <code>text-align: center;</code> to the h1 rule."),
              rule("h1", "font-family"),
              shows("p", "font-style", "italic", "The paragraph is italic", "Add <code>font-style: italic;</code> to the p rule."),
              rule("p", "line-height"), VALID],
   "solution": page(["h1 {", "  text-align: center;", "  font-family: Georgia, serif;", "}", "p {", "  font-style: italic;", "  line-height: 1.6;", "}"],
                    ["<h1>Rain</h1>", "<p>Soft drops tap the glass,<br>the street is shining grey,<br>and I stay warm inside.</p>"], "Rain")},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "backgrounds", "title": "Backgrounds",
 "summary": "Set a background colour in a rule, put a picture behind a page, and control how it repeats and how big it is.",
 "steps": [
  {"type": "learn", "title": "A background colour in a rule",
   "html": "<p>You used <code>background-color</code> in Course 1. In a rule it works the same way. Put it in the rule for <code>body</code> and it colours the whole page.</p>"
           "<p>When you change a background, check the text. Dark text on a dark background is hard to read, so change the text colour too.</p>",
   "code": page(["body {", "  background-color: lightyellow;", "}", "h1 {", "  color: darkred;", "}"], ["<h1>Sunny Day</h1>", "<p>The sun is shining.</p>"], "Sunny Day"),
   "after": "<ul><li>Try it. The whole page is light yellow.</li><li>Change <code>lightyellow</code> to <code>navy</code> and press Run. The paragraph is hard to read.</li><li>Add <code>color: white;</code> to the body rule, and it is easy to read again.</li></ul>",
   "cheat": [{"code": "body {\n  background-color: lightyellow;\n}", "say": "A background colour for the whole page."}]},
  {"type": "learn", "title": "A background picture",
   "html": "<p>Use <strong>background-image</strong> to put a picture behind an element.</p><!--term-->"
           "<p>Its value is <strong>url()</strong> with the name of the picture file in quotes inside the brackets.</p><!--term-->"
           "<p>In this editor, <code>star.svg</code> is a small star picture you can use.</p>",
   "terms": [T["background-image"], T["url()"]],
   "code": page(["body {", '  background-image: url("star.svg");', "}"], ["<h1>Stars</h1>", "<p>The star picture fills the page.</p>"], "Stars"),
   "after": "<ul><li>Try it. The star is copied again and again until the page is full. The star picture is big, so only a few fit.</li><li>The file name goes in quotes inside <code>url( )</code>.</li><li>If the picture does not appear, check the spelling of the file name.</li></ul>",
   "cheat": [{"code": 'body {\n  background-image: url("star.svg");\n}', "say": "A picture behind the page."}]},
  {"type": "quiz", "ask": "What does <code>url(\"star.svg\")</code> do in a rule?",
   "options": ["It tells the browser where the picture file is", "It makes a link to another page", "It draws a star", "It sets the colour of the star"], "answer": 0,
   "explain": "url() gives the name or address of a file. The browser finds the file and uses it, here as a background picture."},
  {"type": "learn", "title": "Repeat and size",
   "html": "<p>A background picture is copied again and again until the space is full. <strong>background-repeat</strong> controls that. The value <code>no-repeat</code> shows the picture once.</p><!--term-->"
           "<p><strong>background-size</strong> sets how big the picture is. A size such as <code>60px</code> makes the picture 60 pixels wide.</p><!--term-->",
   "terms": [T["background-repeat"], T["background-size"]],
   "image": img("html2-css-background", ALT["background"]),
   "code": page(["body {", "  background-color: lightyellow;", '  background-image: url("star.svg");', "  background-repeat: no-repeat;", "  background-size: 80px;", "}"], ["<h1>One Star</h1>", "<p>The star appears once, in the top left corner.</p>"], "One Star"),
   "after": "<ul><li>Try it. One small star sits in the top left corner, on top of the yellow.</li><li>Delete the <code>background-repeat</code> line and press Run. The star is copied again.</li><li>Change <code>80px</code> to <code>30px</code> to make the stars smaller.</li></ul>",
   "cheat": [{"code": "body {\n  background-repeat: no-repeat;\n  background-size: 80px;\n}", "say": "Show the picture once, at 80 pixels wide."}],
   "remember": REM[5]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": L("<style>", "  body {", '    background-image: url("star.svg");', "    background-repeat: no-repeat;", "    background-size: 60px;", "  }", "</style>", "<h1>Hello</h1>"),
   "options": ["One small star in the top left corner", "Small stars all over the page", "One big star in the middle", "No star, because the size is too small"], "answer": 0,
   "explain": "no-repeat means the picture is shown once, and it starts in the top left corner. background-size makes it 60 pixels wide."},
  {"type": "fill", "ask": "Complete the rule: a star picture, shown once, 50 pixels wide.",
   "code": L("body {", '  background-image: [[url]]("star.svg");', "  background-[[repeat]]: no-repeat;", "  background-[[size]]: 50px;", "}"),
   "extra": ["picture", "src", "scale"],
   "explain": "url() gives the picture file. background-repeat decides if it repeats, and background-size sets how big it is."},
  {"type": "code", "title": "Spot the bug: no url()",
   "html": "<p>The star should be behind the page, but nothing shows. The value of <code>background-image</code> is only a name in quotes. A picture file needs <code>url( )</code> around its name. Fix it.</p>",
   "starter": page(["body {", '  background-image: "star.svg";', "  background-size: 70px;", "}"], ["<h1>Missing Star</h1>"], "Missing Star"),
   "hint": "A picture name needs url( ) around it: url(\"star.svg\")",
   "checks": [rule("body", "background-image", contains="url("), rule("body", "background-image", contains="star.svg", label="The picture is star.svg"), VALID],
   "solution": page(["body {", '  background-image: url("star.svg");', "  background-size: 70px;", "}"], ["<h1>Missing Star</h1>"], "Missing Star")},
  {"type": "code", "title": "Your turn: a night sky page",
   "html": "<p>The page has a dark blue background. Make it a night sky:</p><ul><li>Add the star picture as a background image on the <strong>body</strong>.</li><li>Make the stars <strong>50px</strong> wide or smaller with <strong>background-size</strong>.</li><li>Change the text colour of the <strong>h1</strong> and the <strong>p</strong> so they are easy to read on dark blue.</li></ul>",
   "starter": page(["body {", "  background-color: midnightblue;", "}"], ["<h1>Night Sky</h1>", "<p>Look up. The sky is full of stars.</p>"], "Night Sky"),
   "hint": "Add background-image: url(\"star.svg\"); and background-size: 40px; to body. Then write h1 { color: white; } and p { color: white; }.",
   "checks": [rule("body", "background-image", contains="star.svg", label="The body has the star picture"),
              {"type": "computed", "selector": "body", "prop": "background-size", "min": 1, "max": 50, "label": "The stars are 50px wide or smaller", "fail": "Add <code>background-size: 40px;</code> to the body rule. The size must be 50px or smaller."},
              {"type": "computed", "selector": "h1", "prop": "color", "contrast": 4.5, "label": "The h1 text is easy to read on the background", "fail": "The h1 text is too dark. Give it a light colour, such as white."},
              {"type": "computed", "selector": "p", "prop": "color", "contrast": 4.5, "label": "The p text is easy to read on the background", "fail": "The paragraph text is too dark. Give it a light colour, such as white."},
              VALID],
   "solution": page(["body {", "  background-color: midnightblue;", '  background-image: url("star.svg");', "  background-size: 40px;", "}", "h1, p {", "  color: white;", "}"], ["<h1>Night Sky</h1>", "<p>Look up. The sky is full of stars.</p>"], "Night Sky")},
 ]})

# ---------- Lesson 6 ----------
lessons.append({"id": "styling-lists", "title": "Styling Lists",
 "summary": "Change the bullets and numbers of lists with list-style-type, and take them away.",
 "steps": [
  {"type": "learn", "title": "Change the bullets",
   "html": "<p>Lists show a dot or a number in front of every item. <strong>list-style-type</strong> changes it.</p><!--term-->"
           "<p>For a bulleted list use <code>disc</code> (the default), <code>circle</code> or <code>square</code>.</p>"
           "<p>For a numbered list use <code>decimal</code> (the default), <code>lower-alpha</code> (a, b, c) or <code>upper-roman</code> (I, II, III).</p>"
           "<p>The value <code>none</code> takes the markers away.</p>",
   "terms": [T["list-style-type"]],
   "image": img("html2-css-list-style", ALT["liststyle"]),
   "code": page(["ul { list-style-type: square; }", "ol { list-style-type: upper-roman; }"],
                ["<h2>Fruit</h2>", "<ul>", "  <li>Apple</li>", "  <li>Pear</li>", "</ul>", "<h2>Steps</h2>", "<ol>", "  <li>Wash</li>", "  <li>Slice</li>", "  <li>Eat</li>", "</ol>"], "Lists"),
   "after": "<ul><li>Try it. The bulleted list has squares, and the numbered list has Roman numbers.</li><li>Change <code>square</code> to <code>circle</code> and press Run.</li><li>Change <code>upper-roman</code> to <code>lower-alpha</code>. The numbers become letters.</li></ul>",
   "cheat": [{"code": "ul { list-style-type: square; }\nol { list-style-type: lower-alpha; }\nul { list-style-type: none; }", "say": "Change or remove the bullets and numbers."}]},
  {"type": "quiz", "ask": "Which value takes the bullets away from a list?",
   "options": ["none", "empty", "hidden", "off"], "answer": 0,
   "explain": "list-style-type: none; removes the bullets or numbers. Menus often use it. empty, hidden and off are not values of list-style-type."},
  {"type": "learn", "title": "Set it on the list",
   "html": "<p>Write the rule for the <code>ul</code> or the <code>ol</code>, not for every <code>li</code>. The items copy the style from their list.</p>"
           "<p>You can write more rules for the items, too. Here <code>li</code> sets a colour, and <code>ul</code> sets the bullet.</p>",
   "code": page(["ul {", "  list-style-type: none;", "}", "li {", "  color: darkgreen;", "  font-size: 20px;", "}"], ["<h2>Pages</h2>", "<ul>", "  <li>Home</li>", "  <li>About</li>", "  <li>Contact</li>", "</ul>"], "Menu"),
   "after": "<ul><li>Try it. The list has no bullets, but the items are still green and 20px.</li><li>Change <code>none</code> to <code>circle</code> and press Run.</li></ul>",
   "cheat": [{"code": "ul {\n  list-style-type: none;\n}", "say": "Write it on the list, not on each item."}],
   "remember": REM[6]},
  {"type": "quiz", "predict": True, "ask": "Predict the markers of this list. Choose your answer, then run it to check.",
   "code": L("<style>", "  ol { list-style-type: lower-alpha; }", "</style>", "<ol>", "  <li>Red</li>", "  <li>Green</li>", "  <li>Blue</li>", "</ol>"),
   "options": ["a, b, c", "1, 2, 3", "I, II, III", "Dots"], "answer": 0,
   "explain": "lower-alpha means small letters of the alphabet, so the items are marked a, b and c."},
  {"type": "fill", "ask": "Complete the rules: no markers on the bulleted list, and small letters on the numbered list.",
   "code": L("[[ul]] {", "  list-style-type: [[none]];", "}", "ol {", "  list-style-type: [[lower-alpha]];", "}"),
   "extra": ["li", "bullet", "circle"],
   "explain": "The rule goes on the list, ul or ol. The value none removes the markers, and lower-alpha gives the letters a, b, c."},
  {"type": "code", "title": "Spot the bug: not a CSS property",
   "html": "<p>The bullets should be squares, but they are still round. Check your code points to the problem. Fix the rule.</p>",
   "starter": page(["ul {", "  list-type: square;", "}"], ["<ul>", "  <li>Pens</li>", "  <li>Rulers</li>", "  <li>Glue</li>", "</ul>"], "Pencil case"),
   "hint": "The property is list-style-type, not list-type.",
   "checks": [rule("ul", "list-style-type", "square"),
              shows("ul > li", "list-style-type", "square", "The items show square bullets", "The items do not show squares yet. Use <code>list-style-type: square;</code>."), VALID],
   "solution": page(["ul {", "  list-style-type: square;", "}"], ["<ul>", "  <li>Pens</li>", "  <li>Rulers</li>", "  <li>Glue</li>", "</ul>"], "Pencil case")},
  {"type": "code", "title": "Your turn: a menu and steps",
   "html": "<p>Write two rules in the style block:</p><ul><li>The <strong>ul</strong> shows no bullets.</li><li>The <strong>ol</strong> is numbered with small letters (a, b, c).</li></ul>",
   "starter": page([""], ["<h2>Menu</h2>", "<ul>", "  <li>Home</li>", "  <li>Games</li>", "  <li>Contact</li>", "</ul>", "<h2>How to join</h2>", "<ol>", "  <li>Pick a username</li>", "  <li>Choose a password</li>", "  <li>Press Join</li>", "</ol>"], "Club"),
   "hint": "Write ul { list-style-type: none; } and ol { list-style-type: lower-alpha; }.",
   "checks": [rule("ul", "list-style-type", "none"), rule("ol", "list-style-type", "lower-alpha"),
              shows("ol > li", "list-style-type", "lower-alpha", "The steps are marked a, b, c", "The numbered steps do not show letters yet."), VALID],
   "solution": page(["ul {", "  list-style-type: none;", "}", "ol {", "  list-style-type: lower-alpha;", "}"],
                    ["<h2>Menu</h2>", "<ul>", "  <li>Home</li>", "  <li>Games</li>", "  <li>Contact</li>", "</ul>", "<h2>How to join</h2>", "<ol>", "  <li>Pick a username</li>", "  <li>Choose a password</li>", "  <li>Press Join</li>", "</ol>"], "Club")},
 ]})

# ---------- Lesson 7 ----------
lessons.append({"id": "css-comments", "title": "CSS Comments",
 "summary": "Add notes to your CSS with comments, and use them to switch a rule off while you test.",
 "steps": [
  {"type": "learn", "title": "Notes in your style block",
   "html": "<p>In Course 1 you wrote HTML comments. CSS has comments too, but they look different.</p>"
           "<p>A <strong>CSS comment</strong> starts with <code>/*</code> and ends with <code>*/</code>. The browser ignores everything between them.</p><!--term-->"
           "<p>Use comments to label parts of a long style block, so you and other people can find things fast.</p>",
   "terms": [T["CSS comment"]],
   "image": img("html2-css-comment", ALT["comment"]),
   "code": page(["/* Colours for headings */", "h1 { color: navy; }", "h2 { color: teal; }", "", "/* Text */", "p { font-size: 18px; }"], ["<h1>My Notes</h1>", "<h2>Today</h2>", "<p>I learned about comments.</p>"], "Notes"),
   "after": "<ul><li>Try it. The comments do not change the page.</li><li>A comment can sit on its own line or after a declaration.</li><li>Write a comment of your own above the p rule and press Run.</li></ul>",
   "cheat": [{"code": "/* This is a CSS comment */", "say": "A note for people. The browser ignores it."}]},
  {"type": "quiz", "ask": "Which line is a CSS comment?",
   "options": ["/* Heading colours */", "<!-- Heading colours -->", "// Heading colours", "# Heading colours"], "answer": 0,
   "explain": "A CSS comment starts with /* and ends with */. The second one is an HTML comment, and // and # are comments in other languages."},
  {"type": "learn", "title": "Switch a rule off",
   "html": "<p>A comment can hold code, too. The browser skips it, so the rule does nothing. This is called <strong>commenting out</strong>.</p>"
           "<p>It helps when you test. Comment out a rule to see how the page looks without it. Take the comment away and the rule works again.</p>"
           "<p>A comment can cover several lines. It ends at the first <code>*/</code>.</p>",
   "code": page(["h1 { color: navy; }", "/*", "p { color: red; }", "*/"], ["<h1>Testing</h1>", "<p>This paragraph is not red, because its rule is in a comment.</p>"], "Testing"),
   "after": "<ul><li>Try it. The paragraph is black, because the rule that makes it red is commented out.</li><li>Delete the <code>/*</code> and <code>*/</code> lines and press Run. The paragraph turns red.</li><li>Do not use <code>&lt;!-- --&gt;</code> here. It is for HTML, not for CSS.</li></ul>",
   "cheat": [{"code": "/*\np { color: red; }\n*/", "say": "Comment out a rule to switch it off."}],
   "remember": REM[7]},
  {"type": "quiz", "predict": True, "ask": "Predict what the page shows. Choose your answer, then run it to check.",
   "code": L("<style>", "  h1 { color: blue; }", "  /* p { color: red; } */", "</style>", "<h1>Title</h1>", "<p>Text</p>"),
   "options": ["A blue heading and a black paragraph", "A blue heading and a red paragraph", "A black heading and a red paragraph", "Nothing, because the style block has a comment"], "answer": 0,
   "explain": "The rule for p is inside a comment, so the browser ignores it. The paragraph stays black."},
  {"type": "fill", "ask": "Complete the comment that labels the rule.",
   "code": L("[[/*]] The colour of all headings [[*/]]", "h1 { color: navy; }"),
   "extra": ["<!--", "//", "-->"],
   "explain": "A CSS comment is between /* and */."},
  {"type": "code", "title": "Spot the bug: a comment that never ends",
   "html": "<p>The heading should be navy, but the browser ignores the rule. Check your code points to the mistake. Fix it.</p>",
   "starter": page(["/* Heading colour", "h1 { color: navy; }"], ["<h1>Library</h1>"], "Library"),
   "hint": "End the comment with */ on its own line, before the h1 rule, or at the end of the first line.",
   "checks": [rule("h1", "color", "navy"), VALID],
   "solution": page(["/* Heading colour */", "h1 { color: navy; }"], ["<h1>Library</h1>"], "Library")},
  {"type": "code", "title": "Your turn: label and test",
   "html": "<p>Do two things in the style block:</p><ul><li>Add a <strong>CSS comment</strong> above the h1 rule that says what the rule does.</li><li>Comment out the <strong>p rule</strong>, so the paragraph is black again.</li></ul>",
   "starter": page(["h1 { color: darkgreen; }", "p { color: red; }"], ["<h1>Garden Club</h1>", "<p>We meet every Tuesday.</p>"], "Garden Club"),
   "hint": "Put /* ... */ around the p rule: /* p { color: red; } */. Write another comment above h1, such as /* Heading colour */.",
   "checks": [comment_check(), rule("h1", "color"),
              shows("p", "color", "black", "The paragraph is black again", "The paragraph is still red. Put the p rule inside <code>/*</code> and <code>*/</code> to switch it off."), VALID],
   "solution": page(["/* Heading colour */", "h1 { color: darkgreen; }", "/* p { color: red; } */"], ["<h1>Garden Club</h1>", "<p>We meet every Tuesday.</p>"], "Garden Club")},
 ]})

# ---------- Lesson 8 ----------
lessons.append({"id": "section-2-quiz-and-project", "title": "Section 2 Quiz and Project",
 "summary": "Check what you know about CSS rules, restyle a Course 1 page with one style block, and try an exam-style task.",
 "certificate": False,
 "steps": [
  {"type": "learn", "title": "Section 2 review",
   "html": "<p>Time to check what you have learned in Section 2.</p><ol><li>Answer six quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: restyle a page from Course 1.</li><li>Try the Exam corner: a task worded like an IGCSE ICT exam question.</li></ol><p>Look at the picture to remember the parts of a rule.</p>",
   "image": img("html2-css-rule-parts", ALT["parts"]),
   "remember": REM[8]},
  {"type": "quiz", "ask": "Which part of this rule is a declaration? <code>p { color: red; }</code>",
   "options": ["color: red;", "p", "{ }", "red"], "answer": 0,
   "explain": "A declaration is a property, a colon, a value and a semicolon. p is the selector, and { } are the curly brackets."},
  {"type": "quiz", "ask": "True or false? A style rule in the head can style many tags at once.",
   "options": ["True", "False"], "answer": 0,
   "explain": "That is the main reason to use rules. One rule styles every tag that matches its selector."},
  {"type": "quiz", "ask": "Which selector gives h1 and h2 the same rule?",
   "options": ["h1, h2", "h1 h2", "h1 + h2", "h1; h2"], "answer": 0,
   "explain": "A comma between selectors makes a group selector, and the comma means \"and\". A space means something else."},
  {"type": "quiz", "predict": True, "ask": "Predict what the page shows. Choose your answer, then run it to check.",
   "code": L("<style>", "  p { font-weight: bold; }", "  h2 { font-style: italic; }", "</style>", "<h2>Rules</h2>", "<p>Be kind.</p>"),
   "options": ["An italic heading and a bold paragraph", "A bold heading and an italic paragraph", "An italic heading and a normal paragraph", "A bold heading and a bold paragraph"], "answer": 0,
   "explain": "h2 gets font-style: italic, so the heading leans. p gets font-weight: bold, so the paragraph is thick."},
  {"type": "quiz", "ask": "Which property puts a picture behind an element?",
   "options": ["background-image", "background-repeat", "list-style-type", "font-style"], "answer": 0,
   "explain": "background-image takes a url() with the picture file. background-repeat decides if it repeats. The other two do not change backgrounds."},
  {"type": "quiz", "ask": "What does <code>/* p { color: red; } */</code> do in a style block?",
   "options": ["Nothing: the rule is switched off", "It makes every p red", "It makes a red comment", "It causes an error"], "answer": 0,
   "explain": "The rule is inside a CSS comment, so the browser ignores it."},
  {"type": "fill", "ask": "Complete the rule for every h1.",
   "code": L("[[h1]] [[{]]", "  color: navy[[;]]", "  text-align: center;", "[[}]]"),
   "extra": ["<h1>", "(", ":"],
   "explain": "The selector is h1, and the curly brackets hold the declarations. Each declaration ends with a semicolon."},
  {"type": "fill", "ask": "Complete the rules for the list and for the comment.",
   "code": L("[[/*]] Lists [[*/]]", "ul {", "  [[list-style-type]]: square;", "}"),
   "extra": ["<!--", "list-style", "-->"],
   "explain": "A CSS comment is between /* and */. list-style-type changes the bullets."},
  {"type": "code", "title": "Project: restyle a Course 1 page", "project": True,
   "html": "<p>This page is written the Course 1 way: <strong>every tag has its own style attribute</strong>. Restyle it the Course 2 way.</p><ul><li>Delete <strong>all</strong> the style attributes.</li><li>Write the same styles as <strong>rules</strong> in one style block. The page must look the same when you are done.</li><li>Use a <strong>group selector</strong> if two tags share a rule.</li></ul><p><strong>Extra challenge:</strong> add a background colour to the body and a line-height to the paragraphs.</p>",
   "starter": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>My Dog</title>", "    <style>", "      /* Write your rules here */", "    </style>", "  </head>", "  <body>",
               '    <h1 style="color: navy; font-family: Georgia, serif;">My Dog Biscuit</h1>',
               '    <h2 style="color: teal;">What he looks like</h2>',
               '    <p style="color: #333333; font-size: 20px;">Biscuit is small and brown with big ears.</p>',
               '    <h2 style="color: teal;">What he likes</h2>',
               '    <ul>', '      <li style="color: darkgreen;">Long walks</li>', '      <li style="color: darkgreen;">Chasing balls</li>', '    </ul>',
               '    <p style="color: #333333; font-size: 20px;">He is the best dog in the world.</p>', "  </body>", "</html>"],
   "hint": "Make one rule for each kind of tag: h1, h2, p and li. Copy the values from the style attributes, then delete the attributes. h2 is used twice, so one rule covers both.",
   "checks": [{"type": "code_lacks", "pattern": "<[a-z0-9]+[^>]*\\sstyle\\s*=", "label": "No tag has a style attribute", "fail": "Delete the style attribute from every tag. The rules in the style block do the work now."},
              rule("h1", "color", "navy"), rule("h1", "font-family", contains="Georgia"),
              rule("h2", "color", "teal"), rule("p", "color", "#333333"), rule("p", "font-size", "20px"), rule("li", "color", "darkgreen"),
              shows("h2", "color", "teal", "Both h2 headings are still teal", "Both h2 headings must stay teal."),
              shows("p", "font-size", "20px", "Both paragraphs are still 20px", "Both paragraphs must stay 20px."),
              {"type": "count", "selector": "h2", "min": 2, "label": "Keeps both h2 headings", "fail": "Keep both h2 headings."},
              VALID],
   "solution": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>My Dog</title>", "    <style>", "      h1 {", "        color: navy;", "        font-family: Georgia, serif;", "      }",
                "      h2 {", "        color: teal;", "      }", "      p {", "        color: #333333;", "        font-size: 20px;", "        line-height: 1.6;", "      }", "      li {", "        color: darkgreen;", "      }", "      body {", "        background-color: lightyellow;", "      }", "    </style>", "  </head>", "  <body>",
                "    <h1>My Dog Biscuit</h1>", "    <h2>What he looks like</h2>", "    <p>Biscuit is small and brown with big ears.</p>", "    <h2>What he likes</h2>",
                "    <ul>", "      <li>Long walks</li>", "      <li>Chasing balls</li>", "    </ul>", "    <p>He is the best dog in the world.</p>", "  </body>", "</html>"]},
  {"type": "code", "title": "Exam corner: the school rules page", "exam": True,
   "html": "<p>The webpage <strong>RULES.HTML</strong> is open in the editor. A style block holds one empty rule.</p><ol><li>Add a rule to the style block so that all <strong>h1</strong> headings are <strong>centred</strong>.</li><li>Use <strong>one rule</strong> to make the text of all <strong>h1</strong> and <strong>h2</strong> headings <strong>darkgreen</strong>.</li><li>Add a rule so that all <strong>paragraphs</strong> are <strong>navy</strong> and <strong>18 pixels</strong> high.</li><li>Add a rule so that the bullets of the bulleted list are <strong>squares</strong>.</li><li>Add a <strong>comment</strong> above your rules that says <strong>School rules styles</strong>.</li><li>Save the webpage.</li></ol>",
   "starter": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>School rules</title>", "    <style>", "      body { }", "    </style>", "  </head>", "  <body>", "    <h1>School rules</h1>", "    <p>Everyone must follow these rules.</p>",
               "    <h2>In the classroom</h2>", "    <ul>", "      <li>Listen to your teacher.</li>", "      <li>Keep the room tidy.</li>", "    </ul>", "    <p>Thank you for helping us.</p>", "  </body>", "</html>"],
   "hint": "Write h1 { text-align: center; } first. Then h1, h2 { color: darkgreen; }, then p { color: navy; font-size: 18px; }, then ul { list-style-type: square; }. The comment starts with /* and ends with */.",
   "checks": [rule("h1", "text-align", "center"),
              {"type": "code_has", "pattern": "h1\\s*,\\s*h2|h2\\s*,\\s*h1", "label": "h1 and h2 share one rule", "fail": "Write the selectors with a comma, <code>h1, h2 {</code>, so that one rule styles both."},
              rule("h1", "color", "darkgreen"), rule("h2", "color", "darkgreen"),
              rule("p", "color", "navy"), rule("p", "font-size", "18px"), rule("ul", "list-style-type", "square"),
              {"type": "code_has", "pattern": "/\\*\\s*School rules styles\\s*\\*/", "label": "Has the comment School rules styles", "fail": "Add the comment <code>/* School rules styles */</code> above your rules."},
              VALID],
   "solution": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>School rules</title>", "    <style>", "      /* School rules styles */", "      body { }", "      h1 { text-align: center; }", "      h1, h2 { color: darkgreen; }", "      p {", "        color: navy;", "        font-size: 18px;", "      }", "      ul { list-style-type: square; }", "    </style>", "  </head>", "  <body>", "    <h1>School rules</h1>", "    <p>Everyone must follow these rules.</p>",
                "    <h2>In the classroom</h2>", "    <ul>", "      <li>Listen to your teacher.</li>", "      <li>Keep the room tidy.</li>", "    </ul>", "    <p>Thank you for helping us.</p>", "  </body>", "</html>"]},
 ]})

for l in lessons:
    for s in l["steps"]:
        for c in s.get("checks", []):
            if c.get("text") == "":
                del c["text"]
    l.pop("certificate", None)
if __name__ == "__main__":
    json.dump({"lessons": lessons}, open(C2 / "section-2.json", "w"), indent=1, ensure_ascii=False)
    open(C2 / "section-2.json", "a").write("\n")
    print("lessons", len(lessons))
