"""Builds content/html-course-2/notes-2.json (Section 2 notes; key word cards and alt text come from make_html2_section2.py).
Run: python3 scripts/make_html2_notes2.py"""
import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from make_html2_section2 import T, ALT, C2, L, page   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], "say": T[n]["say"]} for n in names]


def im(name):
    return {"src": f"html-course-2/{name}.svg", "alt": ALT[{"html2-css-one-rule": "onerule", "html2-css-rule-parts": "parts", "html2-css-group": "group",
                                                           "html2-css-text-align": "align", "html2-css-text-style": "textstyle", "html2-css-background": "background",
                                                           "html2-css-list-style": "liststyle", "html2-css-comment": "comment"}[name]]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


concepts = [
 {"id": "style-rules", "lesson": "parts-of-a-rule", "title": "Style rules and their parts",
  "intro": "<p>A <strong>style rule</strong> styles every tag of one kind at once, so you write a style once instead of on every tag. Rules go in a <strong>style tag</strong> in the head. Every rule has a <strong>selector</strong> that says which tags to style, <strong>curly brackets</strong>, and one or more <strong>declarations</strong> inside them. A declaration is a property, a colon, a value and a semicolon.</p>",
  "terms": terms("CSS", "Style rule", "style tag", "Selector", "Declaration", "Curly brackets"),
  "steps": ["Put <code>&lt;style&gt;</code> and <code>&lt;/style&gt;</code> in the head, after the title.",
            "Inside it, write the selector, such as <code>h1</code>, then a space and <code>{</code>.",
            "On the next lines, write one declaration for each change: a property, a colon, a value and a semicolon.",
            "End the rule with <code>}</code>.",
            "Press Run. Every tag that matches the selector is styled."],
  "images": [im("html2-css-one-rule"), im("html2-css-rule-parts")],
  "example": {"title": "a club notice", "intro": "<p>Click <strong>Try it</strong>, then add <code>font-size: 36px;</code> to the h1 rule and press Run.</p>",
              "code": page(["h1 {", "  color: white;", "  background-color: darkblue;", "}", "p {", "  color: darkblue;", "  font-size: 20px;", "}"],
                           ["<h1>Chess Club</h1>", "<p>We meet on Thursdays.</p>", "<p>Everyone is welcome.</p>"], "Chess Club"),
              "explain": ["h1 is the selector of the first rule, and it has two declarations.", "p is the selector of the second rule. Both paragraphs get both declarations.", "Each declaration ends with a semicolon."]},
  "mistakes": [
    {"wrong": "p {\n  color: green\n  font-size: 22px;\n}", "why": "The first declaration has no semicolon, so the browser cannot see where it ends. Check your code points to it.", "right": "p {\n  color: green;\n  font-size: 22px;\n}"},
    {"wrong": "p {\n  color: green;\n  font-size: 22px;", "why": "The rule has no closing curly bracket. The rules after it can stop working.", "right": "p {\n  color: green;\n  font-size: 22px;\n}"},
    {"wrong": "p {\n  colour: green;\n}", "why": "CSS uses the American spelling, so colour does nothing.", "right": "p {\n  color: green;\n}"}],
  "practice": [
    {"level": "Easy", "title": "A green heading", "task": "<p>Write a rule that makes every h1 green.</p>",
     "starter": page([""], ["<h1>Green Park</h1>"], "Park"),
     "solution": page(["h1 {", "  color: green;", "}"], ["<h1>Green Park</h1>"], "Park"),
     "explain": pts("The selector is h1. The declaration is color: green;.")},
    {"level": "Medium", "title": "Fix the missing semicolon", "task": "<p>The browser cannot read this rule. Fix it.</p>",
     "starter": page(["h2 {", "  color: purple", "  font-size: 28px;", "}"], ["<h2>Planets</h2>"], "Planets"),
     "solution": page(["h2 {", "  color: purple;", "  font-size: 28px;", "}"], ["<h2>Planets</h2>"], "Planets"),
     "explain": pts("Every declaration ends with a semicolon.")},
    {"level": "Challenge", "title": "A noticeboard", "task": "<p>Write a rule for h1 with a text colour and a background colour, and a rule for p with a font size.</p>",
     "starter": page([""], ["<h1>Noticeboard</h1>", "<p>Lost: one blue pencil case.</p>"], "Noticeboard"),
     "solution": page(["h1 {", "  color: white;", "  background-color: crimson;", "}", "p {", "  font-size: 22px;", "}"], ["<h1>Noticeboard</h1>", "<p>Lost: one blue pencil case.</p>"], "Noticeboard"),
     "explain": pts("Your colours and size will be different. That is fine.", "The h1 rule has two declarations.")}]},
 {"id": "group-selectors", "lesson": "styling-tags", "title": "Styling tags and group selectors",
  "intro": "<p>The selector for a tag is its name without the angle brackets, such as <code>p</code> or <code>li</code>. A <strong>group selector</strong> has several selectors with commas between them, so one rule styles them all. When two rules set the same property for the same tag, the rule lower down wins. If they set different properties, both apply.</p>",
  "terms": terms("Group selector"),
  "steps": ["Write the tag names with no angle brackets: <code>h1</code>, <code>h2</code>, <code>p</code>, <code>li</code>.",
            "To share one rule, put a comma between the selectors: <code>h1, h2, h3</code>.",
            "Write the declarations once, inside the curly brackets.",
            "If a tag has two rules, check which one is lower down. That one wins for properties they both set.",
            "Press Run and look at every tag in the group."],
  "images": [im("html2-css-group")],
  "example": {"title": "headings that match", "intro": "<p>Click <strong>Try it</strong>. Then add <code>p</code> to the group and press Run.</p>",
              "code": page(["h1, h2 {", "  color: darkred;", "  font-family: Georgia, serif;", "}", "li { color: navy; }", "li { color: green; font-size: 20px; }"],
                           ["<h1>Gardening</h1>", "<h2>Plants</h2>", "<ul>", "  <li>Roses</li>", "  <li>Tulips</li>", "</ul>"], "Gardening"),
              "explain": ["h1 and h2 share one rule.", "The two li rules both set colour, so the lower one wins and the items are green.", "Only the second rule sets a size, so the items are also 20px."]},
  "mistakes": [
    {"wrong": "<p> {\n  color: red;\n}", "why": "A selector is the tag name without the angle brackets.", "right": "p {\n  color: red;\n}"},
    {"wrong": "h1 h2 {\n  color: teal;\n}", "why": "A space is not a comma. This rule styles an h2 that is inside an h1, so nothing changes.", "right": "h1, h2 {\n  color: teal;\n}"},
    {"wrong": "h1, h2, {\n  color: teal;\n}", "why": "There is a comma after the last selector, so the rule is not read well.", "right": "h1, h2 {\n  color: teal;\n}"}],
  "practice": [
    {"level": "Easy", "title": "Three headings, one rule", "task": "<p>Make h1, h2 and h3 all brown with one rule.</p>",
     "starter": page([""], ["<h1>Farm</h1>", "<h2>Animals</h2>", "<h3>Cows</h3>"], "Farm"),
     "solution": page(["h1, h2, h3 {", "  color: brown;", "}"], ["<h1>Farm</h1>", "<h2>Animals</h2>", "<h3>Cows</h3>"], "Farm"),
     "explain": pts("The commas mean and.")},
    {"level": "Medium", "title": "Which rule wins?", "task": "<p>The paragraph is green, but you want it blue. Change the page so it is blue without deleting the green rule.</p>",
     "starter": page(["p { color: green; }"], ["<p>Colour me blue.</p>"], "Colour"),
     "solution": page(["p { color: green; }", "p { color: blue; }"], ["<p>Colour me blue.</p>"], "Colour"),
     "explain": pts("The second rule is lower down, so it wins.", "You could also change green to blue.")},
    {"level": "Challenge", "title": "Style a menu page", "task": "<p>Use a group selector for h1 and h2 with one colour. Give p a font size and li a different colour.</p>",
     "starter": page([""], ["<h1>Cafe Menu</h1>", "<p>Fresh food every day.</p>", "<h2>Drinks</h2>", "<ul>", "  <li>Milk</li>", "  <li>Juice</li>", "</ul>"], "Cafe"),
     "solution": page(["h1, h2 {", "  color: darkred;", "}", "p {", "  font-size: 20px;", "}", "li {", "  color: darkgreen;", "}"], ["<h1>Cafe Menu</h1>", "<p>Fresh food every day.</p>", "<h2>Drinks</h2>", "<ul>", "  <li>Milk</li>", "  <li>Juice</li>", "</ul>"], "Cafe"),
     "explain": pts("Your colours and size will be different. That is fine.")}]},
 {"id": "text-properties", "lesson": "font-and-text", "title": "Font and text properties",
  "intro": "<p>Inside a rule you can set <code>font-family</code>, <code>font-size</code> and <code>color</code> as in Course 1, and more. <strong>font-weight</strong> makes text bold, <strong>font-style</strong> makes it italic, <strong>text-align</strong> moves it left, centre or right inside its box, and <strong>line-height</strong> sets the space between lines.</p>",
  "terms": terms("font-weight", "font-style", "text-align", "line-height"),
  "steps": ["Pick the tags to style and write their selector.",
            "Use <code>font-weight: bold;</code> for thick text and <code>font-style: italic;</code> for leaning text.",
            "Use <code>text-align</code> with left, center or right. Use the American spelling <code>center</code>.",
            "For long text, add <code>line-height: 1.5;</code>. Write a plain number with no unit.",
            "Press Run and read the page. Is it easy to read?"],
  "images": [im("html2-css-text-align"), im("html2-css-text-style")],
  "example": {"title": "a book page", "intro": "<p>Click <strong>Try it</strong>, then change the line-height to 1 and press Run. Change it back to 1.8.</p>",
              "code": page(["h1 {", "  text-align: center;", "  font-family: Georgia, serif;", "}", "p {", "  line-height: 1.8;", "  font-size: 18px;", "}", "h2 {", "  font-style: italic;", "  text-align: right;", "}"],
                           ["<h1>The Fox</h1>", "<p>A fox walked down the quiet lane. The sun was low, and every window glowed gold.</p>", "<h2>Be as quick as a fox.</h2>"], "The Fox"),
              "explain": ["text-align: center puts the heading in the middle.", "line-height: 1.8 gives the lines room.", "The second heading is italic and on the right."]},
  "mistakes": [
    {"wrong": "p {\n  font-style: bold;\n}", "why": "Bold is a weight, not a style.", "right": "p {\n  font-weight: bold;\n}"},
    {"wrong": "h1 {\n  text-align: centre;\n}", "why": "CSS uses the American spelling center.", "right": "h1 {\n  text-align: center;\n}"},
    {"wrong": "p {\n  line-height: 1.5px;\n}", "why": "1.5px is only one and a half pixels, so the lines would overlap. A plain number is times the text size.", "right": "p {\n  line-height: 1.5;\n}"}],
  "practice": [
    {"level": "Easy", "title": "Centre the title", "task": "<p>Centre the heading and make the paragraph bold.</p>",
     "starter": page([""], ["<h1>Welcome</h1>", "<p>Sit down and be ready.</p>"], "Welcome"),
     "solution": page(["h1 {", "  text-align: center;", "}", "p {", "  font-weight: bold;", "}"], ["<h1>Welcome</h1>", "<p>Sit down and be ready.</p>"], "Welcome"),
     "explain": pts("text-align moves the heading inside its box.")},
    {"level": "Medium", "title": "Fix the bold", "task": "<p>The paragraph should be bold, not leaning. Fix the rule.</p>",
     "starter": page(["p {", "  font-style: bold;", "}"], ["<p>Important: bring your books.</p>"], "Books"),
     "solution": page(["p {", "  font-weight: bold;", "}"], ["<p>Important: bring your books.</p>"], "Books"),
     "explain": pts("font-weight makes text bold. font-style makes it italic.")},
    {"level": "Challenge", "title": "A reading page", "task": "<p>Make a page about a book you like. Centre the h1, give it a font family, make the paragraphs easy to read with a line-height, and put the author's name in an italic h2 heading.</p>",
     "starter": page([""], ["<h1>My Book</h1>", "<p>It is about a brave dog who finds a lost map.</p>", "<h2>By a famous author</h2>"], "Book"),
     "solution": page(["h1 {", "  text-align: center;", "  font-family: Georgia, serif;", "}", "p {", "  line-height: 1.6;", "}", "h2 {", "  font-style: italic;", "}"], ["<h1>My Book</h1>", "<p>It is about a brave dog who finds a lost map.</p>", "<h2>By a famous author</h2>"], "Book"),
     "explain": pts("Your page will be different. That is fine.")}]},
 {"id": "backgrounds-lists-comments", "lesson": "backgrounds", "title": "Backgrounds, lists and comments",
  "intro": "<p><strong>background-image</strong> puts a picture behind an element, and <strong>url()</strong> gives the file. <strong>background-repeat</strong> and <strong>background-size</strong> control the copies and the size. <strong>list-style-type</strong> changes the bullets or numbers of a list. A <strong>CSS comment</strong> between <code>/*</code> and <code>*/</code> is ignored by the browser.</p>",
  "terms": terms("background-image", "url()", "background-repeat", "background-size", "list-style-type", "CSS comment"),
  "steps": ["Write the picture in a rule: <code>background-image: url(\"star.svg\");</code>.",
            "Add <code>background-repeat: no-repeat;</code> if you want the picture once.",
            "Add <code>background-size: 60px;</code> to make the picture smaller or bigger.",
            "Check that the text is easy to read on the background.",
            "For a list, set <code>list-style-type</code> on the ul or ol. Use <code>none</code> to take the bullets away.",
            "Use <code>/* */</code> for notes, or to switch a rule off while you test."],
  "images": [im("html2-css-background"), im("html2-css-list-style"), im("html2-css-comment")],
  "example": {"title": "a sticker page", "intro": "<p>Click <strong>Try it</strong>, then take the comment marks away from the last rule and press Run.</p>",
              "code": page(["/* Page background */", "body {", "  background-color: lightcyan;", '  background-image: url("star.svg");', "  background-repeat: no-repeat;", "  background-size: 70px;", "}", "/* List style */", "ul { list-style-type: square; }", "/*", "h1 { color: crimson; }", "*/"],
                           ["<h1>Stickers</h1>", "<ul>", "  <li>Stars</li>", "  <li>Moons</li>", "</ul>"], "Stickers"),
              "explain": ["The picture shows once, 70 pixels wide, on top of the light blue.", "The list has square bullets.", "The h1 rule is in a comment, so the heading keeps its default colour."]},
  "mistakes": [
    {"wrong": "body {\n  background-image: \"star.svg\";\n}", "why": "A picture needs url( ) around its name.", "right": "body {\n  background-image: url(\"star.svg\");\n}"},
    {"wrong": "ul {\n  list-type: square;\n}", "why": "The property is called list-style-type. Check your code points to this.", "right": "ul {\n  list-style-type: square;\n}"},
    {"wrong": "/* Heading colour\nh1 { color: navy; }", "why": "The comment never ends, so the rule after it is ignored. Check your code points to this.", "right": "/* Heading colour */\nh1 { color: navy; }"}],
  "practice": [
    {"level": "Easy", "title": "A yellow page", "task": "<p>Give the body a light yellow background.</p>",
     "starter": page([""], ["<h1>Sunshine</h1>"], "Sunshine"),
     "solution": page(["body {", "  background-color: lightyellow;", "}"], ["<h1>Sunshine</h1>"], "Sunshine"),
     "explain": pts("Your colour can be different. Pick one that makes the text easy to read.")},
    {"level": "Medium", "title": "One small star", "task": "<p>Put the star picture behind the page once, 60 pixels wide.</p>",
     "starter": page(["body {", '  background-image: url("star.svg");', "}"], ["<h1>One Star</h1>"], "One Star"),
     "solution": page(["body {", '  background-image: url("star.svg");', "  background-repeat: no-repeat;", "  background-size: 60px;", "}"], ["<h1>One Star</h1>"], "One Star"),
     "explain": pts("no-repeat shows the picture once.", "background-size sets the width.")},
    {"level": "Challenge", "title": "A tidy menu", "task": "<p>Remove the bullets from the menu, number the steps with capital Roman numbers, and add a comment above each rule.</p>",
     "starter": page([""], ["<ul>", "  <li>Home</li>", "  <li>About</li>", "</ul>", "<ol>", "  <li>Choose</li>", "  <li>Click</li>", "  <li>Enjoy</li>", "</ol>"], "Menu"),
     "solution": page(["/* No bullets */", "ul { list-style-type: none; }", "/* Roman numbers */", "ol { list-style-type: upper-roman; }"], ["<ul>", "  <li>Home</li>", "  <li>About</li>", "</ul>", "<ol>", "  <li>Choose</li>", "  <li>Click</li>", "  <li>Enjoy</li>", "</ol>"], "Menu"),
     "explain": pts("none removes the markers. upper-roman gives I, II, III.")}]},
]
notes = {"title": "Section 2 Notes: CSS Style Rules",
         "summary": "Detailed notes for Section 2 of HTML and CSS Advanced: style rules and their parts, group selectors, fonts and text properties, backgrounds, list styles and CSS comments, with diagrams, worked examples, common mistakes and practice tasks.",
         "concepts": concepts}
json.dump(notes, open(C2 / "notes-2.json", "w"), indent=1, ensure_ascii=False)
open(C2 / "notes-2.json", "a").write("\n")
print("concepts", len(concepts))
