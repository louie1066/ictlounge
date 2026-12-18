"""Builds content/html-course-2/notes-3.json (Section 3 notes; key word cards and alt text come from make_html2_section3.py).
Run: python3 scripts/make_html2_notes3.py"""
import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from make_html2_section3 import T, ALT, C2, L, page   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], "say": T[n]["say"]} for n in names]


def im(name):
    return {"src": f"html-course-2/{name}.svg", "alt": ALT[{"html2-class-some": "classsome", "html2-class-vs-style": "classvsstyle", "html2-class-several": "several",
                                                           "html2-div-box": "divbox", "html2-span-line": "spanline", "html2-id-one": "idone",
                                                           "html2-specificity": "specificity"}[name]]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


concepts = [
 {"id": "classes", "lesson": "classes", "title": "Classes",
  "intro": "<p>A style rule such as <code>p { }</code> styles every tag of one kind. A <strong>class</strong> lets you style only some tags. You choose a name, add it to the tags with the <code>class</code> attribute, and write a rule with a dot and the name, called a <strong>class selector</strong>. Tags that share a look should share a class, because one edit then changes them all. A <strong>tag and class selector</strong> such as <code>p.note</code> picks only that tag with that class. A tag can have <strong>several classes</strong>, separated by spaces.</p>",
  "terms": terms("class", "Class selector", "Tag and class selector", "Several classes"),
  "steps": ["Decide which tags should look the same. Choose a class name that says what they are for, such as <code>warning</code>.",
            "Add <code>class=\"warning\"</code> to each of those tags. Do not type a dot in the HTML.",
            "In the style block, write the rule with a dot: <code>.warning { }</code>.",
            "Add the declarations you want, such as a colour and a weight.",
            "To mix looks, give a tag a second class: <code>class=\"warning big\"</code>.",
            "Press Run. Only the tags with the class are styled."],
  "images": [im("html2-class-some"), im("html2-class-vs-style"), im("html2-class-several")],
  "example": {"title": "a school notice", "intro": "<p>Click <strong>Try it</strong>. Then give the last paragraph the class <code>important</code> and press Run.</p>",
              "code": page([".important {", "  color: crimson;", "  font-weight: bold;", "}", ".big {", "  font-size: 26px;", "}"],
                           ["<h1>School notice</h1>", "<p>The library is open at lunch.</p>", "<p class=\"important\">The gate closes at four.</p>", "<p class=\"important big\">No bikes in the playground.</p>", "<p>Have a good week.</p>"], "Notice"),
              "explain": ["Two paragraphs have the class important, so they are crimson and bold.", "The third paragraph has two classes, so it is also big.", "The other paragraphs have no class and stay plain."]},
  "mistakes": [
    {"wrong": "<p class=\".note\">Hello</p>", "why": "The dot belongs in the CSS only. In HTML the class name has no dot. Check your code points to this.", "right": "<p class=\"note\">Hello</p>"},
    {"wrong": "note {\n  color: red;\n}", "why": "Without a dot, the browser looks for a tag called note. A class selector needs a dot.", "right": ".note {\n  color: red;\n}"},
    {"wrong": "<p class=\"note, big\">Hello</p>", "why": "The comma becomes part of the first name, so the class is not note. Separate class names with a space.", "right": "<p class=\"note big\">Hello</p>"}],
  "practice": [
    {"level": "Easy", "title": "Sale items", "task": "<p>Give the two sale items the class <code>sale</code>. Write a rule that makes them red.</p>",
     "starter": page([""], ["<h1>Shop</h1>", "<ul>", "  <li>Pencil</li>", "  <li>Ruler (sale)</li>", "  <li>Eraser</li>", "  <li>Sharpener (sale)</li>", "</ul>"], "Shop"),
     "solution": page([".sale {", "  color: red;", "}"], ["<h1>Shop</h1>", "<ul>", "  <li>Pencil</li>", "  <li class=\"sale\">Ruler (sale)</li>", "  <li>Eraser</li>", "  <li class=\"sale\">Sharpener (sale)</li>", "</ul>"], "Shop"),
     "explain": pts("A class can be used on any tag, even an li.", "The rule starts with a dot. The HTML does not.")},
    {"level": "Medium", "title": "Replace the styles", "task": "<p>Delete the style attributes. Use one class called <code>fact</code> for the three paragraphs.</p>",
     "starter": page([""], ["<p style=\"color: teal; font-style: italic\">Honey never goes bad.</p>", "<p style=\"color: teal; font-style: italic\">A day on Venus is longer than its year.</p>", "<p style=\"color: teal; font-style: italic\">Octopuses have three hearts.</p>"], "Facts"),
     "solution": page([".fact {", "  color: teal;", "  font-style: italic;", "}"], ["<p class=\"fact\">Honey never goes bad.</p>", "<p class=\"fact\">A day on Venus is longer than its year.</p>", "<p class=\"fact\">Octopuses have three hearts.</p>"], "Facts"),
     "explain": pts("One rule now does the work of three styles.", "To change the colour later, you edit one line.")},
    {"level": "Challenge", "title": "Two classes together", "task": "<p>Make two classes: <code>new</code> (bold) and <code>sale</code> (red). Give the second item both classes, the first only <code>new</code> and the third only <code>sale</code>.</p>",
     "starter": page([""], ["<ul>", "  <li>Notebook</li>", "  <li>Backpack</li>", "  <li>Lunch box</li>", "</ul>"], "Shop"),
     "solution": page([".new {", "  font-weight: bold;", "}", ".sale {", "  color: red;", "}"], ["<ul>", "  <li class=\"new\">Notebook</li>", "  <li class=\"new sale\">Backpack</li>", "  <li class=\"sale\">Lunch box</li>", "</ul>"], "Shop"),
     "explain": pts("The Backpack gets the rules of both classes.", "Separate the two names with a space.")}]},
 {"id": "div-span", "lesson": "div-boxes", "title": "div and span",
  "intro": "<p>A <strong>div</strong> is a box that groups tags, so one class can style the whole group. It is a <strong>block</strong> tag: it starts on a new line and takes the full width. A <strong>span</strong> wraps a few words inside a line. It is an <strong>inline</strong> tag: it stays in the line of text. Neither one has a look of its own. They only give you something to put a class on. Use a div for a group of tags, and a span for words inside a tag.</p>",
  "terms": terms("div", "Block", "span", "Inline"),
  "steps": ["Decide what you are grouping. Several tags that belong together need a div. A few words in a sentence need a span.",
            "Write the opening tag with a class, such as <code>&lt;div class=\"card\"&gt;</code>.",
            "Put the tags or words inside, then write the closing tag, <code>&lt;/div&gt;</code> or <code>&lt;/span&gt;</code>.",
            "In the style block, write a rule for the class.",
            "Indent the tags inside a div so you can see where the box starts and ends.",
            "Press Run and check that no box is inside another box by mistake."],
  "images": [im("html2-div-box"), im("html2-span-line")],
  "example": {"title": "a recipe card", "intro": "<p>Click <strong>Try it</strong>. Then wrap the word <code>oven</code> in a span with the class <code>amount</code> and press Run.</p>",
              "code": page([".card {", "  background-color: lightyellow;", "  padding: 10px;", "}", ".amount {", "  font-weight: bold;", "  color: darkgreen;", "}"],
                           ["<div class=\"card\">", "  <h2>Toast</h2>", "  <p>Use <span class=\"amount\">2 slices</span> of bread.</p>", "  <p>Cook for <span class=\"amount\">3 minutes</span> in the oven.</p>", "</div>"], "Recipe"),
              "explain": ["The div is one yellow box around the heading and both paragraphs.", "Each span marks a few words, and the sentence stays in one line.", "The text settings of the spans are only for the marked words."]},
  "mistakes": [
    {"wrong": "<div class=\"card\">\n  <p>Maths</p>\n<div class=\"card\">\n  <p>Art</p>\n</div>", "why": "The first div is never closed, so the second card ends up inside it. Check your code points to this.", "right": "<div class=\"card\">\n  <p>Maths</p>\n</div>\n<div class=\"card\">\n  <p>Art</p>\n</div>"},
    {"wrong": "<p>The tea is <div class=\"hot\">hot</div> now.</p>", "why": "A div starts a new line, so the sentence breaks into pieces. Use a span for words inside a line.", "right": "<p>The tea is <span class=\"hot\">hot</span> now.</p>"},
    {"wrong": "<span class=\"card\">\n  <h2>Cats</h2>\n  <p>They purr.</p>\n</span>", "why": "A span is for words inside a line. To group a heading and a paragraph, use a div.", "right": "<div class=\"card\">\n  <h2>Cats</h2>\n  <p>They purr.</p>\n</div>"}],
  "practice": [
    {"level": "Easy", "title": "A box around two tags", "task": "<p>Put the heading and the paragraph in a div with the class <code>box</code>. Give the box a light blue background.</p>",
     "starter": page([""], ["<h2>Tip of the day</h2>", "<p>Drink water before class.</p>"], "Tip"),
     "solution": page([".box {", "  background-color: lightblue;", "}"], ["<div class=\"box\">", "  <h2>Tip of the day</h2>", "  <p>Drink water before class.</p>", "</div>"], "Tip"),
     "explain": pts("The div has no look of its own. The class gives it the colour.")},
    {"level": "Medium", "title": "Keep the sentence together", "task": "<p>The words <strong>big sale</strong> jump to a new line. Fix the tags so the sentence stays in one line.</p>",
     "starter": page([".hot {", "  color: red;", "  font-weight: bold;", "}"], ["<p>Today there is a <div class=\"hot\">big sale</div> in the shop.</p>"], "Sale"),
     "solution": page([".hot {", "  color: red;", "  font-weight: bold;", "}"], ["<p>Today there is a <span class=\"hot\">big sale</span> in the shop.</p>"], "Sale"),
     "explain": pts("A span stays in the line. A div does not.")},
    {"level": "Challenge", "title": "Two score cards", "task": "<p>Make two cards, one for each team, each in a div with the class <code>card</code>. In each card, mark the score with a span with the class <code>score</code> and make it bold.</p>",
     "starter": page([""], ["<h2>Red team</h2>", "<p>Final score: 12</p>", "<h2>Blue team</h2>", "<p>Final score: 9</p>"], "Scores"),
     "solution": page([".card {", "  background-color: lavender;", "}", ".score {", "  font-weight: bold;", "}"], ["<div class=\"card\">", "  <h2>Red team</h2>", "  <p>Final score: <span class=\"score\">12</span></p>", "</div>", "<div class=\"card\">", "  <h2>Blue team</h2>", "  <p>Final score: <span class=\"score\">9</span></p>", "</div>"], "Scores"),
     "explain": pts("The div groups the heading and the paragraph.", "The span marks only the number.", "Your background colour will be different. That is fine.")}]},
 {"id": "ids", "lesson": "ids", "title": "ids",
  "intro": "<p>An <strong>id</strong> is a name that picks one tag on the page. Each id is used only once. The <strong>id selector</strong> starts with a hash sign: <code>#title</code>. Use an id for the one special tag, such as the main title, and a class for tags that share a look. You also used ids in Course 1: a bookmark link jumps to the tag with that id, which works because the id is unique.</p>",
  "terms": terms("id", "id selector"),
  "steps": ["Pick the one tag that is special, such as the h1.",
            "Add <code>id=\"title\"</code> to the tag. Do not type a hash sign in the HTML.",
            "In the style block, write <code>#title { }</code> with a hash sign.",
            "Add the declarations for that tag.",
            "Check that no other tag uses the same id. If you need the same look on more tags, use a class.",
            "Press Run and look at the tag."],
  "images": [im("html2-id-one")],
  "example": {"title": "a page title", "intro": "<p>Click <strong>Try it</strong>. Then change the colour in the <code>#title</code> rule and press Run.</p>",
              "code": page(["#title {", "  color: darkblue;", "  text-align: center;", "}", ".fact {", "  font-style: italic;", "}"],
                           ["<h1 id=\"title\">Sea Life</h1>", "<p class=\"fact\">Dolphins sleep with half their brain awake.</p>", "<p class=\"fact\">A sea star has no brain.</p>"], "Sea"),
              "explain": ["The h1 is the only tag with the id title.", "The two facts share a class, because they share a look.", "The hash sign is in the CSS. The id attribute has no hash."]},
  "mistakes": [
    {"wrong": "<h1 id=\"#title\">Zoo</h1>", "why": "The hash sign belongs in the CSS only. In HTML the id name has no hash. Check your code points to this.", "right": "<h1 id=\"title\">Zoo</h1>"},
    {"wrong": "<p id=\"warn\">Wet floor</p>\n<p id=\"warn\">No running</p>", "why": "An id must be used once on a page. Use a class when tags share a look.", "right": "<p class=\"warn\">Wet floor</p>\n<p class=\"warn\">No running</p>"},
    {"wrong": ".title {\n  color: navy;\n}\n\n<h1 id=\"title\">Zoo</h1>", "why": "A dot picks a class, but the tag has an id. Use a hash sign for an id.", "right": "#title {\n  color: navy;\n}\n\n<h1 id=\"title\">Zoo</h1>"}],
  "practice": [
    {"level": "Easy", "title": "The one title", "task": "<p>Give the h1 the id <code>title</code>. Write a <code>#title</code> rule that makes it dark green.</p>",
     "starter": page([""], ["<h1>Garden Club</h1>", "<p>We meet in the garden.</p>"], "Garden"),
     "solution": page(["#title {", "  color: darkgreen;", "}"], ["<h1 id=\"title\">Garden Club</h1>", "<p>We meet in the garden.</p>"], "Garden"),
     "explain": pts("Your colour can be different. That is fine.")},
    {"level": "Medium", "title": "Too many ids", "task": "<p>Two tags share the id <code>tip</code>. Change them to a class called <code>tip</code>.</p>",
     "starter": page(["#tip {", "  color: teal;", "}"], ["<p id=\"tip\">Read the question twice.</p>", "<p id=\"tip\">Check your work.</p>"], "Tips"),
     "solution": page([".tip {", "  color: teal;", "}"], ["<p class=\"tip\">Read the question twice.</p>", "<p class=\"tip\">Check your work.</p>"], "Tips"),
     "explain": pts("Change both the rule and the tags: a dot for the rule, class for the tags.")},
    {"level": "Challenge", "title": "One id, one class", "task": "<p>Give the heading the id <code>main</code> and centre it. Give the two paragraphs a class called <code>note</code> and make them italic.</p>",
     "starter": page([""], ["<h1>Weather today</h1>", "<p>Morning: sunny.</p>", "<p>Evening: rain.</p>"], "Weather"),
     "solution": page(["#main {", "  text-align: center;", "}", ".note {", "  font-style: italic;", "}"], ["<h1 id=\"main\">Weather today</h1>", "<p class=\"note\">Morning: sunny.</p>", "<p class=\"note\">Evening: rain.</p>"], "Weather"),
     "explain": pts("An id for the one special tag. A class for tags that share a look.")}]},
 {"id": "specificity", "lesson": "which-rule-wins", "title": "Which rule wins?",
  "intro": "<p>When two rules set the same property on the same tag, the browser uses the <strong>stronger</strong> one. The strength is called <strong>specificity</strong>. An id rule is stronger than a class rule, and a class rule is stronger than a tag rule. A rule that names more things is stronger, so <code>p.note</code> beats <code>.note</code>. Position only decides between rules of equal strength: then the rule lower down wins.</p>",
  "terms": terms("Specificity"),
  "steps": ["Find every rule that picks the tag and sets the property that looks wrong.",
            "Rank them: id first, then class, then tag.",
            "The strongest rule wins. If two have the same strength, the lower one wins.",
            "To change the result, edit the winning rule, or write a rule that is stronger.",
            "Do not move rules up and down to fix a clash between different strengths. It will not help.",
            "Press Run to check the new look."],
  "images": [im("html2-specificity")],
  "example": {"title": "three rules, one paragraph", "intro": "<p>Click <strong>Try it</strong>. Delete the <code>#winner</code> rule and press Run. Then delete the <code>.note</code> rule and press Run again.</p>",
              "code": page(["p {", "  color: blue;", "}", ".note {", "  color: green;", "}", "#winner {", "  color: purple;", "}"],
                           ["<p>Only the p rule: blue.</p>", "<p class=\"note\">The class rule beats the p rule: green.</p>", "<p class=\"note\" id=\"winner\">The id rule beats both: purple.</p>"], "Rules"),
              "explain": ["The last paragraph matches all three rules, and the id rule is the strongest.", "Without the id rule, the class rule would win.", "Without the class rule, the p rule would win."]},
  "mistakes": [
    {"wrong": "#intro {\n  color: blue;\n}\np {\n  color: red;\n}\n\n<p id=\"intro\">Hello</p>", "why": "You may expect red, because the p rule is lower. But the id rule is stronger, so the text stays blue.", "right": "#intro {\n  color: red;\n}\n\n<p id=\"intro\">Hello</p>"},
    {"wrong": "p.note {\n  color: red;\n}\n.note {\n  color: green;\n}\n\n<p class=\"note\">Hello</p>", "why": "p.note names a tag and a class, so it is stronger than .note alone. The text stays red even though the green rule is lower.", "right": ".note {\n  color: green;\n}\n\n<p class=\"note\">Hello</p>"},
    {"wrong": ".note {\n  color: green;\n}\n\n<p class=\"notes\">Hello</p>", "why": "The class name in the tag is notes, but the rule is for note. The names must match exactly, so no rule applies.", "right": ".note {\n  color: green;\n}\n\n<p class=\"note\">Hello</p>"}],
  "practice": [
    {"level": "Easy", "title": "Make it purple", "task": "<p>The last paragraph has an id. Add one rule so that only that paragraph is purple.</p>",
     "starter": page(["p {", "  color: blue;", "}", ".note {", "  color: green;", "}"], ["<p>Plain.</p>", "<p class=\"note\">Class.</p>", "<p class=\"note\" id=\"last\">The last one.</p>"], "Colours"),
     "solution": page(["p {", "  color: blue;", "}", ".note {", "  color: green;", "}", "#last {", "  color: purple;", "}"], ["<p>Plain.</p>", "<p class=\"note\">Class.</p>", "<p class=\"note\" id=\"last\">The last one.</p>"], "Colours"),
     "explain": pts("The id rule is stronger than the class and tag rules.")},
    {"level": "Medium", "title": "Why is it blue?", "task": "<p>The paragraph should be orange, but it is blue. Fix the page.</p>",
     "starter": page([".alert {", "  color: orange;", "}", "#msg {", "  color: blue;", "}"], ["<p id=\"msg\" class=\"alert\">Fire drill at noon.</p>"], "Alert"),
     "solution": page([".alert {", "  color: orange;", "}", "#msg {", "  font-weight: bold;", "}"], ["<p id=\"msg\" class=\"alert\">Fire drill at noon.</p>"], "Alert"),
     "explain": pts("The id rule was stronger than the class rule.", "You could also change blue to orange in the id rule.")},
    {"level": "Challenge", "title": "One special item", "task": "<p>All list items share the class <code>item</code> with a light grey background. Make only the item with the id <code>sale</code> red and bold.</p>",
     "starter": page([".item {", "  background-color: lightgrey;", "  color: black;", "}"], ["<ul>", "  <li class=\"item\">Pens</li>", "  <li class=\"item\" id=\"sale\">Paper</li>", "  <li class=\"item\">Glue</li>", "</ul>"], "Items"),
     "solution": page([".item {", "  background-color: lightgrey;", "  color: black;", "}", "#sale {", "  color: red;", "  font-weight: bold;", "}"], ["<ul>", "  <li class=\"item\">Pens</li>", "  <li class=\"item\" id=\"sale\">Paper</li>", "  <li class=\"item\">Glue</li>", "</ul>"], "Items"),
     "explain": pts("The id rule beats the class rule for that one item.", "The other items keep the class look.")}]},
]
notes = {"title": "Section 3 Notes: Classes, ids, div and span",
         "summary": "Detailed notes for Section 3 of HTML and CSS Advanced: classes and class selectors, using a tag and a class together, several classes, div and span, ids, and which rule wins, with diagrams, worked examples, common mistakes and practice tasks.",
         "concepts": concepts}
json.dump(notes, open(C2 / "notes-3.json", "w"), indent=1, ensure_ascii=False)
open(C2 / "notes-3.json", "a").write("\n")
print("concepts", len(concepts))
