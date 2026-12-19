"""Builds content/css-course/section-2.json (CSS Basic, Section 2 Selectors). Run: python3 scripts/make_css_section2.py
Diagrams come from scripts/make_css_diagrams.py (section_2). Notes: scripts/make_css_notes2.py reuses T2, ALT2, REM2 and the helpers here.

Same data model as Section 1 (scripts/make_css_section1.py): "starter" / "code" / "solution" is index.html (locked in the editor unless
"unlock": true) and "files" / "solution_files" hold styles.css. Code lines stay at about 30 characters (phone width)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import re
from make_css_section1 import CC, CSS, VALID, L, css, img, readable, rule, shows   # noqa: E402
from make_css_section1 import page as _page   # noqa: E402

_ELEM = re.compile(r"^(\s*)(<(\w+)(?:\s[^>]*)?>)([^<]*)(</\3>)$")


def page(body, title="My page", link=True):
    """Like Section 1's page(), but an element that would run past 30 characters once indented goes on three lines
    (open tag, text, close tag), so it fits a phone."""
    out = []
    for line in body:
        m = _ELEM.match(line)
        if m and len("    " + line) > 30 and m.group(4).strip():
            ind = m.group(1)
            out += [ind + m.group(2), ind + "  " + m.group(4), ind + m.group(5)]
        else:
            out.append(line)
    return _page(out, title, link)


def shows_n(sel, prop, value, label, fail, count):
    """computed check: at least `count` elements picked by sel really show it."""
    c = shows(sel, prop, value, label, fail)
    c["count"] = count
    return c


def has_el(sel, label, fail, min_=1, max_=None):
    c = {"type": "has", "selector": sel, "min": min_, "label": label, "fail": fail}
    if max_ is not None:
        c["max"] = max_
    return c


def pattern(pat, label, fail):
    """code_has on styles.css (CSS comments are ignored)."""
    return {"type": "code_has", "file": CSS, "pattern": pat, "label": label, "fail": fail}


ALT2 = {
    "tag": "The rule p { color: blue; } in styles.css, and the page it makes: a black heading Pets and three paragraphs, Dogs bark, Cats purr and Fish swim, all in blue. A tag selector picks every element of that kind. The h1 is a different tag, so it is not changed.",
    "group": "Two ways to style h1 and h2 the same. On the left, two rules: h1 color navy and h2 color navy. On the right, one rule with a comma between the selectors: h1, h2 color navy. Both give navy headings. A comma lets selectors share one rule, so you write it once.",
    "class": "A class selector. The HTML has three paragraphs: Milk and Eggs have class=note, and Bread has no class. The rule .note color red, with a dot before the class name, makes Milk and Eggs red and leaves Bread black. Many elements can share one class.",
    "id": "An id selector. The HTML has a heading with id=top and a paragraph. The rule #top color red, with a hash sign before the id, makes only the heading red. An id names one element only, so use each id once on a page.",
    "descendant": "A descendant selector. The rule nav a color red has a space between nav and a, which means a inside nav. The links Home and About are inside the nav, so they are red. The link Contact is outside the nav, so it is not changed.",
    "star": "The universal selector. The rule * color navy picks every element on the page, so the heading, the paragraphs, the link and the list item are all navy. Use it for something you want everywhere. A rule that is more exact still wins.",
    "ladder": "The specificity ladder, from weaker to stronger: a tag selector such as p is weakest, a class selector such as .note is stronger, and an id selector such as #top is strongest. If two rules are equally strong, the later rule wins.",
}

T2 = {
    "Tag selector": {"word": "Tag selector", "say": "Picks every element of one kind, using its tag name.", "eg": "p { color: blue; }", "mark": "p"},
    "Selector list": {"word": "Selector list", "say": "Several selectors with commas between them. They share one rule.", "eg": "h1, h2 { color: navy; }", "mark": "h1, h2"},
    "Class": {"word": "Class", "say": "A name you give to some elements in the HTML.", "eg": "<p class=\"note\">", "mark": "class=\"note\""},
    "Class selector": {"word": "Class selector", "say": "A dot and the class name. Picks every element with that class.", "eg": ".note { color: red; }", "mark": ".note"},
    "id": {"word": "id", "say": "A name for one element. Use each id once on a page.", "eg": "<h1 id=\"top\">", "mark": "id=\"top\""},
    "id selector": {"word": "id selector", "say": "A hash sign and the id. Picks that one element.", "eg": "#top { color: red; }", "mark": "#top"},
    "Descendant selector": {"word": "Descendant selector", "say": "Two selectors with a space between. Picks elements inside another element.", "eg": "nav a { color: red; }", "mark": "nav a"},
    "Universal selector": {"word": "Universal selector", "say": "A star. Picks every element on the page.", "eg": "* { color: navy; }", "mark": "*"},
    "Specificity": {"word": "Specificity", "say": "How exactly a selector picks an element. The more exact rule wins.", "eg": "#top beats .note beats p", "mark": "#top"},
    "Conflict": {"word": "Conflict", "say": "Two rules that give one element different values for the same property.", "eg": "p { color: red; } .note { color: blue; }", "mark": "red"},
}

REM2 = {
    1: ["A tag selector is just the tag name, with no angle brackets.",
        "It styles every element of that kind on the page."],
    2: ["Put commas between selectors to share one rule.",
        "Grouping saves you from writing the same declarations twice."],
    3: ["Add <code>class=\"name\"</code> in the HTML. In CSS, write a dot and the name: <code>.name</code>.",
        "Many elements can share one class, and one element can have several classes."],
    4: ["Write <code>#name</code> in CSS to pick the element with <code>id=\"name\"</code>.",
        "An id belongs to one element only, so use each id once on a page."],
    5: ["A space between two selectors means \"inside\".",
        "<code>nav a</code> styles only the links inside the nav, not every link on the page."],
    6: ["<code>*</code> picks every element, so use it for things you want everywhere.",
        "A more exact selector can still beat <code>*</code>."],
    7: ["The more exact selector wins: a tag loses to a class, and a class loses to an id.",
        "If two rules are equally exact, the later one wins."],
    8: ["Choose the simplest selector that picks what you want.",
        "Compare your page with the Goal, then fix the CSS until they match."],
}

lessons = []

# ---------- Lesson 1: tag selectors ----------
PETS = page(["<h1>Pets</h1>", "<p>Dogs bark.</p>", "<p>Cats purr.</p>", "<p>Fish swim.</p>"], "Pets")
lessons.append({"id": "tag-selectors", "title": "Tag Selectors",
 "summary": "Use a tag selector to style every element of one kind at once.",
 "steps": [
  {"type": "learn", "title": "One rule, many elements",
   "html": "<p>The part of a rule before the curly brackets is the <strong>selector</strong>. It picks which elements to style.</p>"
           "<p>The simplest selector is a tag name. A <strong>tag selector</strong> picks every element of that kind on the page.</p><!--term-->"
           "<p>The rule <code>p { color: blue; }</code> styles every paragraph. It does not matter if the page has three paragraphs or thirty.</p>",
   "terms": [T2["Tag selector"]],
   "image": img("css-tag-selector", ALT2["tag"]),
   "code": PETS,
   "files": css("p { color: blue; }"),
   "after": "<ul><li>Try it. All three paragraphs are blue. The h1 is not, because it is a different tag.</li>"
            "<li>Change <code>p</code> to <code>h1</code> and press Run. Now only the heading is blue.</li></ul>",
   "cheat": [{"code": "p { color: blue; }", "say": "A tag selector. It styles every paragraph."}]},
  {"type": "quiz", "ask": "Which selector picks every paragraph on the page?",
   "options": ["p", "<p>", "paragraph", "all-p"], "answer": 0,
   "explain": "A tag selector is the tag name, with no angle brackets. paragraph and all-p are not HTML tags, so they pick nothing."},
  {"type": "learn", "title": "A rule for each kind of tag",
   "html": "<p>Write one tag selector for each kind of element you want to style. Each rule only changes the tag it names.</p>"
           "<p>Lists work the same way. The rule <code>li { color: purple; }</code> styles every list item.</p>",
   "code": page(["<h1>Shopping</h1>", "<p>We need:</p>", "<ul>", "  <li>Milk</li>", "  <li>Eggs</li>", "</ul>"], "Shopping"),
   "files": css("h1 { color: navy; }", "p { color: green; }", "li { color: purple; }"),
   "after": "<ul><li>Try it. Each kind of tag has its own colour.</li><li>Delete the li rule and press Run. The list goes back to black.</li></ul>",
   "cheat": [{"code": "li { color: purple; }", "say": "A tag selector for every list item."}],
   "remember": REM2[1]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(["<h1>Fruit</h1>", "<p>Apples are red.</p>", "<p>Pears are green.</p>"], "Fruit"),
   "files": css("p { color: red; }"),
   "options": ["A black heading and two red paragraphs", "A red heading and two red paragraphs", "A black heading and one red paragraph", "Two red paragraphs and one red heading"], "answer": 0,
   "explain": "The selector p picks every paragraph, so both are red. The h1 is a different tag, so it stays black."},
  {"type": "fill", "ask": "Complete the rule so every h2 is purple.",
   "code": L("[[h2]] {", "  [[color]]: purple;", "}"),
   "extra": ["<h2>", "colour", "h1"],
   "explain": "The tag selector is the tag name without angle brackets. color is the property for text colour."},
  {"type": "code", "title": "Spot the bug: angle brackets",
   "html": "<p>The paragraphs should be green, but they stay black. Press <strong>Check your code</strong> to see why, then fix the selector.</p>",
   "starter": page(["<h1>Farm</h1>", "<p>Cows moo.</p>", "<p>Pigs oink.</p>"], "Farm"),
   "files": css("<p> { color: green; }"),
   "hint": "A tag selector has no angle brackets. Change <p> to p.",
   "checks": [rule("p", "color", "green"), shows_n("p", "color", "green", "Both paragraphs are green", "The paragraphs are not green yet. Write the tag name with no angle brackets.", 2), VALID],
   "solution": page(["<h1>Farm</h1>", "<p>Cows moo.</p>", "<p>Pigs oink.</p>"], "Farm"),
   "solution_files": css("p { color: green; }")},
  {"type": "code", "title": "Your turn: three tags",
   "html": "<p>Write three rules in styles.css, one for each tag:</p><ul><li>one for the <strong>h1</strong></li><li>one for the <strong>p</strong></li><li>one for the <strong>li</strong></li></ul><p>Give each tag its own colour.</p>",
   "starter": page(["<h1>Zoo Day</h1>", "<p>We will see:</p>", "<ul>", "  <li>Lions</li>", "  <li>Seals</li>", "</ul>"], "Zoo Day"),
   "files": css(""),
   "hint": "Write h1 { color: navy; }, then p { color: green; }, then li { color: purple; }. Pick your own colours.",
   "checks": [rule("h1", "color"), rule("p", "color"), rule("li", "color"), VALID],
   "solution": page(["<h1>Zoo Day</h1>", "<p>We will see:</p>", "<ul>", "  <li>Lions</li>", "  <li>Seals</li>", "</ul>"], "Zoo Day"),
   "solution_files": css("h1 { color: navy; }", "p { color: green; }", "li { color: purple; }")},
 ]})

# ---------- Lesson 2: grouping ----------
HEADS = page(["<h1>Space Club</h1>", "<h2>When</h2>", "<p>Fridays at 4.</p>"], "Space Club")
lessons.append({"id": "grouping-selectors", "title": "Grouping Selectors",
 "summary": "Put commas between selectors so several kinds of element share one rule.",
 "steps": [
  {"type": "learn", "title": "Share one rule",
   "html": "<p>Sometimes two tags need the same style. You could write two rules, but it is quicker to write one.</p>"
           "<p>Put a comma between the selectors. This is a <strong>selector list</strong>. Every selector in the list gets the same style.</p><!--term-->",
   "terms": [T2["Selector list"]],
   "image": img("css-grouping", ALT2["group"]),
   "code": HEADS,
   "files": css("h1, h2 {", "  color: navy;", "}"),
   "after": "<ul><li>Try it. Both headings are navy. The paragraph is not, because it is not in the list.</li>"
            "<li>Add <code>, p</code> after <code>h2</code> and press Run. Now the paragraph is navy too.</li></ul>",
   "cheat": [{"code": "h1, h2 { color: navy; }", "say": "A selector list. Both tags share one rule."}]},
  {"type": "quiz", "ask": "What goes between the selectors in a selector list?",
   "options": ["A comma", "A space", "A semicolon", "A dot"], "answer": 0,
   "explain": "A comma separates the selectors. A space means something different, which you meet in a later lesson."},
  {"type": "learn", "title": "Shared style, then extras",
   "html": "<p>A group rule can hold many declarations. Every selector in the list gets all of them.</p>"
           "<p>You can also write a second rule for one tag, to add something extra. Put the shared rule first.</p>",
   "code": HEADS,
   "files": css("h1, h2 {", "  color: white;", "  background-color: teal;", "}", "h1 {", "  text-align: center;", "}"),
   "after": "<ul><li>Try it. Both headings are white on teal. Only the h1 is in the middle.</li>"
            "<li>The shared style is written once. The extra style is only written for the tag that needs it.</li></ul>",
   "cheat": [{"code": "h1, h2, h3 { color: navy; }", "say": "A list can have as many selectors as you like."}],
   "remember": REM2[2]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(["<h1>Menu</h1>", "<h2>Soup</h2>", "<p>Tomato soup.</p>"], "Menu"),
   "files": css("h1, p {", "  color: red;", "}"),
   "options": ["A red h1 and a red paragraph, and a black h2", "A red h1 and a red h2, and a black paragraph", "Everything is red", "Nothing is red, because of the comma"], "answer": 0,
   "explain": "The list names h1 and p, so those two are red. The h2 is not in the list, so it stays black."},
  {"type": "fill", "ask": "Complete the rule so the h1 and the h2 are both teal.",
   "code": L("h1[[,]] h2 [[{]]", "  color: teal;", "[[}]]"),
   "extra": [";", ".", "and"],
   "explain": "A comma goes between the two selectors. Then the curly brackets hold the declaration."},
  {"type": "code", "title": "Spot the bug: a missing comma",
   "html": "<p>Both headings should be teal, but nothing changes. Look at the selector, then fix it.</p>",
   "starter": page(["<h1>Rocks</h1>", "<h2>Kinds of rock</h2>", "<p>Rocks are hard.</p>"], "Rocks"),
   "files": css("h1 h2 {", "  color: teal;", "}"),
   "hint": "Put a comma between h1 and h2, so the rule starts h1, h2 {",
   "checks": [pattern("h1\\s*,\\s*h2\\s*\\{", "The rule has the selector list h1, h2", "Put a comma between <code>h1</code> and <code>h2</code>."),
              shows("h1", "color", "teal", "The h1 is teal", "The h1 is not teal yet. Fix the selector."),
              shows("h2", "color", "teal", "The h2 is teal", "The h2 is not teal yet. Fix the selector."), VALID],
   "solution": page(["<h1>Rocks</h1>", "<h2>Kinds of rock</h2>", "<p>Rocks are hard.</p>"], "Rocks"),
   "solution_files": css("h1, h2 {", "  color: teal;", "}")},
  {"type": "code", "title": "Your turn: one rule for three headings",
   "html": "<p>Write <strong>one</strong> rule with a selector list that styles the h1, the h2 and the h3. Give them:</p><ul><li>a text colour</li><li>a background colour</li></ul><p>Make the text easy to read on its background.</p>",
   "starter": page(["<h1>Bake Sale</h1>", "<h2>Cakes</h2>", "<h3>Prices</h3>", "<p>Everything is cheap.</p>"], "Bake Sale"),
   "files": css(""),
   "hint": "Write h1, h2, h3 { then color: white; then background-color: purple; then }. Pick your own colours.",
   "checks": [pattern("(h[123]\\s*,\\s*){2}h[123]\\s*\\{", "One rule has a list of three headings", "Write one rule that starts <code>h1, h2, h3 {</code>."),
              rule("h1", "color"), rule("h2", "background-color"), rule("h3", "color"),
              readable("h1", "The headings are easy to read on their background"), VALID],
   "solution": page(["<h1>Bake Sale</h1>", "<h2>Cakes</h2>", "<h3>Prices</h3>", "<p>Everything is cheap.</p>"], "Bake Sale"),
   "solution_files": css("h1, h2, h3 {", "  color: white;", "  background-color: purple;", "}")},
 ]})

# ---------- Lesson 3: classes ----------
SHOP = page(["<h1>Shopping</h1>", '<p class="note">Milk</p>', "<p>Bread</p>", '<p class="note">Eggs</p>'], "Shopping")
lessons.append({"id": "classes", "title": "Classes",
 "summary": "Give some elements a class name in the HTML, then style them with a class selector.",
 "steps": [
  {"type": "learn", "title": "Style only some elements",
   "html": "<p>A tag selector styles every paragraph. What if you only want some paragraphs to look different?</p>"
           "<p>Give those elements a <strong>class</strong>. A class is a name you choose, written in the HTML as <code>class=\"note\"</code>.</p><!--term-->"
           "<p>In CSS, a <strong>class selector</strong> is a dot and then the class name: <code>.note</code>. It picks every element with that class.</p><!--term-->",
   "terms": [T2["Class"], T2["Class selector"]],
   "image": img("css-class-selector", ALT2["class"]),
   "code": SHOP,
   "files": css(".note { color: red; }"),
   "after": "<ul><li>Try it. Milk and Eggs are red. Bread is not, because it has no class.</li>"
            "<li>Click the index.html tab and find <code>class=\"note\"</code> on two paragraphs.</li></ul>",
   "cheat": [{"code": ".note { color: red; }", "say": "A class selector. It starts with a dot."},
             {"code": "<p class=\"note\">", "say": "A class in the HTML. No dot here."}]},
  {"type": "quiz", "ask": "Which selector picks every element with class=\"note\"?",
   "options": [".note", "#note", "note", "*note"], "answer": 0,
   "explain": "A class selector is a dot and the class name. note on its own would pick a tag called note, and # is for ids."},
  {"type": "learn", "title": "Any tag, any number",
   "html": "<p>A class can go on any tag. Here the heading and a paragraph share the class <code>tip</code>.</p>"
           "<p>An element can have more than one class. Write them with a space between: <code>class=\"tip big\"</code>. Then it follows both rules.</p>",
   "code": page(["<h2 class=\"tip\">Tips</h2>", "<p class=\"tip\">Wash up.</p>", "<p class=\"tip big\">Be kind!</p>", "<p>Not a tip.</p>"], "Tips"),
   "files": css(".tip { color: green; }", ".big { font-size: 28px; }"),
   "after": "<ul><li>Try it. Three things are green. The last paragraph has no class, so it is black.</li>"
            "<li>\"Be kind!\" has two classes, so it is green and big.</li></ul>",
   "cheat": [{"code": "class=\"tip big\"", "say": "Two classes on one element."}],
   "remember": REM2[3]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(['<p class="warn">Hot!</p>', "<p>Cold.</p>", '<p class="warn">Hot too.</p>'], "Weather"),
   "files": css(".warn { color: red; }"),
   "options": ["Two red paragraphs and one black paragraph", "Three red paragraphs", "One red paragraph and two black paragraphs", "Three black paragraphs, because there is no p rule"], "answer": 0,
   "explain": "The class selector .warn picks every element with the class warn. Two paragraphs have it. The middle one does not."},
  {"type": "fill", "ask": "Complete the HTML and the CSS so the paragraph is red.",
   "code": L("<p [[class]]=\"note\">", "  Hello!", "</p>", "", "[[.]]note {", "  color: red;", "}"),
   "extra": ["id", "#", "*"],
   "explain": "In HTML you write class=\"note\", with no dot. In CSS the selector is .note, with a dot."},
  {"type": "code", "title": "Spot the bug: a missing dot",
   "html": "<p>The two sale paragraphs should be red, but nothing is red. The HTML uses the class <code>sale</code>. Find the mistake in styles.css and fix it.</p>",
   "starter": page(["<h1>Sale</h1>", '<p class="sale">Hats</p>', "<p>Coats</p>", '<p class="sale">Shoes</p>'], "Sale"),
   "files": css("sale { color: red; }"),
   "hint": "A class selector starts with a dot. Change sale to .sale",
   "checks": [rule(".sale", "color", "red"), shows_n(".sale", "color", "red", "Both sale paragraphs are red", "The sale paragraphs are not red yet. A class selector starts with a dot.", 2), VALID],
   "solution": page(["<h1>Sale</h1>", '<p class="sale">Hats</p>', "<p>Coats</p>", '<p class="sale">Shoes</p>'], "Sale"),
   "solution_files": css(".sale { color: red; }")},
  {"type": "code", "title": "Your turn: add a class", "unlock": True,
   "html": "<p>This time the <strong>index.html</strong> tab is unlocked. Do two things:</p><ul><li>In index.html, add <code>class=\"sale\"</code> to the <strong>Hats</strong> and <strong>Shoes</strong> paragraphs only.</li><li>In styles.css, write a <code>.sale</code> rule that gives them a colour.</li></ul><p>The Coats paragraph must not change.</p>",
   "starter": page(["<h1>Sale</h1>", "<p>Hats</p>", "<p>Coats</p>", "<p>Shoes</p>"], "Sale"),
   "files": css(""),
   "hint": "Change <p>Hats</p> to <p class=\"sale\">Hats</p>, and the same for Shoes. In styles.css write .sale { color: red; }",
   "checks": [has_el("p.sale", "Exactly two paragraphs have the class sale", "Add <code>class=\"sale\"</code> to the Hats and Shoes paragraphs, and to no others.", 2, 2),
              rule(".sale", "color"), readable(".sale", "The sale paragraphs are easy to read"), VALID],
   "solution": page(["<h1>Sale</h1>", '<p class="sale">Hats</p>', "<p>Coats</p>", '<p class="sale">Shoes</p>'], "Sale"),
   "solution_files": css(".sale { color: red; }")},
 ]})

# ---------- Lesson 4: ids ----------
lessons.append({"id": "ids", "title": "ids",
 "summary": "Give one element an id, then style just that element with an id selector.",
 "steps": [
  {"type": "learn", "title": "A name for one element",
   "html": "<p>An <strong>id</strong> is a name for one element on the page. In HTML you write it as <code>id=\"top\"</code>.</p><!--term-->"
           "<p>Each id must be used <strong>once</strong> on a page. No two elements can share an id.</p>"
           "<p>In CSS, an <strong>id selector</strong> is a hash sign and then the id: <code>#top</code>. It picks that one element.</p><!--term-->",
   "terms": [T2["id"], T2["id selector"]],
   "image": img("css-id-selector", ALT2["id"]),
   "code": page(['<h1 id="top">Pets</h1>', "<p>Dogs bark.</p>", "<p>Cats purr.</p>"], "Pets"),
   "files": css("#top { color: red; }"),
   "after": "<ul><li>Try it. Only the heading is red.</li><li>Click the index.html tab and find <code>id=\"top\"</code> on the heading.</li></ul>",
   "cheat": [{"code": "#top { color: red; }", "say": "An id selector. It starts with a hash sign."},
             {"code": "<h1 id=\"top\">", "say": "An id in the HTML. Use each id once."}]},
  {"type": "quiz", "ask": "What does an id selector start with?",
   "options": ["A hash sign #", "A dot .", "A star *", "A comma ,"], "answer": 0,
   "explain": "An id selector is a hash sign and the id, like #top. A dot is for classes, and a star picks everything."},
  {"type": "learn", "title": "Class or id?",
   "html": "<p>Use a <strong>class</strong> when many elements share a style. Use an <strong>id</strong> for one special element, like the page title.</p>"
           "<p>In this page the heading has an id and the two tips share a class.</p>",
   "code": page(['<h1 id="title">Garden</h1>', '<p class="tip">Water early.</p>', '<p class="tip">Pull weeds.</p>'], "Garden"),
   "files": css("#title {", "  color: navy;", "  text-align: center;", "}", ".tip { color: green; }"),
   "after": "<ul><li>Try it. The id picks the heading. The class picks both tips.</li>"
            "<li>A class selector starts with a dot. An id selector starts with a hash sign.</li></ul>",
   "cheat": [{"code": "#title { color: navy; }", "say": "Style one element by its id."}],
   "remember": REM2[4]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(['<h1 id="hello">Hello</h1>', '<p id="intro">Welcome.</p>', "<p>Goodbye.</p>"], "Hello"),
   "files": css("#intro { color: purple; }"),
   "options": ["Only the middle paragraph is purple", "Both paragraphs are purple", "The heading and the middle paragraph are purple", "Nothing is purple, because ids need a class"], "answer": 0,
   "explain": "#intro picks the one element with id=\"intro\". The heading has a different id and the last paragraph has none."},
  {"type": "fill", "ask": "Complete the HTML and the CSS so the heading is red.",
   "code": L("<h1 [[id]]=\"top\">", "  Pets", "</h1>", "", "[[#]]top {", "  color: red;", "}"),
   "extra": ["class", ".", "*"],
   "explain": "In HTML you write id=\"top\", with no hash sign. In CSS the selector is #top, with a hash sign."},
  {"type": "code", "title": "Spot the bug: dot or hash",
   "html": "<p>The heading should be red, but it stays black. The HTML gives the heading an <strong>id</strong>. Fix the selector in styles.css.</p>",
   "starter": page(['<h1 id="top">Pets</h1>', "<p>Dogs bark.</p>"], "Pets"),
   "files": css(".top { color: red; }"),
   "hint": "The HTML has id=\"top\". An id selector starts with a hash sign. Change .top to #top",
   "checks": [rule("#top", "color", "red"), shows("#top", "color", "red", "The heading is red", "The heading is not red yet. An id selector starts with a hash sign."), VALID],
   "solution": page(['<h1 id="top">Pets</h1>', "<p>Dogs bark.</p>"], "Pets"),
   "solution_files": css("#top { color: red; }")},
  {"type": "code", "title": "Your turn: style two ids",
   "html": "<p>Write two rules in styles.css:</p><ul><li>One for <code>#title</code>: give it a colour and <code>text-align: center</code>.</li><li>One for <code>#price</code>: give it a colour.</li></ul><p>The ordinary paragraph must not change.</p>",
   "starter": page(['<h1 id="title">Fun Fair</h1>', "<p>On Saturday.</p>", '<p id="price">Free entry!</p>'], "Fun Fair"),
   "files": css(""),
   "hint": "Write #title { color: navy; text-align: center; } and #price { color: green; } on separate lines. Pick your own colours.",
   "checks": [rule("#title", "color"), shows("#title", "text-align", "center", "The title is in the middle", "Add <code>text-align: center;</code> to the #title rule."),
              rule("#price", "color"), readable("#title", "The title is easy to read"), readable("#price", "The price is easy to read"), VALID],
   "solution": page(['<h1 id="title">Fun Fair</h1>', "<p>On Saturday.</p>", '<p id="price">Free entry!</p>'], "Fun Fair"),
   "solution_files": css("#title {", "  color: navy;", "  text-align: center;", "}", "#price { color: green; }")},
 ]})

# ---------- Lesson 5: descendant selectors ----------
NAV = page(["<nav>", '  <a href="#">Home</a>', '  <a href="#">About</a>', "</nav>", "<p>", "  Questions?", '  <a href="#">Contact</a>', "</p>"], "Club")
lessons.append({"id": "inside-another-element", "title": "Inside Another Element",
 "summary": "Use a descendant selector to style only the elements that sit inside another element.",
 "steps": [
  {"type": "learn", "title": "A space means inside",
   "html": "<p>HTML elements sit inside other elements. Here the links Home and About are inside a <code>nav</code>. The Contact link is not.</p>"
           "<p>A <strong>descendant selector</strong> has two selectors with a space between them. It picks the second one only when it is inside the first.</p><!--term-->"
           "<p><code>nav a</code> means \"an <code>a</code> inside a <code>nav</code>\".</p>",
   "terms": [T2["Descendant selector"]],
   "image": img("css-descendant-selector", ALT2["descendant"]),
   "code": NAV,
   "files": css("nav a { color: red; }"),
   "after": "<ul><li>Try it. Home and About are red. Contact is not, because it is outside the nav.</li>"
            "<li>Change <code>nav a</code> to just <code>a</code> and press Run. Now all three links are red.</li></ul>",
   "cheat": [{"code": "nav a { color: red; }", "say": "A descendant selector: an a inside a nav."}]},
  {"type": "quiz", "ask": "What does the space in <code>nav a</code> mean?",
   "options": ["An a inside a nav", "A nav or an a", "A nav and an a together", "An a that comes after a nav"], "answer": 0,
   "explain": "A space between two selectors means the second element is inside the first one."},
  {"type": "learn", "title": "Start with any selector",
   "html": "<p>The first part can be any selector, not only a tag. It can be a class or an id.</p>"
           "<p>Here <code>.menu li</code> means \"a list item inside something with the class menu\". The list item in the second list is not styled.</p>",
   "code": page(["<h1>Shop</h1>", '<ul class="menu">', "  <li>Hats</li>", "  <li>Shoes</li>", "</ul>", "<ul>", "  <li>Contact us</li>", "</ul>"], "Shop"),
   "files": css(".menu li { color: green; }"),
   "after": "<ul><li>Try it. Hats and Shoes are green. Contact us is not.</li><li>The more you narrow the selector, the fewer elements it picks.</li></ul>",
   "cheat": [{"code": ".menu li { color: green; }", "say": "A list item inside the class menu."}],
   "remember": REM2[5]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(["<ul>", "  <li>Apple</li>", "</ul>", "<ol>", "  <li>Pear</li>", "</ol>"], "Fruit"),
   "files": css("ol li { color: red; }"),
   "options": ["Pear is red and Apple is black", "Apple is red and Pear is black", "Both are red", "Both are black"], "answer": 0,
   "explain": "ol li picks a list item inside an ol. Pear is in an ol. Apple is in a ul, so it is not styled."},
  {"type": "fill", "ask": "Complete the rule so only links inside the nav are red.",
   "code": L("[[nav]] [[a]] {", "  color: red;", "}"),
   "extra": ["ul", "."],
   "explain": "The outer element comes first, then a space, then the inner element: nav a."},
  {"type": "code", "title": "Spot the bug: the wrong way round",
   "html": "<p>The links in the nav should be red, but nothing changes. The selector has the two parts in the wrong order. Fix it.</p>",
   "starter": NAV,
   "files": css("a nav { color: red; }"),
   "hint": "The outside element comes first. Change a nav to nav a",
   "checks": [rule("nav a", "color", "red"), shows_n("nav a", "color", "red", "The nav links are red", "The nav links are not red yet. Put the outside element first.", 2), VALID],
   "solution": NAV,
   "solution_files": css("nav a { color: red; }")},
  {"type": "code", "title": "Your turn: two kinds of link",
   "html": "<p>Write two descendant rules in styles.css:</p><ul><li><code>nav a</code>: give the links in the nav a colour.</li><li><code>p a</code>: give the link in the paragraph a different colour.</li></ul><p>Make both colours easy to read on white.</p>",
   "starter": page(["<nav>", '  <a href="#">Games</a>', '  <a href="#">Music</a>', "</nav>", "<p>", "  Join us.", '  <a href="#">Sign up</a>', "</p>"], "Join"),
   "files": css(""),
   "hint": "Write nav a { color: green; } and then p a { color: firebrick; }. Pick your own colours.",
   "checks": [rule("nav a", "color"), rule("p a", "color"), readable("nav a", "The nav links are easy to read"), readable("p a", "The Sign up link is easy to read"), VALID],
   "solution": page(["<nav>", '  <a href="#">Games</a>', '  <a href="#">Music</a>', "</nav>", "<p>", "  Join us.", '  <a href="#">Sign up</a>', "</p>"], "Join"),
   "solution_files": css("nav a { color: green; }", "p a { color: firebrick; }")},
 ]})

# ---------- Lesson 6: the star ----------
lessons.append({"id": "the-star-selector", "title": "The Star Selector",
 "summary": "Use the star to style every element on the page, then override it for special elements.",
 "steps": [
  {"type": "learn", "title": "Pick everything",
   "html": "<p>The <strong>universal selector</strong> is a star: <code>*</code>. It picks every element on the page.</p><!--term-->"
           "<p>Use it for something you want everywhere, like one text colour for the whole page.</p>",
   "terms": [T2["Universal selector"]],
   "image": img("css-universal-selector", ALT2["star"]),
   "code": page(["<h1>Heading</h1>", "<p>A paragraph.</p>", "<p>", '  <a href="#">A link</a>', "</p>"], "Star"),
   "files": css("* { color: navy; }"),
   "after": "<ul><li>Try it. The heading, the paragraph and the link are all navy.</li><li>Change <code>navy</code> to <code>purple</code> and press Run.</li></ul>",
   "cheat": [{"code": "* { color: navy; }", "say": "The star picks every element."}]},
  {"type": "quiz", "ask": "What does <code>* { color: navy; }</code> do?",
   "options": ["It makes all the text on the page navy", "It makes only the body navy", "It makes the star symbol navy", "It does nothing"], "answer": 0,
   "explain": "The star picks every element, so all the text gets the colour."},
  {"type": "learn", "title": "The star and other rules",
   "html": "<p>A rule with a more exact selector still beats the star. So you can set a style everywhere, then change it for one kind of element.</p>"
           "<p>Here the star makes everything dark grey, and the h1 rule makes only the heading crimson.</p>",
   "code": page(["<h1>Rainy Day</h1>", "<p>It is wet.</p>", "<p>Take a coat.</p>"], "Rain"),
   "files": css("* { color: darkslategray; }", "h1 { color: crimson; }"),
   "after": "<ul><li>Try it. The heading is crimson and both paragraphs are grey.</li><li>Delete the h1 rule and press Run. The heading turns grey.</li></ul>",
   "cheat": [{"code": "h1 { color: crimson; }", "say": "A more exact rule beats the star."}],
   "remember": REM2[6]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(["<h1>Hi</h1>", "<p>Bye.</p>"], "Hi"),
   "files": css("* { color: green; }", "h1 { color: red; }"),
   "options": ["A red heading and a green paragraph", "A green heading and a green paragraph", "A green heading and a red paragraph", "A red heading and a red paragraph"], "answer": 0,
   "explain": "The star makes everything green. The h1 rule is more exact, so the heading is red instead."},
  {"type": "fill", "ask": "Complete the rule so every element on the page is green.",
   "code": L("[[*]] {", "  color: green;", "}"),
   "extra": ["#", ".", "all"],
   "explain": "The star is the universal selector. It picks every element."},
  {"type": "code", "title": "Spot the bug: not a selector",
   "html": "<p>All the text should be green, but it stays black. <code>all</code> is not the way to pick everything. Fix the selector.</p>",
   "starter": page(["<h1>Leaves</h1>", "<p>Leaves are green.</p>"], "Leaves"),
   "files": css("all { color: green; }"),
   "hint": "Use the star: change all to *",
   "checks": [rule("*", "color", "green"), shows("h1", "color", "green", "The heading is green", "The heading is not green yet."),
              shows("p", "color", "green", "The paragraph is green", "The paragraph is not green yet."), VALID],
   "solution": page(["<h1>Leaves</h1>", "<p>Leaves are green.</p>"], "Leaves"),
   "solution_files": css("* { color: green; }")},
  {"type": "code", "title": "Your turn: star and exception",
   "html": "<p>Write two rules in styles.css:</p><ul><li>A star rule that gives all the text one colour.</li><li>An h1 rule that gives the heading a different colour.</li></ul><p>All the text must be easy to read on white.</p>",
   "starter": page(["<h1>Moon Club</h1>", "<p>We look at the sky.</p>", "<p>Bring a torch.</p>"], "Moon Club"),
   "files": css(""),
   "hint": "Write * { color: purple; } and then h1 { color: crimson; }. Pick your own colours.",
   "checks": [rule("*", "color"), rule("h1", "color"), readable("h1", "The heading is easy to read"), readable("p", "The paragraphs are easy to read"), VALID],
   "solution": page(["<h1>Moon Club</h1>", "<p>We look at the sky.</p>", "<p>Bring a torch.</p>"], "Moon Club"),
   "solution_files": css("* { color: purple; }", "h1 { color: crimson; }")},
 ]})

# ---------- Lesson 7: which rule wins ----------
lessons.append({"id": "which-rule-wins", "title": "Which Rule Wins",
 "summary": "Find out what happens when two rules disagree: a class beats a tag, an id beats a class, and a tie goes to the later rule.",
 "steps": [
  {"type": "learn", "title": "When two rules disagree",
   "html": "<p>Sometimes two rules give the same element different values for the same property. This is a <strong>conflict</strong>.</p><!--term-->"
           "<p>The browser picks a winner. It looks at the <strong>specificity</strong> of each selector: how exactly it picks the element.</p><!--term-->"
           "<p>A tag is the least exact. A class is more exact than a tag. So the class rule wins.</p>",
   "terms": [T2["Conflict"], T2["Specificity"]],
   "image": img("css-specificity-ladder", ALT2["ladder"]),
   "code": page(['<p class="note">Hello</p>'], "Hello"),
   "files": css(".note { color: red; }", "p { color: blue; }"),
   "after": "<ul><li>Try it. The paragraph is red. Both rules pick it, but <code>.note</code> is more exact than <code>p</code>.</li>"
            "<li>The p rule comes later, and still loses. Order does not matter when one selector is more exact.</li></ul>",
   "cheat": [{"code": ".note { color: red; }", "say": "A class beats a tag, even if the tag rule is later."}]},
  {"type": "quiz", "ask": "A paragraph has class=\"note\". Which rule colours it?",
   "options": [".note { color: red; }, because a class beats a tag", "p { color: blue; }, because a tag beats a class", "The rule that is shorter", "Neither, because they disagree"], "answer": 0,
   "explain": "A class selector is more exact than a tag selector, so the class rule wins. The browser always picks a winner."},
  {"type": "learn", "title": "An id beats a class",
   "html": "<p>An id selector is the most exact of the three. It picks one element, so it beats a class.</p>"
           "<p>The order from weakest to strongest is: tag, class, id.</p>",
   "code": page(['<p id="top" class="note">', "  Hello", "</p>"], "Hello"),
   "files": css("#top { color: purple; }", ".note { color: red; }"),
   "after": "<ul><li>Try it. The paragraph is purple, because the id rule is the strongest.</li><li>Delete the #top rule and press Run. Now it is red.</li></ul>",
   "cheat": [{"code": "#top { color: purple; }", "say": "An id beats a class and a tag."}]},
  {"type": "learn", "title": "Same strength: the later rule wins",
   "html": "<p>What if two rules use the same kind of selector? Then neither is more exact. The <strong>later</strong> rule wins.</p>"
           "<p>This is why the order of your rules matters.</p>",
   "code": page(["<p>Hello</p>"], "Hello"),
   "files": css("p { color: red; }", "p { color: green; }"),
   "after": "<ul><li>Try it. The paragraph is green, because the green rule is last.</li><li>Swap the two lines and press Run. Now it is red.</li></ul>",
   "cheat": [{"code": "p { color: red; }\np { color: green; }", "say": "Same strength: the later rule wins."}],
   "remember": REM2[7]},
  {"type": "quiz", "predict": True, "ask": "Predict what colour the heading is. Choose your answer, then run it to check.",
   "code": page(['<h1 id="main" class="big">Hi</h1>'], "Hi"),
   "files": css("h1 { color: red; }", ".big { color: blue; }", "#main { color: green; }"),
   "options": ["Green, because an id is the strongest", "Blue, because a class beats a tag", "Red, because it comes first", "Black, because the rules disagree"], "answer": 0,
   "explain": "All three rules pick the heading. The id selector #main is the most exact, so green wins."},
  {"type": "fill", "ask": "The paragraph has id=\"top\". Complete the rule so the paragraph is green, even though the class rule says red.",
   "code": L(".note { color: red; }", "[[#]]top { color: green; }"),
   "extra": [".", "*"],
   "explain": "An id selector beats a class selector. So #top wins and the paragraph is green."},
  {"type": "code", "title": "Spot the bug: a weaker rule",
   "html": "<p>The heading should be red, but it is blue. The class rule is stronger than the h1 rule. Change the red rule so it is the strongest. The heading has an id.</p>",
   "starter": page(['<h1 id="sale" class="big">', "  Big Sale", "</h1>"], "Sale"),
   "files": css("h1 { color: red; }", ".big { color: blue; }"),
   "hint": "Click the index.html tab: the heading has id=\"sale\". Change h1 to #sale",
   "checks": [rule("#sale", "color", "red"), shows("h1", "color", "red", "The heading is red", "The heading is not red yet. Make the red rule stronger than the class rule."), VALID],
   "solution": page(['<h1 id="sale" class="big">', "  Big Sale", "</h1>"], "Sale"),
   "solution_files": css("#sale { color: red; }", ".big { color: blue; }")},
  {"type": "code", "title": "Your turn: one exception",
   "html": "<p>All three paragraphs are tips, so they are green. But the one with the id <code>warn</code> should be red.</p><p>Write one new rule in styles.css that makes it red. Do not change the tip rule.</p>",
   "starter": page(["<h1>Tips</h1>", '<p class="tip">Wash up.</p>', '<p class="tip">Sleep well.</p>', '<p id="warn" class="tip">Careful!</p>'], "Tips"),
   "files": css(".tip { color: green; }"),
   "hint": "Write #warn { color: red; } under the .tip rule. An id beats a class.",
   "checks": [rule(".tip", "color", "green"), rule("#warn", "color"),
              shows("#warn", "color", "red", "The warning paragraph is red", "The warning is not red yet. Use the id selector so it beats the class."),
              shows_n(".tip", "color", "green", "The other tips are still green", "The other tips should stay green.", 2), VALID],
   "solution": page(["<h1>Tips</h1>", '<p class="tip">Wash up.</p>', '<p class="tip">Sleep well.</p>', '<p id="warn" class="tip">Careful!</p>'], "Tips"),
   "solution_files": css(".tip { color: green; }", "#warn { color: red; }")},
 ]})

# ---------- Lesson 8: quiz and project ----------
CARD = page(["<h1 id=\"title\">Pancakes</h1>", '<p class="intro">A quick breakfast.</p>', "<h2>Ingredients</h2>", "<ul>", "  <li>2 eggs</li>", "  <li>200 g flour</li>", "</ul>",
             "<h2>Method</h2>", "<ol>", "  <li>Mix.</li>", "  <li>Fry.</li>", "</ol>", '<p class="tip">Use a hot pan.</p>'], "Pancakes")
lessons.append({"id": "section-2-quiz-and-project", "title": "Section 2 Quiz and Project",
 "summary": "Check what you know about selectors, then style a recipe card to match the Goal.",
 "steps": [
  {"type": "learn", "title": "Section 2 review",
   "html": "<p>Time to check what you have learned in Section 2.</p><ol><li>Answer six quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: style a recipe card.</li></ol><p>Look at the picture to remember which rule wins.</p>",
   "image": img("css-specificity-ladder", ALT2["ladder"]),
   "remember": REM2[8]},
  {"type": "quiz", "ask": "Which selector picks the element with <code>id=\"logo\"</code>?",
   "options": ["#logo", ".logo", "logo", "*logo"], "answer": 0,
   "explain": "An id selector is a hash sign and the id. A dot is for classes."},
  {"type": "quiz", "ask": "True or false? Many elements can share one class.",
   "options": ["True", "False"], "answer": 0,
   "explain": "That is the point of a class. Give the same class to as many elements as you like. An id is the one that must be used once."},
  {"type": "quiz", "ask": "What does <code>h1, h2 { color: red; }</code> do?",
   "options": ["Makes the h1 and the h2 red", "Makes only an h2 inside an h1 red", "Makes the h1 red and the h2 black", "Makes the h1 and the h2 take turns being red"], "answer": 0,
   "explain": "The comma makes a selector list. Both selectors get the style."},
  {"type": "quiz", "ask": "Which elements does <code>ul li</code> style?",
   "options": ["Every li inside a ul", "Every ul and every li", "Every ul inside an li", "Only the first li"], "answer": 0,
   "explain": "A space means inside. So ul li picks list items inside an unordered list."},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(['<p class="a">One</p>', '<p id="b" class="a">Two</p>'], "Two"),
   "files": css(".a { color: red; }", "#b { color: blue; }", "p { color: green; }"),
   "options": ["One is red and Two is blue", "One is green and Two is green", "One is red and Two is red", "One is blue and Two is blue"], "answer": 0,
   "explain": "One has the class a, and a class beats a tag, so it is red. Two has the id b, and an id beats both, so it is blue."},
  {"type": "quiz", "ask": "Two rules have equally exact selectors but different colours. Which one wins?",
   "options": ["The one written later", "The one written first", "The one with the longer name", "Neither, so the text stays black"], "answer": 0,
   "explain": "When selectors are equally exact, the later rule wins."},
  {"type": "fill", "ask": "Complete the rules so the class tip is green and the id menu is navy.",
   "code": L("[[.]]tip { color: green; }", "[[#]]menu { color: navy; }"),
   "extra": ["*", ","],
   "explain": "A class selector starts with a dot. An id selector starts with a hash sign."},
  {"type": "fill", "ask": "Complete the rules so the h1 and h2 share a style, and only links inside the nav are white.",
   "code": L("h1[[,]] h2 {", "  color: navy;", "}", "[[nav]] [[a]] {", "  color: white;", "}"),
   "extra": ["*", "."],
   "explain": "A comma shares one rule between selectors. A space picks an element inside another: nav a."},
  {"type": "code", "title": "Project: style a recipe card", "project": True,
   "html": "<p>Style the recipe card in styles.css. Look at the Goal for one idea. Your colours can be different. Use all five kinds of selector:</p><ul>"
           "<li>A <strong>star</strong> rule: give all the text one colour.</li>"
           "<li>A <strong>tag</strong> rule: give the <code>body</code> a background colour.</li>"
           "<li>An <strong>id</strong> rule: give <code>#title</code> a colour, a background colour and <code>text-align: center</code>.</li>"
           "<li>A <strong>selector list</strong>: one rule for the <code>h2</code> headings and the <code>.intro</code> paragraph.</li>"
           "<li>A <strong>class</strong> rule: give <code>.tip</code> a colour.</li>"
           "<li>A <strong>descendant</strong> rule: give <code>ol li</code> a colour.</li></ul>"
           "<p>All the text must be easy to read. <strong>Extra challenge:</strong> write one rule for both lists with <code>ul li, ol li</code>.</p>",
   "starter": CARD,
   "files": css(""),
   "hint": "Write six rules: *, body, #title, h2, .intro, .tip and ol li. Remember the comma in the selector list and the dot before tip. Press Run and compare with the Goal.",
   "checks": [rule("*", "color"), rule("body", "background-color"), rule("#title", "color"), rule("#title", "background-color"),
              shows("#title", "text-align", "center", "The title is in the middle", "Add <code>text-align: center;</code> to the #title rule."),
              pattern("(h2\\s*,\\s*\\.intro|\\.intro\\s*,\\s*h2)\\s*\\{", "One rule styles the h2 and .intro together", "Write one rule that starts <code>h2, .intro {</code>."),
              rule(".tip", "color"), rule("ol li", "color"),
              readable("#title", "The title is easy to read on its background"), readable("h2", "The h2 headings are easy to read"),
              readable("li", "The list items are easy to read"), readable(".tip", "The tip is easy to read"), VALID],
   "solution": CARD,
   "solution_files": css("* { color: darkslategray; }", "body {", "  background-color: ivory;", "}", "#title {", "  color: white;", "  background-color: firebrick;",
                         "  text-align: center;", "}", "h2, .intro {", "  color: firebrick;", "}", ".tip { color: darkgreen; }", "ol li { color: saddlebrown; }")},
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
    json.dump({"lessons": lessons}, open(CC / "section-2.json", "w"), indent=1, ensure_ascii=False)
    open(CC / "section-2.json", "a").write("\n")
    print("lessons", len(lessons))
