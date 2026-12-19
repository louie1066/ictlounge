"""Builds content/css-course/notes-2.json (CSS Basic Section 2 notes; key word cards, alt text and Remember points come from
make_css_section2.py). Run: python3 scripts/make_css_notes2.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_css_section2 import T2, ALT2, REM2, CC, CSS, page, css   # noqa: E402
from make_css_notes1 import task   # noqa: E402


def terms(*names):
    return [{"term": T2[n]["word"], "say": T2[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"css-course/{name}.svg", "alt": ALT2[key]}


FARM = page(["<h1>Farm</h1>", "<p>Cows moo.</p>", "<p>Pigs oink.</p>"], "Farm")
SHOPPING = page(["<h1>Shopping</h1>", "<ul>", "  <li>Milk</li>", "  <li>Eggs</li>", "</ul>"], "Shopping")
HEADS = page(["<h1>Space Club</h1>", "<h2>When</h2>", "<h3>Where</h3>", "<p>Fridays at 4.</p>"], "Space Club")
SHOP = page(["<h1>Shopping</h1>", '<p class="note">Milk</p>', "<p>Bread</p>", '<p class="note">Eggs</p>'], "Shopping")
ZOO = page(['<h1 id="title">City Zoo</h1>', "<p>Open every day.</p>", '<p id="price">Free for kids!</p>'], "Zoo")
NAV = page(["<nav>", '  <a href="#">Home</a>', '  <a href="#">About</a>', "</nav>", "<p>", "  Questions?", '  <a href="#">Contact</a>', "</p>"], "Club")
MENU = page(["<h1>Shop</h1>", '<ul class="menu">', "  <li>Hats</li>", "  <li>Shoes</li>", "</ul>", "<ul>", "  <li>Contact us</li>", "</ul>"], "Shop")
RAIN = page(["<h1>Rainy Day</h1>", "<p>It is wet.</p>", "<p>Take a coat.</p>"], "Rain")
NOTE = page(['<p class="note">Hello</p>'], "Hello")
TOP = page(['<p id="top" class="note">', "  Hello", "</p>"], "Hello")

concepts = [
 {"id": "tag-selectors", "lesson": "tag-selectors", "title": "Tag selectors",
  "intro": "<p>The <strong>selector</strong> is the part of a rule before the curly brackets. It picks which elements to style. The simplest selector is a tag name. A <strong>tag selector</strong> picks every element of that kind on the page, so <code>p { color: blue; }</code> styles every paragraph, however many there are.</p>",
  "terms": terms("Tag selector"),
  "steps": ["Look at the HTML and find the tag you want to style, such as <code>p</code>.",
            "Write the tag name with no angle brackets.",
            "Add the curly brackets and a declaration: <code>p { color: blue; }</code>.",
            "Press <strong>Run</strong>. Every element with that tag changes. Other tags stay the same."],
  "images": [im("css-tag-selector", "tag")],
  "example": {"title": "a colour for each tag", "intro": "<p>Click <strong>Try it</strong>, then change <code>green</code> to <code>orange</code> and press Run.</p>",
              "code": FARM, "files": css("h1 { color: navy; }", "p { color: green; }"),
              "explain": ["The h1 rule only styles the heading.", "The p rule styles both paragraphs at once."]},
  "mistakes": [
    {"wrong": "<p> { color: green; }", "why": "A tag selector has no angle brackets. The browser cannot find a tag called &lt;p&gt;.", "right": "p { color: green; }"},
    {"wrong": "paragraph { color: green; }", "why": "The selector must be the real tag name. There is no tag called paragraph.", "right": "p { color: green; }"}],
  "remember": REM2[1],
  "practice": [
    task("Easy", "Green paragraphs", "<p>Make both paragraphs green.</p>", (FARM, FARM), css(""), css("p { color: green; }"), ["The selector is p, the tag name."]),
    task("Medium", "Two tags", "<p>Make the heading navy and every list item purple.</p>", (SHOPPING, SHOPPING), css(""),
         css("h1 { color: navy; }", "li { color: purple; }"), ["Write one rule for each tag.", "The li rule styles both list items."]),
    task("Challenge", "Fix the selectors", "<p>The heading should be red and the paragraphs blue. Fix both rules.</p>", (FARM, FARM),
         css("<h1> { color: red; }", "paragraph { color: blue; }"), css("h1 { color: red; }", "p { color: blue; }"),
         ["Tag selectors use the real tag name, with no angle brackets."])]},
 {"id": "grouping-selectors", "lesson": "grouping-selectors", "title": "Grouping selectors",
  "intro": "<p>When two tags need the same style, write one rule for both. Put a comma between the selectors. This is a <strong>selector list</strong>. Every selector in the list gets all the declarations. You can still write a second rule for one tag to add something extra.</p>",
  "terms": terms("Selector list"),
  "steps": ["Decide which tags share the style, such as <code>h1</code> and <code>h2</code>.",
            "Write the selectors with a comma between them: <code>h1, h2</code>.",
            "Add the curly brackets and the shared declarations.",
            "If one tag needs something extra, write a second rule for just that tag, below the first.",
            "Press Run and check every tag in the list."],
  "images": [im("css-grouping", "group")],
  "example": {"title": "shared and extra style", "intro": "<p>Click <strong>Try it</strong>. Add <code>, h3</code> after <code>h2</code> and press Run.</p>",
              "code": HEADS, "files": css("h1, h2 {", "  color: white;", "  background-color: teal;", "}", "h1 {", "  text-align: center;", "}"),
              "explain": ["The first rule styles the h1 and the h2.", "The second rule adds centred text to the h1 only."]},
  "mistakes": [
    {"wrong": "h1 h2 {\n  color: teal;\n}", "why": "A space means \"inside\", not \"and\". This only picks an h2 inside an h1.", "right": "h1, h2 {\n  color: teal;\n}"},
    {"wrong": "h1, h2, {\n  color: teal;\n}", "why": "A comma after the last selector leaves a gap. The browser skips the whole rule.", "right": "h1, h2 {\n  color: teal;\n}"}],
  "remember": REM2[2],
  "practice": [
    task("Easy", "Share a colour", "<p>Give the h1 and the h2 the same colour in one rule.</p>", (HEADS, HEADS), css(""),
         css("h1, h2 { color: teal; }"), ["The comma makes a selector list."]),
    task("Medium", "Add one more", "<p>Add the h3 to the list, so all three headings are navy.</p>", (HEADS, HEADS), css("h1, h2 { color: navy; }"),
         css("h1, h2, h3 { color: navy; }"), ["Add a comma and the new selector to the list."]),
    task("Challenge", "Shared and extra", "<p>Write one rule that makes the h1 and h2 white on green. Then write a second rule that centres only the h1.</p>", (HEADS, HEADS), css(""),
         css("h1, h2 {", "  color: white;", "  background-color: green;", "}", "h1 {", "  text-align: center;", "}"),
         ["The shared rule comes first.", "The extra rule only names the h1."])]},
 {"id": "classes", "lesson": "classes", "title": "Classes",
  "intro": "<p>A <strong>class</strong> is a name you give to some elements in the HTML, such as <code>class=\"note\"</code>. A <strong>class selector</strong> is a dot and the class name, such as <code>.note</code>. It picks every element with that class, whatever the tag. An element can have more than one class: write them with a space between.</p>",
  "terms": terms("Class", "Class selector"),
  "steps": ["In the HTML, add <code>class=\"note\"</code> to each element you want to style. Choose any name you like.",
            "In styles.css, write a dot and the class name: <code>.note</code>.",
            "Add the curly brackets and a declaration.",
            "Press Run. Only the elements with that class change."],
  "images": [im("css-class-selector", "class")],
  "example": {"title": "two notes", "intro": "<p>Click <strong>Try it</strong>, then click the index.html tab to see where the class is. Change <code>red</code> to <code>teal</code> and press Run.</p>",
              "code": SHOP, "files": css(".note { color: red; }"),
              "explain": ["Milk and Eggs have the class note, so they are red.", "Bread has no class, so it stays black."]},
  "mistakes": [
    {"wrong": "note { color: red; }", "why": "Without a dot, the browser looks for a tag called note. There is none.", "right": ".note { color: red; }"},
    {"wrong": "<p class=\".note\">", "why": "The dot belongs in the CSS only. In the HTML the class name has no dot.", "right": "<p class=\"note\">"}],
  "remember": REM2[3],
  "practice": [
    task("Easy", "Colour the notes", "<p>Milk and Eggs have the class note. Make them red.</p>", (SHOP, SHOP), css(""), css(".note { color: red; }"),
         ["The class selector starts with a dot."]),
    task("Medium", "Fix the dot", "<p>The notes should be green, but nothing changes. Fix the selector.</p>", (SHOP, SHOP), css("note { color: green; }"),
         css(".note { color: green; }"), ["Add a dot before the class name."]),
    task("Challenge", "Add a class", "<p>The index.html tab is unlocked. Give Bread the class <code>note</code> too, then make all the notes blue.</p>",
         (SHOP, page(["<h1>Shopping</h1>", '<p class="note">Milk</p>', '<p class="note">Bread</p>', '<p class="note">Eggs</p>'], "Shopping")),
         css(""), css(".note { color: blue; }"), ["In the HTML, write the class with no dot.", "One class rule now styles all three paragraphs."], unlock=True)]},
 {"id": "ids", "lesson": "ids", "title": "ids",
  "intro": "<p>An <strong>id</strong> is a name for one element, such as <code>id=\"title\"</code>. Each id must be used once on a page. An <strong>id selector</strong> is a hash sign and the id, such as <code>#title</code>. Use a class when many elements share a style, and an id for one special element.</p>",
  "terms": terms("id", "id selector"),
  "steps": ["In the HTML, give the element an id: <code>id=\"title\"</code>. Do not use the same id twice.",
            "In styles.css, write a hash sign and the id: <code>#title</code>.",
            "Add the curly brackets and your declarations.",
            "Press Run. Only that one element changes."],
  "images": [im("css-id-selector", "id")],
  "example": {"title": "style two ids", "intro": "<p>Click <strong>Try it</strong>. Change <code>navy</code> to <code>crimson</code> and press Run.</p>",
              "code": ZOO, "files": css("#title {", "  color: navy;", "  text-align: center;", "}", "#price { color: green; }"),
              "explain": ["#title picks the heading with that id.", "#price picks the last paragraph. The other paragraph is not styled."]},
  "mistakes": [
    {"wrong": ".title { color: navy; }\n(HTML has id=\"title\")", "why": "A dot picks a class. This element has an id, so it needs a hash sign.", "right": "#title { color: navy; }"},
    {"wrong": "<h1 id=\"top\">\n<p id=\"top\">", "why": "Two elements share one id. An id must be used once, so use a class instead.", "right": "<h1 id=\"top\">\n<p class=\"top\">"}],
  "remember": REM2[4],
  "practice": [
    task("Easy", "Style the title", "<p>Make the heading with the id title navy.</p>", (ZOO, ZOO), css(""), css("#title { color: navy; }"), ["An id selector starts with a hash sign."]),
    task("Medium", "Hash or dot", "<p>The price should be green, but it is black. Fix the selector.</p>", (ZOO, ZOO), css(".price { color: green; }"),
         css("#price { color: green; }"), ["The HTML uses an id, so the selector needs a hash sign."]),
    task("Challenge", "Two ids", "<p>Centre the title and give it a colour. Give the price a different colour.</p>", (ZOO, ZOO), css(""),
         css("#title {", "  color: navy;", "  text-align: center;", "}", "#price { color: green; }"), ["Write one rule for each id.", "Your colours can be different."])]},
 {"id": "inside-another-element", "lesson": "inside-another-element", "title": "Inside another element",
  "intro": "<p>A <strong>descendant selector</strong> has two selectors with a space between them, such as <code>nav a</code>. It picks the second one only when it sits inside the first. So <code>nav a</code> styles the links inside a nav, but not other links on the page. The first part can be a tag, a class or an id.</p>",
  "terms": terms("Descendant selector"),
  "steps": ["Find the outside element in the HTML, such as the <code>nav</code>.",
            "Find the inside element you want to style, such as an <code>a</code>.",
            "Write the outside selector, a space, then the inside selector: <code>nav a</code>.",
            "Add the curly brackets and a declaration.",
            "Press Run. Check that elements outside the nav did not change."],
  "images": [im("css-descendant-selector", "descendant")],
  "example": {"title": "only the nav links", "intro": "<p>Click <strong>Try it</strong>. Change <code>nav a</code> to <code>p a</code> and press Run to see the other link change instead.</p>",
              "code": NAV, "files": css("nav a { color: red; }"),
              "explain": ["Home and About are inside the nav, so they are red.", "Contact is inside a paragraph, so it is not styled."]},
  "mistakes": [
    {"wrong": "a nav { color: red; }", "why": "The order is wrong. This picks a nav inside an a, and there is none.", "right": "nav a { color: red; }"},
    {"wrong": "nav, a { color: red; }", "why": "A comma means \"and\". This styles every nav and every a on the page.", "right": "nav a { color: red; }"}],
  "remember": REM2[5],
  "practice": [
    task("Easy", "Menu links", "<p>Make the links inside the nav red.</p>", (NAV, NAV), css(""), css("nav a { color: red; }"), ["Outside element, space, inside element."]),
    task("Medium", "Fix the order", "<p>The nav links should be green, but nothing changes. Fix the selector.</p>", (NAV, NAV), css("a nav { color: green; }"),
         css("nav a { color: green; }"), ["The outside element comes first."]),
    task("Challenge", "Narrow it down", "<p>Make only the list items in the class menu green. The Contact us item must stay black.</p>", (MENU, MENU), css(""),
         css(".menu li { color: green; }"), ["The first part is a class selector.", "li on its own would style both lists."])]},
 {"id": "the-star-selector", "lesson": "the-star-selector", "title": "The star selector",
  "intro": "<p>The <strong>universal selector</strong> is a star, <code>*</code>. It picks every element on the page, so <code>* { color: navy; }</code> gives all the text one colour. It is not very exact, so a rule with a more exact selector, such as <code>h1</code>, still beats it. Use the star for the style you want everywhere, then change it for special elements.</p>",
  "terms": terms("Universal selector"),
  "steps": ["Write the star, then the curly brackets: <code>*</code>.",
            "Add the style you want everywhere, such as <code>color: darkslategray;</code>.",
            "Add rules below it for the elements that should look different.",
            "Press Run. Everything uses the star style except the elements with their own rules."],
  "images": [im("css-universal-selector", "star")],
  "example": {"title": "star and exception", "intro": "<p>Click <strong>Try it</strong>. Delete the h1 rule and press Run to see the heading join the others.</p>",
              "code": RAIN, "files": css("* { color: darkslategray; }", "h1 { color: crimson; }"),
              "explain": ["The star makes every element dark grey.", "The h1 rule is more exact, so the heading is crimson."]},
  "mistakes": [
    {"wrong": "all { color: green; }", "why": "all is not a selector for everything. The browser looks for a tag called all.", "right": "* { color: green; }"},
    {"wrong": "* { color: red; }\nh1 { color: blue; }\n(wanted a red heading)", "why": "The h1 rule is more exact than the star, so the heading is blue.", "right": "* { color: red; }"}],
  "remember": REM2[6],
  "practice": [
    task("Easy", "Everything green", "<p>Make all the text on the page green with one rule.</p>", (RAIN, RAIN), css(""), css("* { color: green; }"), ["The star picks every element."]),
    task("Medium", "Star and exception", "<p>Make all the text purple, but make the heading red.</p>", (RAIN, RAIN), css(""),
         css("* { color: purple; }", "h1 { color: crimson; }"), ["The h1 rule is more exact than the star, so it wins."]),
    task("Challenge", "Fix the selector", "<p>All the text should be teal, but it is black. Fix the selector.</p>", (RAIN, RAIN), css("all { color: teal; }"),
         css("* { color: teal; }"), ["The star is the selector for everything."])]},
 {"id": "which-rule-wins", "lesson": "which-rule-wins", "title": "Which rule wins",
  "intro": "<p>A <strong>conflict</strong> happens when two rules give one element different values for the same property. The browser looks at the <strong>specificity</strong> of each selector, which is how exactly it picks the element. A tag is the least exact, a class is more exact, and an id is the most exact. If two selectors are equally exact, the later rule wins.</p>",
  "terms": terms("Conflict", "Specificity"),
  "steps": ["Find every rule that picks the element. Look at tags, classes and ids.",
            "Find the most exact selector: an id beats a class, and a class beats a tag.",
            "If two selectors are equally exact, find the one written later in the file.",
            "That rule wins. If it is the wrong colour, change it or write a more exact rule."],
  "images": [im("css-specificity-ladder", "ladder")],
  "example": {"title": "tag, class and id", "intro": "<p>Click <strong>Try it</strong>. Delete the #top rule and press Run, then delete the .note rule and press Run.</p>",
              "code": TOP, "files": css("p { color: blue; }", ".note { color: red; }", "#top { color: purple; }"),
              "explain": ["All three rules pick the paragraph.", "The id rule is the most exact, so purple wins.", "Without it, the class wins. Without both, the tag rule is used."]},
  "mistakes": [
    {"wrong": ".note { color: red; }\np { color: blue; }\n(wanted red)", "why": "Moving the p rule down does not help. A class is more exact than a tag, so red already wins.", "right": ".note { color: red; }"},
    {"wrong": "p { color: red; }\np { color: green; }\n(wanted red)", "why": "The selectors are equally exact, so the later rule wins and the text is green.", "right": "p { color: green; }\np { color: red; }"}],
  "remember": REM2[7],
  "practice": [
    task("Easy", "A class beats a tag", "<p>The p rule says blue. Add a rule so the paragraph is red.</p>", (NOTE, NOTE), css("p { color: blue; }"),
         css("p { color: blue; }", ".note { color: red; }"), ["The class selector is more exact than the tag, so red wins."]),
    task("Medium", "An id beats a class", "<p>The class says red. Add a rule so the paragraph is green. It has the id top.</p>", (TOP, TOP), css(".note { color: red; }"),
         css(".note { color: red; }", "#top { color: green; }"), ["An id is more exact than a class."]),
    task("Challenge", "Later wins", "<p>The paragraph should be green, but it is red. Both rules are equally exact. Fix it by moving one line.</p>", (NOTE, NOTE),
         css(".note { color: green; }", ".note { color: red; }"), css(".note { color: red; }", ".note { color: green; }"), ["The later rule wins when selectors are equally exact."])]},
]

notes = {"title": "Section 2 Notes: Selectors",
         "summary": "Detailed notes for Section 2 of CSS Basic: tag selectors, grouping with commas, classes, ids, selectors for elements inside other elements, the star, and which rule wins, with diagrams, worked examples, common mistakes and practice tasks.",
         "concepts": concepts}

if __name__ == "__main__":
    for c in concepts:
        blocks = [c["example"]] + c["practice"]
        for b in blocks:
            for key in ("code", "starter", "solution"):
                for line in b.get(key) or []:
                    if len(line) > 30:
                        print("LONG", c["id"], key, repr(line))
            for key in ("files", "solution_files"):
                for line in (b.get(key) or {}).get(CSS, []):
                    if len(line) > 30:
                        print("LONG", c["id"], key, repr(line))
        for m in c["mistakes"]:
            for line in (m["wrong"] + "\n" + m["right"]).split("\n"):
                if len(line) > 30:
                    print("LONG mistake", c["id"], repr(line))
    json.dump(notes, open(CC / "notes-2.json", "w"), indent=1, ensure_ascii=False)
    open(CC / "notes-2.json", "a").write("\n")
    print("concepts", len(concepts))
