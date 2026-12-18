"""Builds content/html-course-2/section-3.json (HTML and CSS Advanced, Section 3 Classes, ids, div and span). Run: python3 scripts/make_html2_section3.py
Diagrams come from scripts/make_html2_diagrams.py (section_3). Notes: scripts/make_html2_notes3.py reuses T, ALT, REM, C2 and L from here.
No Exam corner in this section (Mark, 18 Dec 2026: the courses are for anyone, not only IGCSE students)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html2_section2 import C2, VALID, img, L, page, rule, shows   # noqa: E402


def cnt(selector, label, fail, min=1, max=None):
    """count check: how many elements match a selector."""
    c = {"type": "count", "selector": selector, "label": label, "fail": fail}
    if max is not None:
        c["max"] = max
        if min != 1:
            c["min"] = min
    else:
        c["min"] = min
    return c


def attr(selector, name, value, label, fail):
    return {"type": "attr", "selector": selector, "name": name, "value": value, "label": label, "fail": fail}


def lacks(pattern, label, fail):
    return {"type": "code_lacks", "pattern": pattern, "label": label, "fail": fail}


def has(pattern, label, fail, min=1):
    c = {"type": "code_has", "pattern": pattern, "label": label, "fail": fail}
    if min != 1:
        c["min"] = min
    return c


def changed(selector, prop, label, fail, count=1):
    """computed check: the page really shows a value that is not the default."""
    return {"type": "computed", "selector": selector, "prop": prop, "changed": True, "count": count, "label": label, "fail": fail}


NO_STYLE_ATTR = lacks("<[a-z0-9]+[^>]*\\sstyle\\s*=", "No tag has a style attribute", "Delete the style attribute from every tag. The rules in the style block do the work now.")

ALT = {
    "classsome": "A class styles some tags and not others. The rule .note with color red is used by every tag that has class note. Two paragraphs have class note, so Pay the bill and Call Sam are red, and the paragraph without a class, Water the plants, stays black. In CSS the selector has a dot: .note. In HTML the class has no dot: class equals note.",
    "classvsstyle": "Two ways to give three paragraphs the same look. Left: a style attribute on every tag, so three styles to type and three edits to change the look. Right: one class rule, .tip with color red, and class tip on each of the three paragraphs, so one edit changes all of them. Tags that share a look should share a class.",
    "several": "A tag can have more than one class. The rules are .note with color red and .big with font-size 30 pixels. A paragraph with class note is red. A paragraph with class big is large. A paragraph with class note big is red and large. Separate the class names with a space, not a comma.",
    "divbox": "A div is a box that groups tags. The code has a div with class card holding an h2 heading Cats and a paragraph They purr. The page shows one light yellow box around both, made by the rule .card with background-color lightyellow. One class on the div styles the whole group, and a div starts on a new line.",
    "spanline": "Span or div inside a line of text. A span around the words very cold stays in the line, so the sentence The sea is very cold today reads as one line and only the marked words change. A div around the same words breaks the line, so the sentence splits into three lines. Use span for a few words inside a tag and div for a group of tags.",
    "idone": "A class is shared and an id is one. Many tags can share a class, such as three paragraphs with class note, and the CSS selector is .note with a dot. An id belongs to only one tag, such as an h1 with id title, and a second tag with the same id is not allowed. The CSS selector for an id is #title with a hash sign.",
    "specificity": "A ladder of three rules that clash. An id rule, #title with color purple, is the strongest. A class rule, .note with color green, is stronger than a tag rule. A tag rule, p with color blue, is the weakest. An id beats a class, and a class beats a tag. If two rules are equally strong, the rule lower down in the style block wins.",
}

T = {
    "class": {"word": "class", "say": "A name you give to a tag so a CSS rule can pick it. Many tags can share one class.", "eg": "<p class=\"note\">", "mark": "class=\"note\""},
    "Class selector": {"word": "Class selector", "say": "A dot and the class name. It picks every tag with that class.", "eg": ".note { color: red; }", "mark": ".note"},
    "Tag and class selector": {"word": "Tag and class selector", "say": "A tag name and a class name joined with no space. It picks only that tag with that class.", "eg": "p.note { color: red; }", "mark": "p.note"},
    "Several classes": {"word": "Several classes", "say": "A tag can have more than one class. Separate the names with spaces.", "eg": "<p class=\"note big\">", "mark": "note big"},
    "div": {"word": "div", "say": "A box that groups other tags, so one rule or class can style the whole group.", "eg": "<div class=\"card\"> ... </div>", "mark": "<div class=\"card\">"},
    "Block": {"word": "Block", "say": "A tag that starts on a new line and takes the full width. <code>p</code>, <code>h1</code> and <code>div</code> are block tags.", "eg": "div, p, h1", "mark": "div"},
    "span": {"word": "span", "say": "Wraps a few words inside a line so you can style them. It does not start a new line.", "eg": "<p>I like <span class=\"red\">red</span> cars.</p>", "mark": "<span class=\"red\">"},
    "Inline": {"word": "Inline", "say": "A tag that stays in the line of text. <code>span</code>, <code>strong</code> and <code>a</code> are inline tags.", "eg": "span, strong, a", "mark": "span"},
    "id": {"word": "id", "say": "A name that picks one tag on the page. Each id is used only once.", "eg": "<h1 id=\"title\">", "mark": "id=\"title\""},
    "id selector": {"word": "id selector", "say": "A hash sign and the id name. It picks the one tag with that id.", "eg": "#title { color: navy; }", "mark": "#title"},
    "Specificity": {"word": "Specificity", "say": "How strong a rule is. When two rules clash, the stronger one wins: id, then class, then tag.", "eg": "#title beats .note beats p", "mark": "#title"},
}

REM = {
    1: ["A class lets you style some tags and leave the others.",
        "In HTML write <code>class=\"note\"</code>. In CSS put a dot before the name: <code>.note { }</code>.",
        "Never type the dot in the HTML. <code>class=\".note\"</code> does not work."],
    2: ["A style attribute styles one tag. A class styles every tag that has it.",
        "Use a class when two or more tags share the same look.",
        "A tag can have several classes. Separate them with spaces."],
    3: ["A div groups tags into one box. Put a class on the div to style the whole group.",
        "A div starts on a new line, like a paragraph.",
        "Always close it with <code>&lt;/div&gt;</code>."],
    4: ["A span styles a few words inside a line. It does not start a new line.",
        "Use a div for a group of tags. Use a span for words inside a tag."],
    5: ["An id picks one tag. Use each id only once on a page.",
        "In CSS put a hash sign before the id: <code>#title { }</code>. In HTML there is no hash: <code>id=\"title\"</code>.",
        "It is the same kind of id you used for bookmark links in Course 1."],
    6: ["When two rules clash, the stronger one wins. An id beats a class, and a class beats a tag.",
        "When two rules are equally strong, the one lower in the style block wins."],
    7: ["A class styles a group of tags. An id styles one tag.",
        "A div groups tags. A span marks words inside a line."],
}

lessons = []

# ---------- Lesson 1: Classes ----------
lessons.append({"id": "classes", "title": "Classes: Style Some Tags, Not All",
 "summary": "Give some tags a class, write a class selector with a dot, and style those tags without touching the others.",
 "steps": [
  {"type": "learn", "title": "Some paragraphs, not all",
   "html": "<p>A rule such as <code>p { }</code> styles <strong>every</strong> paragraph. But sometimes you only want to style some of them, like the warnings in a list of rules.</p>"
           "<p>Give those tags a <strong>class</strong>. A class is a name that you choose. You add it to a tag with the <code>class</code> attribute.</p><!--term-->"
           "<p>In CSS, a rule for a class starts with a dot and the class name. This is a <strong>class selector</strong>. It styles every tag that has that class.</p><!--term-->",
   "terms": [T["class"], T["Class selector"]],
   "image": img("html2-class-some", ALT["classsome"]),
   "code": page([".note {", "  color: crimson;", "  font-weight: bold;", "}"],
                ["<h1>To do</h1>", "<p class=\"note\">Pay the bill</p>", "<p>Water the plants</p>", "<p class=\"note\">Call Sam</p>"], "To do"),
   "after": "<ul><li>Try it. Two paragraphs have the class <code>note</code>, so they are crimson and bold. The middle paragraph has no class, so it is plain.</li><li>Add <code>class=\"note\"</code> to the middle paragraph and press Run. Now it is styled too.</li><li>The dot is in the CSS only. The HTML says <code>class=\"note\"</code>, with no dot.</li></ul>",
   "cheat": [{"code": ".note {\n  color: crimson;\n}\n\n<p class=\"note\">Pay the bill</p>", "say": "A class rule starts with a dot. The tag uses the name without the dot."}]},
  {"type": "quiz", "ask": "Which selector styles every tag with the class <code>note</code>?",
   "options": [".note", "note", "#note", "<note>"], "answer": 0,
   "explain": "A class selector is a dot and the class name. <code>note</code> on its own would look for a tag called note, and <code>#note</code> is for an id."},
  {"type": "learn", "title": "Choosing a class name",
   "html": "<p>You choose the name of a class. Follow these rules:</p>"
           "<ul><li>Use lowercase letters, numbers and hyphens, such as <code>warning</code> or <code>big-title</code>.</li><li>Do not use spaces. A space starts a second class.</li><li>Do not start with a number.</li><li>Choose a name that says what the tag is for, such as <code>warning</code>, not <code>red</code>. Then you can change the colour later and the name is still right.</li></ul>"
           "<p>The class goes in the HTML <strong>without</strong> a dot. The dot belongs to the CSS only.</p>",
   "code": page([".warning {", "  color: darkred;", "  background-color: mistyrose;", "}"],
                ["<h1>Lab rules</h1>", "<p>Wear your coat.</p>", "<p class=\"warning\">Never run in the lab.</p>", "<p>Wash your hands.</p>", "<p class=\"warning\">Tell a teacher about any spill.</p>"], "Lab rules"),
   "after": "<ul><li>Try it. The two warnings stand out.</li><li>Change the colour in the rule and press Run. The class name still fits.</li><li>Type a dot in the HTML, <code>class=\".warning\"</code>, and press Run. The warning style disappears, and Check your code tells you why.</li></ul>",
   "cheat": [{"code": "<p class=\"warning\">Be careful.</p>\n\n.warning { color: darkred; }", "say": "HTML: no dot. CSS: a dot."}],
   "remember": REM[1]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": L("<style>", "  .big { font-size: 30px; }", "</style>", "<p>One</p>", "<p class=\"big\">Two</p>", "<p>Three</p>"),
   "options": ["Only Two is big", "All three are big", "Only One and Three are big", "Nothing is big, because big is not a tag"], "answer": 0,
   "explain": "The rule <code>.big</code> styles only tags with the class big. Only the second paragraph has it."},
  {"type": "fill", "ask": "Complete the rule so only tags with the class <code>tip</code> are green.",
   "code": L("[[.tip]] [[{]]", "  color: green;", "[[}]]"),
   "extra": ["tip", "#tip", "("],
   "explain": "A class selector is a dot and the class name. The curly brackets hold the declaration."},
  {"type": "code", "title": "Spot the bug: the dot is missing",
   "html": "<p>The first paragraph should be red, but it is black. The rule has no dot, so it looks for a tag called <code>note</code>. Fix it.</p>",
   "starter": page(["note {", "  color: red;", "}"], ["<p class=\"note\">Remember your PE kit.</p>", "<p>Lunch is at noon.</p>"], "Notes"),
   "hint": "A class selector starts with a dot. Write .note, not note.",
   "checks": [rule(".note", "color", "red"),
              shows("p.note", "color", "red", "The paragraph with the class note is red", "The paragraph with the class note is not red yet. Write the selector as <code>.note</code>."),
              VALID],
   "solution": page([".note {", "  color: red;", "}"], ["<p class=\"note\">Remember your PE kit.</p>", "<p>Lunch is at noon.</p>"], "Notes")},
  {"type": "code", "title": "Your turn: pool rules",
   "html": "<p>Give <strong>two</strong> of the four paragraphs the class <code>warning</code>. Then write a <code>.warning</code> rule that makes them <strong>bold</strong> and gives them a <strong>text colour</strong>. The other two paragraphs stay plain.</p>",
   "starter": page([""], ["<h1>Pool rules</h1>", "<p>Shower before you swim.</p>", "<p>No running.</p>", "<p>Ask before you jump in.</p>", "<p>No food in the pool.</p>"], "Pool rules"),
   "hint": "Choose the two rules that matter most. Write class=\"warning\" in their p tags. In the style block write .warning { font-weight: bold; color: ...; }",
   "checks": [cnt("p.warning", "At least two paragraphs have the class warning", "Add <code>class=\"warning\"</code> to at least two paragraphs.", min=2),
              cnt("p:not(.warning)", "At least one paragraph has no class", "Leave at least one paragraph without the class, so you can see the difference.", min=1),
              rule(".warning", "font-weight", "bold"), rule(".warning", "color"),
              changed(".warning", "color", "The warnings really show a colour", "The warnings are still the default colour. Choose a colour in the <code>.warning</code> rule.", count=2),
              cnt("p", "Keeps the four paragraphs", "Keep all four paragraphs.", min=4), VALID],
   "solution": page([".warning {", "  font-weight: bold;", "  color: crimson;", "}"], ["<h1>Pool rules</h1>", "<p>Shower before you swim.</p>", "<p class=\"warning\">No running.</p>", "<p>Ask before you jump in.</p>", "<p class=\"warning\">No food in the pool.</p>"], "Pool rules")},
 ]})

# ---------- Lesson 2: A style or a class? ----------
lessons.append({"id": "style-or-class", "title": "A Style or a Class?",
 "summary": "Decide when a class is better than a style attribute, use a tag and a class together, and give a tag more than one class.",
 "steps": [
  {"type": "learn", "title": "One tag or many tags",
   "html": "<p>A <strong>style attribute</strong> styles one tag. If three tags need the same look, you type the same style three times. To change the look, you edit all three.</p>"
           "<p>A class has the same look in one place. Give the tags the class, and write the rule once. Look at the picture to see the difference.</p>",
   "image": img("html2-class-vs-style", ALT["classvsstyle"]),
   "code": page([".tip {", "  color: darkgreen;", "  font-style: italic;", "}"],
                ["<h1>Study tips</h1>", "<p class=\"tip\">Read a little every day.</p>", "<p class=\"tip\">Take short breaks.</p>", "<p class=\"tip\">Sleep well before a test.</p>", "<p>Ask for help when you are stuck.</p>"], "Study tips"),
   "after": "<ul><li>Try it. Three tips share one class.</li><li>Change <code>darkgreen</code> to <code>navy</code> and press Run. One edit changes all three tips.</li><li>Add <code>class=\"tip\"</code> to the last paragraph. It joins the others.</li></ul>",
   "cheat": [{"code": ".tip { color: darkgreen; }\n\n<p class=\"tip\">One</p>\n<p class=\"tip\">Two</p>", "say": "Tags that share a look share a class."}]},
  {"type": "quiz", "ask": "When is a class better than a style attribute?",
   "options": ["When two or more tags should look the same", "When only one tag needs a style", "When you want the page to load faster", "When a tag has no text inside it"], "answer": 0,
   "explain": "A class lets many tags share one rule, so one edit changes them all. A style attribute is fine for one tag, but a class does not make a page load faster."},
  {"type": "learn", "title": "A tag and a class together",
   "html": "<p>A class can be used on any tag. Sometimes you want a rule for one kind of tag with that class. Write the tag name and the class name together with <strong>no space</strong>, like <code>p.note</code>.</p><!--term-->"
           "<p>The rule <code>p.note</code> styles only paragraphs with the class note. A heading with the class note is not touched.</p>",
   "terms": [T["Tag and class selector"]],
   "code": page([".note {", "  font-style: italic;", "}", "p.note {", "  color: crimson;", "}"],
                ["<h2 class=\"note\">Notes</h2>", "<p class=\"note\">Bring a pen.</p>", "<p>Bring paper.</p>"], "Notes"),
   "after": "<ul><li>Try it. The heading and the first paragraph are both italic, because both have the class note.</li><li>Only the paragraph is crimson, because the rule <code>p.note</code> is for paragraphs only.</li><li>There is no space in <code>p.note</code>. A space would mean something else.</li></ul>",
   "cheat": [{"code": "p.note { color: crimson; }", "say": "Paragraphs with the class note. No space."}]},
  {"type": "learn", "title": "More than one class",
   "html": "<p>A tag can have <strong>several classes</strong>. Write them in one class attribute with a space between the names, like <code>class=\"note big\"</code>.</p><!--term-->"
           "<p>The tag gets the rules of every class it has. Small classes that do one job each can be mixed in many ways.</p>",
   "terms": [T["Several classes"]],
   "image": img("html2-class-several", ALT["several"]),
   "code": page([".note {", "  color: crimson;", "}", ".big {", "  font-size: 30px;", "}"],
                ["<p class=\"note\">Only a note.</p>", "<p class=\"big\">Only big.</p>", "<p class=\"note big\">A big note.</p>"], "Mix"),
   "after": "<ul><li>Try it. The last paragraph has both classes, so it is crimson and big.</li><li>Add a third class <code>italic</code> to the last tag, with a rule <code>.italic { font-style: italic; }</code>.</li><li>Use a space between names. A comma would make the names wrong.</li></ul>",
   "cheat": [{"code": "<p class=\"note big\">Two classes</p>", "say": "Classes are separated by spaces."}],
   "remember": REM[2]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": L("<style>", "  .red { color: red; }", "  .big { font-size: 30px; }", "</style>", "<p class=\"red big\">One</p>", "<p class=\"red\">Two</p>", "<p class=\"big\">Three</p>"),
   "options": ["One is red and big, Two is red, Three is big", "Only One is styled", "One is red, Two is big and Three is plain", "Nothing is styled, because a tag can have only one class"], "answer": 0,
   "explain": "One has both classes, so it gets both rules. Two has only red. Three has only big. A tag can have as many classes as you like."},
  {"type": "fill", "ask": "Give the paragraph the classes <code>note</code> and <code>big</code>.",
   "code": L("<p [[class]]=\"[[note]] [[big]]\">Read me</p>"),
   "extra": ["id", "note,", ","],
   "explain": "The attribute is class. The two names are in one pair of quotes with a space between them."},
  {"type": "code", "title": "Spot the bug: a comma in the classes",
   "html": "<p>The text should be red and big, but it is only big. A comma between class names is part of the name. Fix the class attribute.</p>",
   "starter": page([".note {", "  color: red;", "}", ".big {", "  font-size: 30px;", "}"], ["<p class=\"note, big\">Fire exit</p>"], "Exit"),
   "hint": "Class names are separated by a space, not a comma: class=\"note big\".",
   "checks": [lacks("class\\s*=\\s*\"[^\"]*,", "No commas between class names", "Take the comma out of the class attribute. Use a space between the names."),
              shows("p", "color", "red", "The text is red", "The text is not red yet. The class <code>note</code> needs a space after it, not a comma."),
              shows("p", "font-size", "30px", "The text is big", "The text is not big. Keep the class <code>big</code>."), VALID],
   "solution": page([".note {", "  color: red;", "}", ".big {", "  font-size: 30px;", "}"], ["<p class=\"note big\">Fire exit</p>"], "Exit")},
  {"type": "code", "title": "Your turn: change styles into a class",
   "html": "<p>Three tips have the same style attribute. Change the page:</p><ul><li>Delete <strong>all</strong> the style attributes.</li><li>Write one class called <code>tip</code> in the style block with the same colour and weight.</li><li>Give the three tips the class. The fourth paragraph stays plain.</li></ul>",
   "starter": page([""], ["<h1>Library tips</h1>", "<p style=\"color: green; font-weight: bold\">Return books on time.</p>", "<p style=\"color: green; font-weight: bold\">Use a quiet voice.</p>", "<p style=\"color: green; font-weight: bold\">Keep books clean.</p>", "<p>The library opens at eight.</p>"], "Library tips"),
   "hint": "Write .tip { color: green; font-weight: bold; } in the style block. Then change every style=\"...\" into class=\"tip\".",
   "checks": [NO_STYLE_ATTR, cnt("p.tip", "Three paragraphs have the class tip", "Give the three tips <code>class=\"tip\"</code>.", min=3),
              rule(".tip", "color", "green"), rule(".tip", "font-weight", "bold"),
              shows("p.tip", "color", "green", "The three tips are still green", "The three tips must stay green.", ) | {"count": 3},
              cnt("p", "Keeps the four paragraphs", "Keep all four paragraphs.", min=4), VALID],
   "solution": page([".tip {", "  color: green;", "  font-weight: bold;", "}"], ["<h1>Library tips</h1>", "<p class=\"tip\">Return books on time.</p>", "<p class=\"tip\">Use a quiet voice.</p>", "<p class=\"tip\">Keep books clean.</p>", "<p>The library opens at eight.</p>"], "Library tips")},
 ]})

# ---------- Lesson 3: div ----------
lessons.append({"id": "div-boxes", "title": "div: A Box for a Group of Tags",
 "summary": "Group tags into one box with div, put a class on the div, and style the whole group at once.",
 "steps": [
  {"type": "learn", "title": "Grouping tags",
   "html": "<p>A class styles one tag at a time. But often a heading and a paragraph belong together, like a card in a game. You want to style the whole group.</p>"
           "<p>The <strong>div</strong> tag makes a box around other tags. It has no look of its own. It only groups.</p><!--term-->"
           "<p>A div is a <strong>block</strong> tag. It starts on a new line and takes the full width of the page, like a paragraph does.</p><!--term-->"
           "<p>Put a class on the div and write one rule for it. Look at the picture.</p>",
   "terms": [T["div"], T["Block"]],
   "image": img("html2-div-box", ALT["divbox"]),
   "code": page([".card {", "  background-color: lightyellow;", "  padding: 10px;", "}"],
                ["<div class=\"card\">", "  <h2>Cats</h2>", "  <p>Cats purr when they are happy.</p>", "</div>", "<div class=\"card\">", "  <h2>Dogs</h2>", "  <p>Dogs wag their tails.</p>", "</div>"], "Pets"),
   "after": "<ul><li>Try it. Each div is a yellow box with a heading and a paragraph inside.</li><li><code>padding: 10px;</code> adds a little space inside the box. You will learn it in Section 4.</li><li>Change <code>lightyellow</code> to <code>lightblue</code> and press Run. Both boxes change.</li></ul>",
   "cheat": [{"code": "<div class=\"card\">\n  <h2>Cats</h2>\n  <p>They purr.</p>\n</div>\n\n.card { background-color: lightyellow; }", "say": "A div with a class groups tags into one styled box."}]},
  {"type": "quiz", "ask": "What does a div do?",
   "options": ["It groups tags into one box", "It makes text bold", "It puts a picture on the page", "It starts a new web page"], "answer": 0,
   "explain": "A div is a box around other tags. It does nothing to the look until you style it, for example with a class."},
  {"type": "learn", "title": "Style the whole group",
   "html": "<p>Text settings pass down. If you set a text colour, a font or an alignment on a div, the tags inside it use it too. You do not need a rule for every tag inside.</p>"
           "<p>A tag inside can still have its own rule. Its own rule wins for that tag.</p>"
           "<p>Always close a div with <code>&lt;/div&gt;</code>. If you forget, the next boxes end up inside it.</p>",
   "code": page([".alert {", "  color: white;", "  background-color: crimson;", "  text-align: center;", "}"],
                ["<div class=\"alert\">", "  <h2>Fire drill</h2>", "  <p>Walk to the field. Do not run.</p>", "</div>", "<p>Back to normal lessons.</p>"], "Alert"),
   "after": "<ul><li>Try it. The heading and the paragraph inside the div are white and centred. The last paragraph is outside the div, so it is plain.</li><li>Add a rule <code>h2 { color: yellow; }</code> and press Run. The heading's own rule wins.</li><li>Move the last paragraph inside the div and press Run.</li></ul>",
   "cheat": [{"code": ".alert { color: white; }\n\n<div class=\"alert\">\n  <p>All white</p>\n</div>", "say": "Text settings on a div pass down to the tags inside."}],
   "remember": REM[3]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": L("<style>", "  .blue { color: blue; }", "</style>", "<div class=\"blue\">", "  <p>One</p>", "  <p>Two</p>", "</div>", "<p>Three</p>"),
   "options": ["One and Two are blue, Three is black", "Only One is blue", "All three are blue", "Nothing is blue"], "answer": 0,
   "explain": "The class is on the div, so the text colour passes down to both paragraphs inside it. Three is outside the div."},
  {"type": "fill", "ask": "Complete the box. It starts with a div and ends with its closing tag.",
   "code": L("<[[div]] class=\"card\">", "  <p>Inside the box</p>", "[[</div>]]"),
   "extra": ["span", "</p>", "<br>"],
   "explain": "The group starts with div and ends with the closing tag </div>."},
  {"type": "code", "title": "Spot the bug: a div that is never closed",
   "html": "<p>The two cards should sit one after the other, but the second card ended up inside the first. A closing tag is missing. Fix it.</p>",
   "starter": page([".card {", "  background-color: lightyellow;", "}"], ["<div class=\"card\">", "  <h2>Maths</h2>", "  <p>Room 4</p>", "<div class=\"card\">", "  <h2>Science</h2>", "  <p>Room 7</p>", "</div>"], "Rooms"),
   "hint": "The first div needs its own </div> after the Room 4 paragraph.",
   "checks": [cnt("div.card", "There are two cards", "Keep both cards.", min=2),
              cnt("div.card div.card", "No card is inside another card", "One card is inside the other. Close the first div with <code>&lt;/div&gt;</code> before the second one starts.", min=0, max=0),
              VALID],
   "solution": page([".card {", "  background-color: lightyellow;", "}"], ["<div class=\"card\">", "  <h2>Maths</h2>", "  <p>Room 4</p>", "</div>", "<div class=\"card\">", "  <h2>Science</h2>", "  <p>Room 7</p>", "</div>"], "Rooms")},
  {"type": "code", "title": "Your turn: club boxes",
   "html": "<p>Make a box for each club. Put each club's <strong>heading and paragraph</strong> inside a div with the class <code>club</code>. The main title stays outside the boxes. Then write a <code>.club</code> rule with a <strong>background colour</strong>.</p>",
   "starter": page([""], ["<h1>School clubs</h1>", "<h2>Chess</h2>", "<p>Meets on Mondays.</p>", "<h2>Art</h2>", "<p>Meets on Wednesdays.</p>"], "School clubs"),
   "hint": "Write <div class=\"club\"> before the h2 and </div> after the paragraph, once for each club. Then .club { background-color: ...; }",
   "checks": [cnt("div.club", "There are two club boxes", "Make two divs with <code>class=\"club\"</code>.", min=2),
              cnt("div.club h2", "Each box has a heading", "Put each club's h2 inside its div.", min=2),
              cnt("div.club p", "Each box has a paragraph", "Put each club's paragraph inside its div.", min=2),
              cnt("div.club h1", "The main title is outside the boxes", "Keep the h1 outside the club boxes.", min=0, max=0),
              rule(".club", "background-color"), changed("div.club", "background-color", "The boxes really show a background colour", "The boxes have no background colour yet.", count=2), VALID],
   "solution": page([".club {", "  background-color: lightcyan;", "}"], ["<h1>School clubs</h1>", "<div class=\"club\">", "  <h2>Chess</h2>", "  <p>Meets on Mondays.</p>", "</div>", "<div class=\"club\">", "  <h2>Art</h2>", "  <p>Meets on Wednesdays.</p>", "</div>"], "School clubs")},
 ]})

# ---------- Lesson 4: span ----------
lessons.append({"id": "span-words", "title": "span: Style a Few Words",
 "summary": "Mark a few words inside a line with span, and choose between span and div.",
 "steps": [
  {"type": "learn", "title": "Words inside a line",
   "html": "<p>What if you want to style only two words in the middle of a sentence? A div would not work, because it starts a new line.</p>"
           "<p>The <strong>span</strong> tag wraps a few words inside a line. Give it a class, and style it with a rule.</p><!--term-->"
           "<p>A span is an <strong>inline</strong> tag. It stays in the line of text, like <code>strong</code> and <code>a</code> do.</p><!--term-->",
   "terms": [T["span"], T["Inline"]],
   "image": img("html2-span-line", ALT["spanline"]),
   "code": page([".hot {", "  color: crimson;", "  font-weight: bold;", "}"],
                ["<p>The soup is <span class=\"hot\">very hot</span>, so wait.</p>", "<p>The tea is <span class=\"hot\">also hot</span>.</p>"], "Hot"),
   "after": "<ul><li>Try it. Only the words inside the spans change. Each sentence stays on one line.</li><li>Add a span with the class <code>hot</code> around the word <code>wait</code> and press Run.</li><li>A span does nothing until you give it a rule.</li></ul>",
   "cheat": [{"code": "<p>I like <span class=\"red\">red</span> cars.</p>\n\n.red { color: red; }", "say": "A span marks words inside a line."}]},
  {"type": "quiz", "ask": "Which tag styles a few words inside a paragraph without starting a new line?",
   "options": ["span", "div", "br", "h1"], "answer": 0,
   "explain": "A span stays in the line. A div and an h1 start a new line, and br only makes a line break."},
  {"type": "learn", "title": "div or span?",
   "html": "<p>Use this rule to choose:</p>"
           "<ul><li>A <strong>group of tags</strong>, such as a heading and a paragraph: use a <code>div</code>.</li><li><strong>Words inside</strong> a tag: use a <code>span</code>.</li></ul>"
           "<p>If you put a div in the middle of a sentence, the sentence breaks into three lines. A span keeps it in one line.</p>",
   "code": page([".mark {", "  background-color: yellow;", "}"],
                ["<p>Buy <span class=\"mark\">milk</span> and <span class=\"mark\">eggs</span> today.</p>", "<p>Buy <div class=\"mark\">bread</div> too.</p>"], "Shopping"),
   "after": "<ul><li>Try it. The first sentence stays in one line.</li><li>In the second sentence the div breaks the line, and the yellow box fills the whole width.</li><li>Change that <code>div</code> to <code>span</code> (both tags) and press Run.</li></ul>",
   "cheat": [{"code": "<div>   a group of tags\n<span>  words inside a tag", "say": "Choose div or span."}],
   "remember": REM[4]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": L("<style>", "  .mark { background-color: yellow; }", "</style>", "<p>Buy <span class=\"mark\">milk</span> and <span class=\"mark\">eggs</span> today.</p>"),
   "options": ["One line, with milk and eggs highlighted", "Three separate lines", "Only milk is highlighted", "The whole sentence is highlighted"], "answer": 0,
   "explain": "A span stays inside the line, and both spans have the class mark. Only the words inside them get the yellow background."},
  {"type": "fill", "ask": "Wrap the word <code>red</code> in a span with the class <code>red</code>.",
   "code": L("<p>I like [[<span]] class=\"red\">red[[</span>]] cars.</p>"),
   "extra": ["<div", "</div>", "<br"],
   "explain": "A span starts with <span and ends with </span>. A div would break the line."},
  {"type": "code", "title": "Spot the bug: a div inside a sentence",
   "html": "<p>The words <strong>very hot</strong> should stay in the sentence, but they jump to a new line. Fix the tag.</p>",
   "starter": page([".hot {", "  color: crimson;", "  font-weight: bold;", "}"], ["<p>The soup is <div class=\"hot\">very hot</div> today.</p>"], "Soup"),
   "hint": "A div starts a new line. Use a span for words inside a line. Change both the opening and the closing tag.",
   "checks": [cnt("p span.hot", "The words are in a span with the class hot", "Use <code>&lt;span class=\"hot\"&gt;</code> around the words.", min=1),
              lacks("<div", "No div in the sentence", "Take the div out. A div breaks the line."), VALID],
   "solution": page([".hot {", "  color: crimson;", "  font-weight: bold;", "}"], ["<p>The soup is <span class=\"hot\">very hot</span> today.</p>"], "Soup")},
  {"type": "code", "title": "Your turn: mark the times",
   "html": "<p>Mark the two times, <strong>nine</strong> and <strong>noon</strong>, with spans that have the class <code>time</code>. Write a <code>.time</code> rule that makes them <strong>bold</strong> and gives them a <strong>background colour</strong>. Use span, not div.</p>",
   "starter": page([""], ["<h1>Sports day</h1>", "<p>The races start at nine and the final is at noon. Bring water.</p>"], "Sports day"),
   "hint": "Write <span class=\"time\">nine</span> and <span class=\"time\">noon</span> inside the paragraph. Then .time { font-weight: bold; background-color: ...; }",
   "checks": [cnt("p span.time", "Two words are marked with span.time", "Wrap <code>nine</code> and <code>noon</code> each in <code>&lt;span class=\"time\"&gt;</code>.", min=2),
              rule(".time", "font-weight", "bold"), rule(".time", "background-color"),
              changed("span.time", "background-color", "The marked words really show a background colour", "The marked words have no background colour yet.", count=2),
              cnt("div", "Uses span, not div", "Use span, not div, so the sentence stays in one line.", min=0, max=0),
              cnt("p", "The sentence stays in one paragraph", "Keep the sentence in one paragraph.", min=1, max=1), VALID],
   "solution": page([".time {", "  font-weight: bold;", "  background-color: yellow;", "}"], ["<h1>Sports day</h1>", "<p>The races start at <span class=\"time\">nine</span> and the final is at <span class=\"time\">noon</span>. Bring water.</p>"], "Sports day")},
 ]})

# ---------- Lesson 5: ids ----------
lessons.append({"id": "ids", "title": "ids: Style One Tag",
 "summary": "Give one tag an id, write an id selector with a hash sign, and learn why an id is used only once.",
 "steps": [
  {"type": "learn", "title": "A name for one tag",
   "html": "<p>A class is shared by many tags. Sometimes one tag is special, like the main title of the page. For that, give the tag an <strong>id</strong>.</p><!--term-->"
           "<p>In CSS, an <strong>id selector</strong> starts with a hash sign <code>#</code> and the id name.</p><!--term-->"
           "<p>Think of a class as a team shirt that many players wear, and an id as a student number that only one student has.</p>",
   "terms": [T["id"], T["id selector"]],
   "image": img("html2-id-one", ALT["idone"]),
   "code": page(["#title {", "  color: navy;", "  text-align: center;", "}"], ["<h1 id=\"title\">Our Zoo</h1>", "<p>Come and see the animals.</p>"], "Zoo"),
   "after": "<ul><li>Try it. The heading has the id <code>title</code>, so the <code>#title</code> rule styles it.</li><li>The paragraph has no id, so it is plain.</li><li>The hash sign is in the CSS only. The HTML says <code>id=\"title\"</code>.</li></ul>",
   "cheat": [{"code": "#title { color: navy; }\n\n<h1 id=\"title\">Our Zoo</h1>", "say": "An id rule starts with a hash sign. The tag uses the name without it."}]},
  {"type": "quiz", "ask": "Which selector picks the tag with the id <code>title</code>?",
   "options": ["#title", ".title", "title", "id.title"], "answer": 0,
   "explain": "An id selector is a hash sign and the id name. <code>.title</code> is a class selector, and <code>title</code> alone looks for a tag called title."},
  {"type": "learn", "title": "Use an id only once",
   "html": "<p>Each id can be used on <strong>one</strong> tag only. If you want to style several tags in the same way, use a class instead.</p>"
           "<p>You already used ids in Course 1. A bookmark link, like <code>&lt;a href=\"#rules\"&gt;</code>, jumps to the tag with <code>id=\"rules\"</code>. That works because the id is unique, so the browser knows where to go.</p>"
           "<p>The same id name is fine on different pages. It must only be used once on each page.</p>",
   "code": page(["#rules {", "  background-color: lightyellow;", "}", ".rule {", "  font-weight: bold;", "}"],
                ["<h2 id=\"rules\">Class rules</h2>", "<p class=\"rule\">Be kind.</p>", "<p class=\"rule\">Be on time.</p>", "<p class=\"rule\">Do your best.</p>"], "Rules"),
   "after": "<ul><li>Try it. The heading is the only tag with an id. The three rules share a class.</li><li>Use an id for the one special tag, and a class for tags that share a look.</li><li>Add <code>id=\"rules\"</code> to one of the paragraphs. Check your code tells you that every id must be different.</li><li>If you want the same look on many tags, use a class, not an id.</li></ul>",
   "cheat": [{"code": "<h1 id=\"title\">One tag</h1>\n<p class=\"fact\">Many</p>\n<p class=\"fact\">tags</p>", "say": "One id, one tag. A class can be on many tags."}],
   "remember": REM[5]},
  {"type": "quiz", "ask": "True or false? You can give the same id to two tags on one page.",
   "options": ["True", "False"], "answer": 1,
   "explain": "An id must be used once on a page. For tags that share a look, use a class."},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": L("<style>", "  #first { color: red; }", "</style>", "<p id=\"first\">One</p>", "<p>Two</p>"),
   "options": ["Only One is red", "Both are red", "Neither is red", "Only Two is red"], "answer": 0,
   "explain": "The rule <code>#first</code> picks the tag with the id first. Only the first paragraph has it."},
  {"type": "fill", "ask": "Complete the rule for the tag with the id <code>title</code>.",
   "code": L("[[#title]] {", "  color: navy;", "}"),
   "extra": [".title", "title", "id"],
   "explain": "An id selector is a hash sign and the id name."},
  {"type": "code", "title": "Spot the bug: the same id three times",
   "html": "<p>Three warnings share the id <code>warn</code>. An id must be used only once. Change the page so the warnings share a <strong>class</strong> called <code>warn</code> instead.</p>",
   "starter": page(["#warn {", "  color: crimson;", "}"], ["<p id=\"warn\">Wet floor</p>", "<p id=\"warn\">No running</p>", "<p id=\"warn\">No food</p>"], "Warnings"),
   "hint": "Change #warn to .warn in the rule, and change id=\"warn\" to class=\"warn\" in all three tags.",
   "checks": [rule(".warn", "color"), cnt("p.warn", "Three paragraphs have the class warn", "Give the three paragraphs <code>class=\"warn\"</code>.", min=3),
              lacks("\\bid\\s*=\\s*\"warn\"", "No tag uses the id warn", "Delete <code>id=\"warn\"</code> from every tag. An id must not be used more than once."), VALID],
   "solution": page([".warn {", "  color: crimson;", "}"], ["<p class=\"warn\">Wet floor</p>", "<p class=\"warn\">No running</p>", "<p class=\"warn\">No food</p>"], "Warnings")},
  {"type": "code", "title": "Your turn: two ids",
   "html": "<p>Give the <strong>h1</strong> the id <code>title</code>, and write a <code>#title</code> rule that <strong>centres</strong> it and gives it a <strong>colour</strong>. Give the <strong>second paragraph</strong> the id <code>fact</code>, and write a <code>#fact</code> rule that makes it <strong>italic</strong>.</p>",
   "starter": page([""], ["<h1>My Favourite Animal</h1>", "<p>Pandas eat bamboo.</p>", "<p>They live in China.</p>"], "Animal"),
   "hint": "Write <h1 id=\"title\"> and <p id=\"fact\">. In the style block write #title { text-align: center; color: ...; } and #fact { font-style: italic; }",
   "checks": [attr("h1", "id", "title", "The h1 has the id title", "Add <code>id=\"title\"</code> to the h1 tag."),
              attr("p", "id", "fact", "A paragraph has the id fact", "Add <code>id=\"fact\"</code> to the second paragraph."),
              rule("#title", "text-align", "center"), rule("#title", "color"), rule("#fact", "font-style", "italic"),
              lacks("\\bid\\s*=\\s*\"#", "No hash sign in an id attribute", "Take the hash sign out of the HTML. Write <code>id=\"title\"</code>, not <code>id=\"#title\"</code>."), VALID],
   "solution": page(["#title {", "  text-align: center;", "  color: darkgreen;", "}", "#fact {", "  font-style: italic;", "}"], ["<h1 id=\"title\">My Favourite Animal</h1>", "<p>Pandas eat bamboo.</p>", "<p id=\"fact\">They live in China.</p>"], "Animal")},
 ]})

# ---------- Lesson 6: Which rule wins? ----------
lessons.append({"id": "which-rule-wins", "title": "Which Rule Wins?",
 "summary": "Find out what happens when a tag, a class and an id all style the same thing, using the ladder of specificity.",
 "steps": [
  {"type": "learn", "title": "When rules clash",
   "html": "<p>Rules can clash. A paragraph might have a rule for <code>p</code>, a rule for its class and a rule for its id. Each rule sets a different colour. Which colour does the browser use?</p>"
           "<p>The browser gives every rule a strength, called <strong>specificity</strong>. A rule that picks fewer tags is stronger.</p><!--term-->"
           "<ul><li>An <strong>id</strong> picks one tag, so it is the strongest.</li><li>A <strong>class</strong> is next.</li><li>A <strong>tag</strong> picks all tags of one kind, so it is the weakest.</li></ul>",
   "terms": [T["Specificity"]],
   "image": img("html2-specificity", ALT["specificity"]),
   "code": page(["p {", "  color: blue;", "}", ".note {", "  color: green;", "}", "#title {", "  color: purple;", "}"],
                ["<p>A plain paragraph</p>", "<p class=\"note\">A class paragraph</p>", "<p class=\"note\" id=\"title\">An id paragraph</p>"], "Ladder"),
   "after": "<ul><li>Try it. The plain paragraph is blue, the class paragraph is green and the id paragraph is purple.</li><li>The last paragraph matches all three rules. The id rule wins.</li><li>Delete the <code>#title</code> rule and press Run. Now the class wins, and it turns green.</li></ul>",
   "cheat": [{"code": "#id beats .class beats tag", "say": "The ladder of strength."}]},
  {"type": "quiz", "ask": "Which kind of rule is the strongest?",
   "options": ["An id rule", "A class rule", "A tag rule", "They are all equal"], "answer": 0,
   "explain": "An id picks only one tag, so it is the strongest. A class is next, and a tag rule is the weakest."},
  {"type": "learn", "title": "Strength first, then order",
   "html": "<p>Strength comes first. A class rule beats a tag rule, even if the tag rule is written <strong>lower</strong> in the style block.</p>"
           "<p>Order only matters when two rules are <strong>equally strong</strong>. Then the rule lower down wins, as you saw in Section 2.</p>",
   "code": page([".note {", "  color: green;", "}", "p {", "  color: red;", "}", ".fancy {", "  color: orange;", "}", ".fancy {", "  color: purple;", "}"],
                ["<p class=\"note\">Class beats tag, even though p is lower.</p>", "<p class=\"fancy\">Equal strength: the lower rule wins.</p>"], "Order"),
   "after": "<ul><li>Try it. The first paragraph is green, because a class beats a tag. The second is purple, because both rules are classes and the lower one wins.</li><li>Swap the two <code>.fancy</code> rules and press Run.</li><li>If a style does not work, ask: is there a stronger rule?</li></ul>",
   "cheat": [{"code": ".note { color: green; }\np { color: red; }  /* .note still wins */", "say": "Strength beats position."}],
   "remember": REM[6]},
  {"type": "quiz", "predict": True, "ask": "Predict the colour of the paragraph. Choose your answer, then run it to check.",
   "code": L("<style>", "  .note { color: green; }", "  p { color: red; }", "</style>", "<p class=\"note\">Which colour am I?</p>"),
   "options": ["Green", "Red", "A mix of green and red", "Black"], "answer": 0,
   "explain": "A class rule is stronger than a tag rule, so the green wins. It does not matter that the p rule is lower."},
  {"type": "quiz", "predict": True, "ask": "Predict the colour of the paragraph. Choose your answer, then run it to check.",
   "code": L("<style>", "  #special { color: purple; }", "  .note { color: green; }", "  p { color: blue; }", "</style>", "<p class=\"note\" id=\"special\">Which colour am I?</p>"),
   "options": ["Purple", "Green", "Blue", "Black"], "answer": 0,
   "explain": "The paragraph matches all three rules. The id rule is the strongest, so the text is purple."},
  {"type": "fill", "ask": "Complete the rule so the paragraph with the id <code>star</code> is gold, even if a class or tag rule sets another colour.",
   "code": L("[[#star]] {", "  color: gold;", "}", "", "<p [[id]]=\"star\">I am gold.</p>"),
   "extra": [".star", "class", "star"],
   "explain": "An id rule is the strongest. It starts with a hash sign, and the tag uses the id attribute."},
  {"type": "code", "title": "Spot the bug: why is it blue?",
   "html": "<p>The notice should be red, but it is blue. The tag has the class <code>note</code> and the id <code>intro</code>. An id rule beats a class rule. Fix the page so the notice is red.</p>",
   "starter": page([".note {", "  color: red;", "}", "#intro {", "  color: blue;", "}"], ["<p id=\"intro\" class=\"note\">The school is closed on Friday.</p>"], "Notice"),
   "hint": "The #intro rule is stronger than .note. Remove the colour from the #intro rule, or change blue to red.",
   "checks": [shows("p", "color", "red", "The notice is red", "The notice is not red yet. The id rule is stronger than the class rule, so its colour wins."), VALID],
   "solution": page([".note {", "  color: red;", "}", "#intro {", "  font-weight: bold;", "}"], ["<p id=\"intro\" class=\"note\">The school is closed on Friday.</p>"], "Notice")},
  {"type": "code", "title": "Your turn: the winner",
   "html": "<p>The last paragraph has the id <code>winner</code>. Add <strong>one rule</strong> so that only this paragraph is <strong>gold</strong>. The other note paragraph must stay green.</p>",
   "starter": page(["p {", "  color: blue;", "}", ".note {", "  color: green;", "}"], ["<p>A plain paragraph.</p>", "<p class=\"note\">A note paragraph.</p>", "<p class=\"note\" id=\"winner\">The winner.</p>"], "Rules"),
   "hint": "Write #winner { color: gold; }. An id rule beats the class rule and the tag rule.",
   "checks": [rule("#winner", "color", "gold"),
              shows("#winner", "color", "gold", "The winner paragraph is gold", "The winner paragraph is not gold yet."),
              shows("p.note:not(#winner)", "color", "green", "The other note paragraph is still green", "The other note paragraph must stay green. Only the winner is gold."),
              shows("p:not(.note)", "color", "blue", "The plain paragraph is still blue", "The plain paragraph must stay blue."), VALID],
   "solution": page(["p {", "  color: blue;", "}", ".note {", "  color: green;", "}", "#winner {", "  color: gold;", "}"], ["<p>A plain paragraph.</p>", "<p class=\"note\">A note paragraph.</p>", "<p class=\"note\" id=\"winner\">The winner.</p>"], "Rules")},
 ]})

# ---------- Lesson 7: quiz and project ----------
lessons.append({"id": "section-3-quiz-and-project", "title": "Section 3 Quiz and Project",
 "summary": "Check what you know about classes, ids, div and span, then build a page of fact cards.",
 "certificate": False,
 "steps": [
  {"type": "learn", "title": "Section 3 review",
   "html": "<p>Time to check what you have learned in Section 3.</p><ol><li>Answer six quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: a page of fact cards.</li></ol><p>Look at the picture to remember which rule wins.</p>",
   "image": img("html2-specificity", ALT["specificity"]),
   "remember": REM[7]},
  {"type": "quiz", "ask": "Which selector styles every tag with the class <code>warning</code>?",
   "options": [".warning", "#warning", "warning", "<warning>"], "answer": 0,
   "explain": "A class selector is a dot and the class name. A hash sign is for an id, and a name alone is for a tag."},
  {"type": "quiz", "ask": "True or false? You can use the same id on many tags on one page.",
   "options": ["True", "False"], "answer": 1,
   "explain": "An id must be used once on a page. Use a class for tags that share a look."},
  {"type": "quiz", "ask": "Which tag groups a heading and a paragraph into one box?",
   "options": ["div", "span", "br", "li"], "answer": 0,
   "explain": "A div groups tags. A span is for words inside a tag."},
  {"type": "quiz", "predict": True, "ask": "Predict what the page shows. Choose your answer, then run it to check.",
   "code": L("<style>", "  .big { font-size: 28px; }", "  span { color: red; }", "</style>", "<p>A <span class=\"big\">big</span> day</p>"),
   "options": ["The word big is red and large, and the line stays in one piece", "The whole sentence is red", "The word big is large but black", "Nothing changes"], "answer": 0,
   "explain": "The span has the class big, so it is large. The rule for span makes it red. The span stays in the line, and the rest of the sentence is plain."},
  {"type": "quiz", "ask": "A paragraph has a tag rule, a class rule and an id rule, and each one sets a different colour. Which colour shows?",
   "options": ["The colour from the id rule", "The colour from the class rule", "The colour from the tag rule", "The colour from the rule written last"], "answer": 0,
   "explain": "The id rule is the strongest. Order only decides between rules of equal strength."},
  {"type": "quiz", "ask": "What is wrong with <code>&lt;p class=\".note\"&gt;</code>?",
   "options": ["The dot belongs in the CSS only", "Nothing is wrong", "A class needs a hash sign", "A p tag cannot have a class"], "answer": 0,
   "explain": "In HTML write the class name without a dot. The dot is part of the CSS selector <code>.note</code>."},
  {"type": "fill", "ask": "Complete the class rule and the div that uses it.",
   "code": L("[[.card]] {", "  background-color: lightblue[[;]]", "}", "", "<[[div]] class=\"card\">", "  <p>Hello</p>", "</div>"),
   "extra": [".", "#card", "<span>"],
   "explain": "A class selector starts with a dot. A declaration ends with a semicolon. A box around tags is a div."},
  {"type": "fill", "ask": "Complete the rules and give the paragraph two classes.",
   "code": L("[[.note]] {", "  color: red;", "}", ".big {", "  font-size: 30px;", "}", "", "<p class=\"[[note]] [[big]]\">Fire!</p>"),
   "extra": ["#note", ","],
   "explain": "The selector has a dot. The HTML has no dot, and the class names are separated by a space."},
  {"type": "code", "title": "Project: fact cards", "project": True,
   "html": "<p>Turn this plain page of animal facts into three <strong>fact cards</strong>.</p><ul><li>Put each animal's <strong>heading and paragraph</strong> in a <code>div</code> with the class <code>card</code>.</li><li>Write a <code>.card</code> rule with a <strong>background colour</strong>.</li><li>In each paragraph, wrap the key number or word in a <code>span</code> with the class <code>key</code>. Write a <code>.key</code> rule that makes it <strong>bold</strong>.</li><li>Give the <strong>third card</strong> the id <code>star</code>, and write a <code>#star</code> rule with a <strong>different background colour</strong>. It keeps the class <code>card</code> too.</li><li>Use <strong>no style attributes</strong>.</li></ul><p><strong>Extra challenge:</strong> add a colour for the <code>h2</code> headings.</p>",
   "starter": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Animal facts</title>", "    <style>", "      /* Write your rules here */", "    </style>", "  </head>", "  <body>",
               "    <h1>Amazing animal facts</h1>", "    <h2>Octopus</h2>", "    <p>An octopus has three hearts.</p>", "    <h2>Giraffe</h2>", "    <p>A giraffe's tongue is about 45 centimetres long.</p>",
               "    <h2>Owl</h2>", "    <p>An owl can turn its head about 270 degrees.</p>", "  </body>", "</html>"],
   "hint": "Wrap each h2 and p in <div class=\"card\"> ... </div>. Put <span class=\"key\">three</span> around the key words. Add id=\"star\" to the third div, next to its class. Then write .card, .key and #star rules.",
   "checks": [NO_STYLE_ATTR,
              cnt("div.card", "There are three cards", "Make three divs with <code>class=\"card\"</code>.", min=3),
              cnt("div.card h2", "Each card has a heading", "Put each animal's h2 inside its card.", min=3),
              cnt("div.card p", "Each card has a paragraph", "Put each animal's paragraph inside its card.", min=3),
              rule(".card", "background-color"),
              changed("div.card", "background-color", "The cards really show a background colour", "The cards have no background colour yet.", count=3),
              cnt("p span.key", "Each fact has a key word in a span", "Wrap a key word or number in <code>&lt;span class=\"key\"&gt;</code> in each paragraph.", min=3),
              rule(".key", "font-weight", "bold"),
              attr("div.card", "id", "star", "The third card has the id star", "Add <code>id=\"star\"</code> to the third div. It keeps <code>class=\"card\"</code>."),
              rule("#star", "background-color"),
              cnt("h1", "Keeps the main title", "Keep the h1 title.", min=1),
              VALID],
   "solution": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Animal facts</title>", "    <style>", "      .card {", "        background-color: lightcyan;", "        padding: 10px;", "      }",
                "      .key {", "        font-weight: bold;", "      }", "      #star {", "        background-color: gold;", "      }", "      h2 {", "        color: navy;", "      }", "    </style>", "  </head>", "  <body>",
                "    <h1>Amazing animal facts</h1>",
                "    <div class=\"card\">", "      <h2>Octopus</h2>", "      <p>An octopus has <span class=\"key\">three</span> hearts.</p>", "    </div>",
                "    <div class=\"card\">", "      <h2>Giraffe</h2>", "      <p>A giraffe's tongue is about <span class=\"key\">45 centimetres</span> long.</p>", "    </div>",
                "    <div class=\"card\" id=\"star\">", "      <h2>Owl</h2>", "      <p>An owl can turn its head about <span class=\"key\">270 degrees</span>.</p>", "    </div>",
                "  </body>", "</html>"]},
 ]})

for l in lessons:
    for s in l["steps"]:
        for c in s.get("checks", []):
            if c.get("text") == "":
                del c["text"]
    l.pop("certificate", None)
if __name__ == "__main__":
    json.dump({"lessons": lessons}, open(C2 / "section-3.json", "w"), indent=1, ensure_ascii=False)
    open(C2 / "section-3.json", "a").write("\n")
    print("lessons", len(lessons))
