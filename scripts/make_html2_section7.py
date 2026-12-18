"""Builds content/html-course-2/section-7.json (HTML and CSS Advanced, Section 7 Page Layout: semantic tags and flexbox).
Run: python3 scripts/make_html2_section7.py
Diagrams come from scripts/make_html2_diagrams.py (section_7). Notes: scripts/make_html2_notes7.py reuses T, ALT, REM, C2, L and page from here.
The Phone / Tablet / Desktop buttons above the preview are first used in the flex-wrap lesson.
No Exam corner in this section (Mark, 18 Dec 2026: the courses are for anyone, not only IGCSE students)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html2_section2 import C2, VALID, img, L, page, rule, shows   # noqa: E402
from make_html2_section3 import cnt, has, lacks, NO_STYLE_ATTR   # noqa: E402
from make_html2_section4 import atleast   # noqa: E402

PICS = Path(__file__).resolve().parent.parent / "images" / "html-course-2"


def alt_of(name):
    """The longer alt text is the <title> of the diagram, so the two always match."""
    return re.search(r"<title>(.*?)</title>", (PICS / f"{name}.svg").read_text(encoding="utf-8"), re.S).group(1)


ALT = {k: alt_of(f"html2-layout-{k}") for k in ["semantic", "why", "flex", "justify", "align", "wrap", "navbar"]}


def tag(name, fail=None, min=1, max=None):
    """count check for one semantic tag."""
    return cnt(name, f"The page has a {name} tag" if min == 1 and max is None else f"The page has the right number of {name} tags",
               fail or f"Add a <code>&lt;{name}&gt;</code> tag, and close it with <code>&lt;/{name}&gt;</code>.", min=min, max=max)


T = {
    "Semantic tag": {"word": "Semantic tag", "say": "A tag whose name says what that part of the page is for, such as header or footer.", "eg": "<header> <nav> <main> <footer>", "mark": "<main>"},
    "header": {"word": "header", "say": "The top part of a page or an article: the title, and often the logo.", "eg": "<header><h1>My blog</h1></header>", "mark": "<header>"},
    "nav": {"word": "nav", "say": "Holds the main links that move around the website.", "eg": "<nav><a href=\"index.html\">Home</a></nav>", "mark": "<nav>"},
    "main": {"word": "main", "say": "Holds the main content of the page. Use only one main on a page.", "eg": "<main><h2>Today</h2></main>", "mark": "<main>"},
    "footer": {"word": "footer", "say": "The bottom part of a page: who made it, contact links, the date.", "eg": "<footer><p>Made by Sam</p></footer>", "mark": "<footer>"},
    "article": {"word": "article", "say": "A whole piece that makes sense on its own, such as a blog post or a news story.", "eg": "<article><h2>My trip</h2></article>", "mark": "<article>"},
    "section": {"word": "section", "say": "One part of a page about one topic, usually with its own heading.", "eg": "<section><h2>Pets</h2></section>", "mark": "<section>"},
    "aside": {"word": "aside", "say": "Extra information beside the main content, such as a fact box.", "eg": "<aside><p>Fun fact!</p></aside>", "mark": "<aside>"},
    "Screen reader": {"word": "Screen reader", "say": "A program that reads a web page out loud for people who cannot see the screen.", "eg": "\"Navigation. Home, Blog, About.\"", "mark": "Navigation."},
    "display: flex": {"word": "display: flex", "say": "Puts the children of a box side by side in a row.", "eg": "nav { display: flex; }", "mark": "display: flex"},
    "Flex container": {"word": "Flex container", "say": "The parent box that has display: flex.", "eg": "<div class=\"row\"> ... </div>", "mark": "class=\"row\""},
    "Flex item": {"word": "Flex item", "say": "Each child inside a flex container.", "eg": "<div class=\"row\"><p>A</p><p>B</p></div>", "mark": "<p>A</p><p>B</p>"},
    "justify-content": {"word": "justify-content", "say": "Spreads the items along the row: at the start, in the centre or spaced out.", "eg": "justify-content: space-between;", "mark": "space-between"},
    "gap": {"word": "gap", "say": "The same space between every item in the row.", "eg": "gap: 20px;", "mark": "20px"},
    "align-items": {"word": "align-items", "say": "Lines the items up from top to bottom: top, centre, bottom or stretched.", "eg": "align-items: center;", "mark": "center"},
    "flex-wrap": {"word": "flex-wrap", "say": "Lets items move onto a new line when the row is full.", "eg": "flex-wrap: wrap;", "mark": "wrap"},
}

REM = {
    1: ["Semantic tags say what each part is for: <code>header</code> at the top, <code>nav</code> for links, <code>main</code> for the content, <code>footer</code> at the bottom.",
        "They look like plain <code>div</code> boxes until you style them."],
    2: ["<code>article</code> stands on its own, <code>section</code> is one topic of a page, <code>aside</code> is extra beside the main content.",
        "Screen readers and search engines use these tags to understand your page."],
    3: ["<code>display: flex</code> goes on the parent, and its children sit in a row.", "The children are the flex items."],
    4: ["<code>justify-content</code> spreads items along the row: <code>flex-start</code>, <code>center</code>, <code>space-between</code>.",
        "<code>gap</code> puts the same space between every item."],
    5: ["<code>align-items</code> lines items up from top to bottom: <code>flex-start</code>, <code>center</code>, <code>flex-end</code> or <code>stretch</code>.",
        "<code>stretch</code> is the default, so items are all the same height."],
    6: ["Without <code>flex-wrap: wrap</code>, items squash into one row.", "With it, they move onto a new line, which helps on phones."],
    7: ["A nav bar is a list of links inside <code>nav</code>.", "Remove the bullets with <code>list-style: none</code> and put <code>display: flex</code> on the <code>ul</code>."],
    8: ["Use semantic tags for the parts of a page: <code>header</code>, <code>nav</code>, <code>main</code>, <code>article</code>, <code>section</code>, <code>aside</code>, <code>footer</code>.",
        "Use flexbox for rows: <code>display: flex</code> on the parent, then <code>justify-content</code>, <code>gap</code>, <code>align-items</code> and <code>flex-wrap</code>."],
}

BOX_CSS = [".row {", "  border: 2px dashed gray;", "}", ".row p {", "  background: gold;", "  padding: 10px;", "  margin: 4px;", "}"]
ROW3 = ["<div class=\"row\">", "  <p>A</p>", "  <p>B</p>", "  <p>C</p>", "</div>"]

lessons = []

# ---------- Lesson 1: semantic tags ----------
SKELETON = ["<header>", "  <h1>My blog</h1>", "</header>", "<nav>", "  <a href=\"#\">Home</a>", "  <a href=\"#\">About</a>", "</nav>",
            "<main>", "  <h2>Hello</h2>", "  <p>This is my first post.</p>", "</main>", "<footer>", "  <p>Made by Sam</p>", "</footer>"]
lessons.append({"id": "semantic-tags", "title": "Semantic Tags: the Parts of a Page",
 "summary": "Build a page from header, nav, main and footer, tags whose names say what each part of the page is for.",
 "steps": [
  {"type": "learn", "title": "Tags with a meaning",
   "html": "<p>Most web pages have the same parts. A title at the top, a row of links, the main content, and some small print at the bottom. HTML has a tag for each part. These are called <strong>semantic tags</strong>, because their name tells you what the part is for. (Semantic means \"about meaning\".)</p><!--term-->"
           "<p>The <strong>header</strong> is the top part. It holds the title of the page and often the logo.</p><!--term-->"
           "<p>The <strong>nav</strong> tag holds the main links that move around the website. Nav is short for navigation.</p><!--term-->"
           "<p>The <strong>main</strong> tag holds the main content: the part the visitor came to read. A page has only one main.</p><!--term-->"
           "<p>The <strong>footer</strong> is the bottom part: who made the page, contact links and the date. Look at the picture.</p><!--term-->",
   "terms": [T["Semantic tag"], T["header"], T["nav"], T["main"], T["footer"]],
   "image": img("html2-layout-semantic", ALT["semantic"]),
   "code": SKELETON,
   "after": "<ul><li>Try it. The page looks like a normal page. The tags do not change the look.</li><li>Semantic tags work like a <code>div</code>: a box that groups other tags.</li><li>The difference is the name. It tells people, and programs, what each box is for.</li></ul>",
   "cheat": [{"code": "<header> <nav> <main> <footer>", "say": "The top, the links, the main content and the bottom of a page."}]},
  {"type": "quiz", "ask": "Which tag holds the main links that move around a website?",
   "options": ["nav", "header", "footer", "links"], "answer": 0,
   "explain": "nav, short for navigation, holds the main links. There is no links tag in HTML."},
  {"type": "quiz", "ask": "True or false? A page can have only one <code>main</code> tag.",
   "options": ["True", "False"], "answer": 0,
   "explain": "main holds the main content, and a page has only one of those. Use one main on each page."},
  {"type": "quiz", "predict": True, "ask": "Predict what this page looks like. Choose your answer, then run it to check.",
   "code": ["<header>", "  <h1>Pets</h1>", "</header>", "<main>", "  <p>Dogs are great.</p>", "</main>", "<footer>", "  <p>Made by Ali</p>", "</footer>"],
   "options": ["A heading and two paragraphs, like any page", "Three coloured boxes", "A heading at the top and a paragraph fixed to the bottom of the screen", "Nothing, because the tags need CSS"], "answer": 0,
   "explain": "Semantic tags have no look of their own. They group the parts of the page, and you style them with CSS like any other tag.",
   "remember": REM[1]},
  {"type": "fill", "ask": "Complete the page so it has a top part, the main content and a bottom part.",
   "code": L("<[[header]]>", "  <h1>Space</h1>", "</header>", "<[[main]]>", "  <p>The Moon is far away.</p>", "</main>", "<[[footer]]>", "  <p>Made by Jo</p>", "</footer>"),
   "extra": ["top", "body", "bottom"],
   "explain": "header is the top part, main holds the content, and footer is the bottom part. body is the whole visible page, so it cannot go here."},
  {"type": "code", "title": "Spot the bug: the bottom is missing",
   "html": "<p>The bottom part of this page uses a tag that does not exist. Fix the name of the tag, at the start and at the end.</p>",
   "starter": ["<header>", "  <h1>Space</h1>", "</header>", "<main>", "  <p>The Moon is far away.</p>", "</main>", "<foot>", "  <p>Made by Jo</p>", "</foot>"],
   "hint": "The tag for the bottom part is footer, not foot.",
   "checks": [tag("footer", "Change <code>&lt;foot&gt;</code> to <code>&lt;footer&gt;</code>, and <code>&lt;/foot&gt;</code> to <code>&lt;/footer&gt;</code>."),
              lacks("<\\/?foot>", "There is no foot tag", "There is no <code>foot</code> tag in HTML. Use <code>footer</code>."), VALID],
   "solution": ["<header>", "  <h1>Space</h1>", "</header>", "<main>", "  <p>The Moon is far away.</p>", "</main>", "<footer>", "  <p>Made by Jo</p>", "</footer>"]},
  {"type": "code", "title": "Your turn: a page with four parts",
   "html": "<p>Build a page about your favourite food with four parts:</p><ul><li>A <strong>header</strong> with an <code>&lt;h1&gt;</code> heading.</li><li>A <strong>nav</strong> with two links. Use <code>href=\"#\"</code> for now.</li><li>A <strong>main</strong> with a heading and a paragraph.</li><li>A <strong>footer</strong> with your name.</li></ul>",
   "starter": ["<!-- Write your page here -->"],
   "hint": "Write <header>...</header>, then <nav>...</nav>, then <main>...</main>, then <footer>...</footer>. Put the other tags inside them.",
   "checks": [cnt("header h1", "The header holds an h1 heading", "Put an <code>&lt;h1&gt;</code> heading inside the header."),
              cnt("nav a", "The nav holds at least two links", "Put two links, such as <code>&lt;a href=\"#\"&gt;Home&lt;/a&gt;</code>, inside the nav.", min=2),
              cnt("main p", "The main part holds a paragraph", "Put a paragraph inside the main tag."),
              cnt("footer", "The page has a footer", "Add a <code>&lt;footer&gt;</code> at the bottom with your name in it."),
              tag("main", "Use one <code>&lt;main&gt;</code> tag.", min=1, max=1), VALID],
   "solution": ["<header>", "  <h1>Pizza</h1>", "</header>", "<nav>", "  <a href=\"#\">Home</a>", "  <a href=\"#\">Recipes</a>", "</nav>",
                "<main>", "  <h2>Why I like pizza</h2>", "  <p>It is warm, cheesy and easy to share.</p>", "</main>", "<footer>", "  <p>Made by Sam</p>", "</footer>"]},
 ]})

# ---------- Lesson 2: article, section, aside; why they matter ----------
BLOG = ["<header>", "  <h1>Sam's blog</h1>", "</header>", "<main>", "  <article>", "    <h2>My trip to the sea</h2>", "    <section>", "      <h3>Day 1</h3>", "      <p>We swam all day.</p>", "    </section>",
        "    <section>", "      <h3>Day 2</h3>", "      <p>We found a crab.</p>", "    </section>", "  </article>", "  <aside>", "    <p>Fun fact: crabs walk sideways.</p>", "  </aside>", "</main>"]
lessons.append({"id": "why-semantic-tags", "title": "article, section, aside and Why They Matter",
 "summary": "Use article, section and aside inside main, and find out how screen readers and search engines use semantic tags.",
 "steps": [
  {"type": "learn", "title": "Three more parts",
   "html": "<p>Inside <code>main</code> you can use three more semantic tags.</p>"
           "<p>An <strong>article</strong> is a whole piece that makes sense on its own, such as a blog post or a news story. You could copy it to another website and it would still make sense.</p><!--term-->"
           "<p>A <strong>section</strong> is one part of a page, or of an article, about one topic. It usually starts with its own heading.</p><!--term-->"
           "<p>An <strong>aside</strong> holds extra information beside the main content, such as a fact box or a list of other posts.</p><!--term-->",
   "terms": [T["article"], T["section"], T["aside"]],
   "code": BLOG,
   "after": "<ul><li>Try it. The article is the whole trip story. Each section is one day.</li><li>The aside is a fun fact that is extra to the story.</li><li>If you are not sure which one to use, ask: does it make sense on its own? Then it is an article.</li></ul>",
   "cheat": [{"code": "<article> <section> <aside>", "say": "A whole piece, one topic, and extra information."}]},
  {"type": "quiz", "ask": "Which tag is best for a news story that makes sense on its own?",
   "options": ["article", "aside", "footer", "nav"], "answer": 0,
   "explain": "An article is a whole piece that makes sense on its own, such as a news story or a blog post."},
  {"type": "learn", "title": "Who reads the tags?",
   "html": "<p>Semantic tags do not change the look of a page. So why use them? Because people and programs read your code, not only your eyes.</p>"
           "<p>A <strong>screen reader</strong> reads a web page out loud for people who cannot see the screen. When it finds a <code>nav</code>, it can say \"navigation\". The listener can jump straight to the links, or straight to <code>main</code>, without hearing the whole page.</p><!--term-->"
           "<p>A search engine, like Google, also reads the tags. It can tell the article from the menu and the footer, so it knows what your page is really about. Look at the picture.</p>",
   "terms": [T["Screen reader"]],
   "image": img("html2-layout-why", ALT["why"]),
   "remember": REM[2]},
  {"type": "quiz", "ask": "True or false? Semantic tags make a page easier to use with a screen reader.",
   "options": ["True", "False"], "answer": 0,
   "explain": "A screen reader can name each part and let the listener jump to the links or the main content."},
  {"type": "fill", "ask": "Complete the page: one blog post, and a fact box beside it.",
   "code": L("<main>", "  <[[article]]>", "    <h2>My cat</h2>", "    <p>She sleeps all day.</p>", "  </article>", "  <[[aside]]>", "    <p>Cats sleep for 15 hours a day.</p>", "  </aside>", "</main>"),
   "extra": ["div", "footer", "post"],
   "explain": "The blog post makes sense on its own, so it is an article. The fact is extra information, so it goes in an aside."},
  {"type": "code", "title": "Spot the bug: two main tags",
   "html": "<p>This page has two <code>main</code> tags, but a page should have only one. The second one is a fun fact beside the story. Change it to the right tag.</p>",
   "starter": ["<main>", "  <article>", "    <h2>My cat</h2>", "    <p>She sleeps all day.</p>", "  </article>", "</main>", "<main>", "  <p>Cats sleep for 15 hours a day.</p>", "</main>"],
   "hint": "Extra information beside the main content goes in an aside. Change the second <main> and </main> to <aside> and </aside>.",
   "checks": [tag("main", "Keep only one <code>&lt;main&gt;</code> tag.", min=1, max=1),
              tag("aside", "Change the second <code>main</code> to <code>aside</code>, at the start and at the end."), VALID],
   "solution": ["<main>", "  <article>", "    <h2>My cat</h2>", "    <p>She sleeps all day.</p>", "  </article>", "</main>", "<aside>", "  <p>Cats sleep for 15 hours a day.</p>", "</aside>"]},
  {"type": "code", "title": "Your turn: a news page",
   "html": "<p>Build the main part of a school news page:</p><ul><li>A <strong>main</strong> tag.</li><li>Inside it, an <strong>article</strong> with an <code>&lt;h2&gt;</code> headline.</li><li>Inside the article, two <strong>sections</strong>, each with an <code>&lt;h3&gt;</code> heading and a paragraph.</li><li>Inside main, after the article, an <strong>aside</strong> with one paragraph.</li></ul>",
   "starter": ["<!-- Write your page here -->"],
   "hint": "<main> then <article> with <h2>, then two <section> tags with <h3> and <p>, then </article>, then <aside><p>...</p></aside>, then </main>.",
   "checks": [cnt("main article h2", "The main part holds an article with an h2 headline", "Put an <code>&lt;article&gt;</code> inside main, with an <code>&lt;h2&gt;</code> headline."),
              cnt("article section", "The article holds at least two sections", "Put two <code>&lt;section&gt;</code> tags inside the article.", min=2),
              cnt("section h3", "Each section has an h3 heading", "Give each section an <code>&lt;h3&gt;</code> heading.", min=2),
              cnt("main aside p", "The main part holds an aside with a paragraph", "Add an <code>&lt;aside&gt;</code> with a paragraph inside main, after the article."), VALID],
   "solution": ["<main>", "  <article>", "    <h2>Sports day</h2>", "    <section>", "      <h3>Morning</h3>", "      <p>We ran races.</p>", "    </section>",
                "    <section>", "      <h3>Afternoon</h3>", "      <p>Red team won the cup.</p>", "    </section>", "  </article>", "  <aside>", "    <p>Next sports day: June.</p>", "  </aside>", "</main>"]},
 ]})

# ---------- Lesson 3: display: flex ----------
lessons.append({"id": "flexbox-row", "title": "Flexbox: Items in a Row",
 "summary": "Put boxes side by side with display: flex, and learn the words flex container and flex item.",
 "steps": [
  {"type": "learn", "title": "Boxes in a row",
   "html": "<p>Tags such as <code>p</code>, <code>div</code> and <code>article</code> each start on a new line. So boxes go down the page, one under another. To put boxes side by side, use <strong>flexbox</strong>.</p>"
           "<p>Write <strong>display: flex</strong> in the rule for the parent box. Its children now sit side by side in a row.</p><!--term-->"
           "<p>The parent box with <code>display: flex</code> is called the <strong>flex container</strong>.</p><!--term-->"
           "<p>Each child inside it is a <strong>flex item</strong>. Look at the picture.</p><!--term-->",
   "terms": [T["display: flex"], T["Flex container"], T["Flex item"]],
   "image": img("html2-layout-flex", ALT["flex"]),
   "code": page(BOX_CSS[:3] + ["", ".row {", "  display: flex;", "}"] + BOX_CSS[3:], ROW3, "Flex"),
   "after": "<ul><li>Try it. A, B and C sit in a row.</li><li>Delete <code>display: flex;</code> and press Run. They go back to one under another.</li><li>The rule goes on the parent (<code>.row</code>), not on each paragraph.</li></ul>",
   "cheat": [{"code": ".row { display: flex; }", "say": "Puts the children of .row in a row."}]},
  {"type": "quiz", "ask": "Where do you write <code>display: flex</code> to put three paragraphs in a row?",
   "options": ["On the box that holds the paragraphs", "On each paragraph", "On the body only", "On the html tag"], "answer": 0,
   "explain": "display: flex goes on the parent, the flex container. Its children, the flex items, sit in a row."},
  {"type": "quiz", "ask": "True or false? The children of a flex container are called flex items.",
   "options": ["True", "False"], "answer": 0,
   "explain": "The parent is the flex container and each child is a flex item."},
  {"type": "quiz", "predict": True, "ask": "Predict how the boxes are laid out. Choose your answer, then run it to check.",
   "code": page(BOX_CSS[3:] + [".row p {", "  display: flex;", "}"], ROW3, "Predict"),
   "options": ["One under another, because the rule is on the items, not the parent", "In a row", "In a row, spread across the page", "Hidden"], "answer": 0,
   "explain": "display: flex is on each p, so each paragraph's own text is laid out with flexbox. The row box has no display: flex, so A, B and C stay one under another.",
   "remember": REM[3]},
  {"type": "fill", "ask": "Complete the rule so the links in the nav sit in a row.",
   "code": L("[[nav]] {", "  [[display]]: [[flex]];", "}"),
   "extra": ["a", "row", "block"],
   "explain": "The nav holds the links, so it is the flex container. display: flex puts its children in a row."},
  {"type": "code", "title": "Spot the bug: flex on the wrong box",
   "html": "<p>The three boxes should sit in a row, but they are one under another. The flex rule is on the wrong selector. Move it to the parent.</p>",
   "starter": page(BOX_CSS + [".row p {", "  display: flex;", "}"], ROW3, "Bug"),
   "hint": "Put display: flex; in a rule for .row, the box that holds the paragraphs. Delete it from the .row p rule.",
   "checks": [shows(".row", "display", "flex", "The .row box is a flex container", "Add <code>display: flex;</code> to the <code>.row</code> rule."), VALID],
   "solution": page([".row {", "  border: 2px dashed gray;", "  display: flex;", "}"] + BOX_CSS[3:], ROW3, "Bug")},
  {"type": "code", "title": "Your turn: three cards in a row",
   "html": "<p>Make three cards sit side by side:</p><ul><li>A <code>div</code> with the class <code>cards</code>, holding three <code>div</code> tags with the class <code>card</code>.</li><li>Write a short pet name in each card.</li><li>Style <code>.cards</code> with <strong>display: flex</strong>.</li><li>Give <code>.card</code> a background colour and some padding.</li></ul>",
   "starter": page(["/* Write your rules here */"], ["<!-- Write your cards here -->"], "Cards"),
   "hint": "In the body: <div class=\"cards\"> with three <div class=\"card\">Rex</div> inside. In the style block: .cards { display: flex; } and .card { background: lightblue; padding: 10px; }",
   "checks": [cnt(".cards > .card", "The cards box holds three cards", "Put three <code>&lt;div class=\"card\"&gt;</code> tags inside <code>&lt;div class=\"cards\"&gt;</code>.", min=3),
              shows(".cards", "display", "flex", "The cards sit in a row", "Add <code>display: flex;</code> to the <code>.cards</code> rule."),
              atleast(".card", "padding-top", 1, "The cards have padding", "Add <code>padding: 10px;</code> to the <code>.card</code> rule.", count=3), VALID],
   "solution": page([".cards {", "  display: flex;", "}", ".card {", "  background: lightblue;", "  padding: 10px;", "  margin: 4px;", "}"],
                    ["<div class=\"cards\">", "  <div class=\"card\">Rex</div>", "  <div class=\"card\">Tom</div>", "  <div class=\"card\">Bo</div>", "</div>"], "Cards")},
 ]})

# ---------- Lesson 4: justify-content and gap ----------
J_CSS = [".row {", "  display: flex;", "  border: 2px dashed gray;", "}", ".row p {", "  background: gold;", "  padding: 10px;", "  margin: 0;", "}"]
lessons.append({"id": "justify-content-gap", "title": "Spacing Items: justify-content and gap",
 "summary": "Spread the items of a flex row with justify-content, and put the same space between them with gap.",
 "steps": [
  {"type": "learn", "title": "Spreading the row",
   "html": "<p>By default, flex items sit at the start of the row, on the left. The <strong>justify-content</strong> property spreads them along the row. Write it in the rule for the flex container.</p>"
           "<ul><li><code>flex-start</code>: at the start (the default).</li><li><code>center</code>: in the middle.</li><li><code>space-between</code>: the first at the start, the last at the end, equal space between.</li><li><code>space-around</code>: equal space around each item.</li></ul><!--term-->"
           "<p>The <strong>gap</strong> property puts the same space between every item, such as <code>gap: 20px;</code>. It is easier than a margin on every item. Look at the picture.</p><!--term-->",
   "terms": [T["justify-content"], T["gap"]],
   "image": img("html2-layout-justify", ALT["justify"]),
   "code": page(J_CSS[:2] + ["  justify-content: center;", "  gap: 20px;"] + J_CSS[2:], ROW3, "Spread"),
   "after": "<ul><li>Try it. The boxes are in the middle, with 20 pixels between them.</li><li>Change <code>center</code> to <code>space-between</code> and press Run.</li><li>Change the gap to <code>40px</code> and press Run.</li></ul>",
   "cheat": [{"code": "justify-content: space-between;", "say": "Spreads the items out along the row."}, {"code": "gap: 20px;", "say": "20 pixels between every item."}]},
  {"type": "quiz", "ask": "Which value puts the first item at the start, the last item at the end, and equal space between?",
   "options": ["space-between", "center", "flex-start", "stretch"], "answer": 0,
   "explain": "space-between pushes the first and last items to the ends and shares the space between them."},
  {"type": "quiz", "ask": "True or false? <code>gap</code> puts the same space between every item in a flex row.",
   "options": ["True", "False"], "answer": 0,
   "explain": "gap sets the space between the items. It does not add space before the first item or after the last."},
  {"type": "quiz", "predict": True, "ask": "Predict where the three boxes go. Choose your answer, then run it to check.",
   "code": page(J_CSS[:2] + ["  justify-content: flex-end;"] + J_CSS[2:], ROW3, "Predict"),
   "options": ["Together on the right", "Together on the left", "Spread across the row", "One under another"], "answer": 0,
   "explain": "flex-end is the opposite of flex-start, so the items sit together at the end of the row, on the right.",
   "remember": REM[4]},
  {"type": "fill", "ask": "Complete the rule so the items are spread out with 10 pixels between them.",
   "code": L(".row {", "  display: flex;", "  [[justify-content]]: [[space-between]];", "  [[gap]]: 10px;", "}"),
   "extra": ["align-items", "spread", "margin"],
   "explain": "justify-content with space-between spreads the items, and gap sets the space between them."},
  {"type": "code", "title": "Spot the bug: the row will not spread",
   "html": "<p>The boxes should be spread out across the row, but they stay on the left. The value is wrong. Fix it.</p>",
   "starter": page(J_CSS[:2] + ["  justify-content: spread;"] + J_CSS[2:], ROW3, "Bug"),
   "hint": "There is no value called spread. Use space-between.",
   "checks": [shows(".row", "justify-content", "space-between", "The boxes are spread out with space-between", "Change <code>spread</code> to <code>space-between</code>."), VALID],
   "solution": page(J_CSS[:2] + ["  justify-content: space-between;"] + J_CSS[2:], ROW3, "Bug")},
  {"type": "code", "title": "Your turn: a centred row",
   "html": "<p>Style the <code>.row</code> box so that:</p><ul><li>The items sit in a <strong>row</strong>.</li><li>They are in the <strong>centre</strong> of the row.</li><li>There are <strong>30 pixels</strong> between them.</li></ul>",
   "starter": page([".row {", "  border: 2px dashed gray;", "}"] + J_CSS[4:], ROW3, "Centre"),
   "hint": "Add display: flex; justify-content: center; and gap: 30px; to the .row rule.",
   "checks": [shows(".row", "display", "flex", "The items are in a row", "Add <code>display: flex;</code> to the <code>.row</code> rule."),
              shows(".row", "justify-content", "center", "The items are in the centre", "Add <code>justify-content: center;</code> to the <code>.row</code> rule."),
              atleast(".row", "column-gap", 30, "There are 30 pixels between the items", "Add <code>gap: 30px;</code> to the <code>.row</code> rule."), VALID],
   "solution": page([".row {", "  border: 2px dashed gray;", "  display: flex;", "  justify-content: center;", "  gap: 30px;", "}"] + J_CSS[4:], ROW3, "Centre")},
 ]})

# ---------- Lesson 5: align-items ----------
A_CSS = [".row {", "  display: flex;", "  gap: 10px;", "  height: 160px;", "  border: 2px dashed gray;", "}", ".row p {", "  background: gold;", "  padding: 10px;", "  margin: 0;", "}"]
TALL = ["<div class=\"row\">", "  <p>A</p>", "  <p>B<br>is<br>tall</p>", "  <p>C</p>", "</div>"]
lessons.append({"id": "align-items", "title": "Lining Up: align-items",
 "summary": "Line flex items up from top to bottom with align-items: at the top, in the middle, at the bottom or stretched.",
 "steps": [
  {"type": "learn", "title": "Top to bottom",
   "html": "<p><code>justify-content</code> works along the row, from left to right. <strong>align-items</strong> works the other way, from top to bottom. It matters when the items are not the same height, or the row is taller than the items.</p>"
           "<ul><li><code>flex-start</code>: along the top.</li><li><code>center</code>: in the middle.</li><li><code>flex-end</code>: along the bottom.</li><li><code>stretch</code>: as tall as the row. This is the default.</li></ul><!--term-->"
           "<p>Look at the picture. <code>align-items: center</code> is the one used most. It lines up a logo and the links in a header.</p>",
   "terms": [T["align-items"]],
   "image": img("html2-layout-align", ALT["align"]),
   "code": page(A_CSS[:3] + ["  align-items: center;"] + A_CSS[3:], TALL, "Align"),
   "after": "<ul><li>Try it. A and C sit in the middle, beside the tall box B.</li><li>Change <code>center</code> to <code>flex-end</code>, then to <code>stretch</code>, and press Run each time.</li></ul>",
   "cheat": [{"code": "align-items: center;", "say": "Lines the items up in the middle, from top to bottom."}]},
  {"type": "quiz", "ask": "What does <code>align-items</code> change?",
   "options": ["Where the items sit from top to bottom", "The space between the items", "Where the items sit from left to right", "The colour of the items"], "answer": 0,
   "explain": "align-items works from top to bottom. justify-content works from left to right, and gap sets the space between."},
  {"type": "quiz", "ask": "True or false? With no align-items, flex items stretch to the height of the row.",
   "options": ["True", "False"], "answer": 0,
   "explain": "stretch is the default, so all the items are as tall as the row."},
  {"type": "quiz", "predict": True, "ask": "Predict where boxes A and C go. Choose your answer, then run it to check.",
   "code": page(A_CSS[:3] + ["  align-items: flex-end;"] + A_CSS[3:], TALL, "Predict"),
   "options": ["Along the bottom of the row", "Along the top of the row", "In the middle", "As tall as the row"], "answer": 0,
   "explain": "flex-end lines the items up along the bottom of the row.",
   "remember": REM[5]},
  {"type": "fill", "ask": "Complete the rule so the items sit in the middle, from top to bottom.",
   "code": L(".row {", "  display: flex;", "  [[align-items]]: [[center]];", "}"),
   "extra": ["justify-content", "middle", "gap"],
   "explain": "align-items works from top to bottom, and center puts the items in the middle."},
  {"type": "code", "title": "Spot the bug: the items will not move",
   "html": "<p>Boxes A and C should sit in the middle, beside the tall box. The property name is spelled wrong. Fix it.</p>",
   "starter": page(A_CSS[:3] + ["  align-item: center;"] + A_CSS[3:], TALL, "Bug"),
   "hint": "The property is align-items, with an s at the end.",
   "checks": [shows(".row", "align-items", "center", "The items sit in the middle", "Spell the property <code>align-items</code>, with an s."), VALID],
   "solution": page(A_CSS[:3] + ["  align-items: center;"] + A_CSS[3:], TALL, "Bug")},
  {"type": "code", "title": "Your turn: a header row",
   "html": "<p>Make a header row with a big title on the left and a small word on the right:</p><ul><li>Style <code>header</code> with <strong>display: flex</strong>.</li><li>Put the two items at the ends with <strong>justify-content: space-between</strong>.</li><li>Line them up in the <strong>middle</strong> with <strong>align-items</strong>.</li></ul>",
   "starter": page(["header {", "  background: lightblue;", "  padding: 10px;", "}"], ["<header>", "  <h1>Sam's blog</h1>", "  <p>Menu</p>", "</header>"], "Header"),
   "hint": "Add display: flex; justify-content: space-between; and align-items: center; to the header rule.",
   "checks": [shows("header", "display", "flex", "The header is a flex row", "Add <code>display: flex;</code> to the header rule."),
              shows("header", "justify-content", "space-between", "The items are at the two ends", "Add <code>justify-content: space-between;</code> to the header rule."),
              shows("header", "align-items", "center", "The items are lined up in the middle", "Add <code>align-items: center;</code> to the header rule."), VALID],
   "solution": page(["header {", "  background: lightblue;", "  padding: 10px;", "  display: flex;", "  justify-content: space-between;", "  align-items: center;", "}"],
                    ["<header>", "  <h1>Sam's blog</h1>", "  <p>Menu</p>", "</header>"], "Header")},
 ]})

# ---------- Lesson 6: flex-wrap ----------
W_CSS = [".cards {", "  display: flex;", "  gap: 10px;", "}", ".card {", "  background: lightblue;", "  padding: 10px;", "  width: 200px;", "}"]
SIX = ["<div class=\"cards\">"] + [f"  <div class=\"card\">{n}</div>" for n in ["Lion", "Tiger", "Bear", "Wolf", "Fox", "Owl"]] + ["</div>"]
lessons.append({"id": "flex-wrap", "title": "Wrapping onto a New Line: flex-wrap",
 "summary": "Let flex items move onto a new line when the row is full with flex-wrap, and test it with the Phone button.",
 "steps": [
  {"type": "learn", "title": "When the row is full",
   "html": "<p>A flex row tries to keep every item on one line. If there is not enough room, the items squash and get thinner, even when you set a width. On a phone this looks bad.</p>"
           "<p>The <strong>flex-wrap</strong> property fixes this. With <code>flex-wrap: wrap;</code> the items keep their width, and the ones that do not fit move onto a new line. Look at the picture.</p><!--term-->"
           "<p>Above the preview there are three buttons: <strong>Phone</strong>, <strong>Tablet</strong> and <strong>Desktop</strong>. They show your page as wide as that screen. Use them to watch the cards wrap.</p>",
   "terms": [T["flex-wrap"]],
   "image": img("html2-layout-wrap", ALT["wrap"]),
   "code": page(W_CSS[:3] + ["  flex-wrap: wrap;"] + W_CSS[3:], SIX, "Wrap"),
   "after": "<ul><li>Try it. Press <strong>Phone</strong>, then <strong>Tablet</strong>, then <strong>Desktop</strong>. The cards move onto more lines on a small screen.</li><li>Delete <code>flex-wrap: wrap;</code> and press Run. Press <strong>Phone</strong> again. The cards squash into one row.</li></ul>",
   "cheat": [{"code": "flex-wrap: wrap;", "say": "Items move onto a new line when the row is full."}]},
  {"type": "quiz", "ask": "What happens to six 200-pixel cards in a narrow flex row with no <code>flex-wrap</code>?",
   "options": ["They squash thinner to fit on one line", "They move onto a new line", "Some of them disappear", "They go one under another"], "answer": 0,
   "explain": "With no flex-wrap, the row keeps every item on one line, so the items shrink to fit."},
  {"type": "quiz", "ask": "True or false? <code>flex-wrap: wrap;</code> goes in the rule for the flex container.",
   "options": ["True", "False"], "answer": 0,
   "explain": "Like display: flex, justify-content and gap, flex-wrap goes on the parent box."},
  {"type": "quiz", "predict": True, "ask": "Press Phone after you run this. Predict how the four cards look. Choose your answer, then run it to check.",
   "code": page(W_CSS[:3] + ["  flex-wrap: wrap;"] + W_CSS[3:], ["<div class=\"cards\">"] + [f"  <div class=\"card\">{n}</div>" for n in ["Red", "Blue", "Green", "Pink"]] + ["</div>"], "Predict"),
   "options": ["One under another, because only one 200-pixel card fits on each line", "All four in one row", "Squashed into one thin row", "Two cards and then nothing"], "answer": 0,
   "explain": "A phone screen is too narrow for two 200-pixel cards with padding and a gap, so each card moves onto its own line.",
   "remember": REM[6]},
  {"type": "fill", "ask": "Complete the rule so the cards sit in a row and move onto a new line when the row is full.",
   "code": L(".cards {", "  display: [[flex]];", "  [[flex-wrap]]: [[wrap]];", "}"),
   "extra": ["block", "align-items", "squash"],
   "explain": "display: flex makes the row, and flex-wrap: wrap lets the cards move onto a new line."},
  {"type": "code", "title": "Spot the bug: the cards still squash",
   "html": "<p>The cards should wrap onto a new line, but they still squash on a phone. The wrap rule is on the wrong box. Move it.</p>",
   "starter": page(W_CSS + [".card {", "  flex-wrap: wrap;", "}"], SIX, "Bug"),
   "hint": "flex-wrap goes on the parent, .cards. Add flex-wrap: wrap; to the .cards rule and delete the last rule.",
   "checks": [shows(".cards", "flex-wrap", "wrap", "The cards box lets its cards wrap", "Add <code>flex-wrap: wrap;</code> to the <code>.cards</code> rule."), VALID],
   "solution": page(W_CSS[:3] + ["  flex-wrap: wrap;"] + W_CSS[3:], SIX, "Bug")},
  {"type": "code", "title": "Your turn: a photo strip",
   "html": "<p>Style the <code>.strip</code> box so its boxes:</p><ul><li>Sit in a <strong>row</strong>.</li><li>Have <strong>15 pixels</strong> between them.</li><li><strong>Wrap</strong> onto a new line when the row is full.</li></ul><p>Then press <strong>Phone</strong> to test it.</p>",
   "starter": page([".strip {", "}", ".strip div {", "  background: plum;", "  width: 150px;", "  height: 100px;", "}"],
                   ["<div class=\"strip\">"] + ["  <div></div>"] * 5 + ["</div>"], "Strip"),
   "hint": "Add display: flex; gap: 15px; and flex-wrap: wrap; to the .strip rule.",
   "checks": [shows(".strip", "display", "flex", "The boxes are in a row", "Add <code>display: flex;</code> to the <code>.strip</code> rule."),
              atleast(".strip", "column-gap", 15, "There are 15 pixels between the boxes", "Add <code>gap: 15px;</code> to the <code>.strip</code> rule."),
              shows(".strip", "flex-wrap", "wrap", "The boxes wrap onto a new line", "Add <code>flex-wrap: wrap;</code> to the <code>.strip</code> rule."), VALID],
   "solution": page([".strip {", "  display: flex;", "  gap: 15px;", "  flex-wrap: wrap;", "}", ".strip div {", "  background: plum;", "  width: 150px;", "  height: 100px;", "}"],
                    ["<div class=\"strip\">"] + ["  <div></div>"] * 5 + ["</div>"], "Strip")},
 ]})

# ---------- Lesson 7: a nav bar ----------
NAV = ["<nav>", "  <ul>", "    <li><a href=\"#\">Home</a></li>", "    <li><a href=\"#\">Blog</a></li>", "    <li><a href=\"#\">About</a></li>", "  </ul>", "</nav>"]
NAV_CSS = ["nav {", "  background: navy;", "  padding: 10px;", "}", "nav ul {", "  list-style: none;", "  display: flex;", "  gap: 20px;", "  margin: 0;", "  padding: 0;", "}", "nav a {", "  color: white;", "}"]
lessons.append({"id": "nav-bar", "title": "A Navigation Bar with Flexbox",
 "summary": "Turn a list of links into a navigation bar: remove the bullets with list-style: none and put the links in a row with flexbox.",
 "steps": [
  {"type": "learn", "title": "From a list to a bar",
   "html": "<p>Most websites have a row of links at the top: a navigation bar. It is built from things you already know.</p>"
           "<ol><li>Put a list of links (<code>ul</code> and <code>li</code>) inside a <code>nav</code>. A list is used because the links are a group of items.</li><li>Remove the bullets with <code>list-style: none;</code> in the rule for <code>nav ul</code>.</li><li>Put the links in a row with <code>display: flex;</code> and space them with <code>gap</code>.</li></ol>"
           "<p>Lists have padding and margin on the left by default, so set them to 0. Look at the picture.</p>",
   "image": img("html2-layout-navbar", ALT["navbar"]),
   "code": page(NAV_CSS, NAV, "Nav bar"),
   "after": "<ul><li>Try it. The three links sit in a row on a navy bar.</li><li>Delete <code>display: flex;</code> and press Run. The links go back to one under another.</li><li>Delete <code>list-style: none;</code> and press Run. The bullets come back.</li></ul>",
   "cheat": [{"code": "nav ul { list-style: none; display: flex; gap: 20px; }", "say": "Turns a list of links into a nav bar."}],
   "remember": REM[7]},
  {"type": "quiz", "ask": "Which rule removes the bullets from a list?",
   "options": ["list-style: none;", "display: flex;", "bullets: none;", "text-decoration: none;"], "answer": 0,
   "explain": "list-style: none removes the bullets. text-decoration: none removes the line under a link."},
  {"type": "quiz", "ask": "True or false? A nav bar is usually a list of links inside a <code>nav</code> tag.",
   "options": ["True", "False"], "answer": 0,
   "explain": "The links are a group of items, so a list is used, and nav tells screen readers that these are the main links."},
  {"type": "quiz", "predict": True, "ask": "Predict how the links look. Choose your answer, then run it to check.",
   "code": page(["nav ul {", "  display: flex;", "  gap: 20px;", "}"], NAV, "Predict"),
   "options": ["In a row, with no bullets", "In a row, each with a bullet", "One under another, with bullets", "One under another, with no bullets"], "answer": 0,
   "explain": "Bullets belong to list items that are drawn one under another. Once the list items are flex items, they no longer show their bullets, even without list-style: none. It is still good to write list-style: none so the bullets never come back."},
  {"type": "fill", "ask": "Complete the rule that turns the list into a nav bar.",
   "code": L("nav [[ul]] {", "  [[list-style]]: none;", "  display: [[flex]];", "  gap: 20px;", "}"),
   "extra": ["li", "bullets", "block"],
   "explain": "The ul holds the links, so it is the flex container. list-style: none removes the bullets."},
  {"type": "code", "title": "Spot the bug: the links will not line up",
   "html": "<p>The links should sit in a row, but they are one under another. <code>display: flex</code> is on the <code>nav</code>, whose only child is the list. Put it on the list instead.</p>",
   "starter": page(["nav {", "  background: navy;", "  padding: 10px;", "  display: flex;", "}", "nav ul {", "  list-style: none;", "  gap: 20px;", "  margin: 0;", "  padding: 0;", "}", "nav a {", "  color: white;", "}"], NAV, "Bug"),
   "hint": "Move display: flex; from the nav rule to the nav ul rule.",
   "checks": [shows("nav ul", "display", "flex", "The list is a flex row", "Add <code>display: flex;</code> to the <code>nav ul</code> rule."), VALID],
   "solution": page(NAV_CSS, NAV, "Bug")},
  {"type": "code", "title": "Your turn: your own nav bar",
   "html": "<p>Build a nav bar for a sports club:</p><ul><li>A <strong>nav</strong> with a <strong>ul</strong> list of <strong>four</strong> links: Home, Teams, Results, Contact. Use <code>href=\"#\"</code>.</li><li>Remove the bullets.</li><li>Put the links in a row with <strong>20 pixels</strong> between them.</li><li>Give the nav a background colour.</li></ul>",
   "starter": page(["/* Write your rules here */"], ["<!-- Write your nav bar here -->"], "Club"),
   "hint": "Copy the nav bar from the lesson and add a fourth li. The rule nav ul needs list-style: none; display: flex; and gap: 20px;",
   "checks": [cnt("nav ul li a", "The nav holds a list of four links", "Put four <code>&lt;li&gt;&lt;a href=\"#\"&gt;...&lt;/a&gt;&lt;/li&gt;</code> inside a <code>ul</code> in the nav.", min=4),
              shows("nav li", "list-style-type", "none", "The bullets are removed", "Add <code>list-style: none;</code> to the <code>nav ul</code> rule.", ) | {"count": 4},
              shows("nav ul", "display", "flex", "The links are in a row", "Add <code>display: flex;</code> to the <code>nav ul</code> rule."),
              atleast("nav ul", "column-gap", 20, "There are 20 pixels between the links", "Add <code>gap: 20px;</code> to the <code>nav ul</code> rule."),
              has("(^|[\\s}])nav\\s*\\{[^}]*background", "The nav has a background colour", "Add a background colour, such as <code>background: darkgreen;</code>, to the <code>nav</code> rule."), VALID],
   "solution": page(["nav {", "  background: darkgreen;", "  padding: 10px;", "}", "nav ul {", "  list-style: none;", "  display: flex;", "  gap: 20px;", "  margin: 0;", "  padding: 0;", "}", "nav a {", "  color: white;", "}"],
                    ["<nav>", "  <ul>", "    <li><a href=\"#\">Home</a></li>", "    <li><a href=\"#\">Teams</a></li>", "    <li><a href=\"#\">Results</a></li>", "    <li><a href=\"#\">Contact</a></li>", "  </ul>", "</nav>"], "Club")},
 ]})

# ---------- Lesson 8: quiz and project ----------
STARTER8 = ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>My blog</title>", "    <style>", "      /* Write your rules here */", "    </style>", "  </head>", "  <body>",
            "    <!-- Build your page here -->", "  </body>", "</html>"]
lessons.append({"id": "section-7-quiz-and-project", "title": "Section 7 Quiz and Project",
 "summary": "Check what you know about semantic tags and flexbox, then lay out a blog page.",
 "steps": [
  {"type": "learn", "title": "Section 7 review",
   "html": "<p>Time to check what you have learned in Section 7.</p><ol><li>Answer six quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: a blog page layout.</li></ol><p>Look at the picture to remember the parts of a page.</p>",
   "image": img("html2-layout-semantic", ALT["semantic"]),
   "remember": REM[8]},
  {"type": "quiz", "ask": "Which tag is for extra information beside the main content, such as a fact box?",
   "options": ["aside", "article", "section", "footer"], "answer": 0,
   "explain": "aside holds extra information. An article stands on its own, and a section is one topic of a page."},
  {"type": "quiz", "ask": "True or false? Changing a div to a header changes how the page looks.",
   "options": ["True", "False"], "answer": 1,
   "explain": "Semantic tags have no look of their own. They tell people and programs what the part is for."},
  {"type": "quiz", "ask": "Which property puts the children of a box side by side?",
   "options": ["display: flex", "flex-wrap: wrap", "align-items: center", "gap: 10px"], "answer": 0,
   "explain": "display: flex makes the row. The other properties change a row that already exists."},
  {"type": "quiz", "predict": True, "ask": "Predict where the boxes go. Choose your answer, then run it to check.",
   "code": page(J_CSS[:2] + ["  justify-content: space-between;", "  align-items: flex-end;", "  height: 120px;"] + J_CSS[2:], ROW3, "Predict"),
   "options": ["Spread across the row, along the bottom", "Together on the left, along the top", "In the middle of the row", "One under another"], "answer": 0,
   "explain": "space-between spreads the items from left to right, and flex-end lines them up along the bottom."},
  {"type": "quiz", "ask": "Why does a phone layout need <code>flex-wrap: wrap</code>?",
   "options": ["So items move onto a new line instead of squashing", "So the items change colour", "So the links work on a phone", "So the page loads faster"], "answer": 0,
   "explain": "A phone screen is narrow. With wrap, the items keep their width and move onto a new line."},
  {"type": "quiz", "ask": "Which tag holds the main links of a website?",
   "options": ["nav", "main", "header", "aside"], "answer": 0,
   "explain": "nav holds the main links. It often sits inside or just under the header."},
  {"type": "fill", "ask": "Complete the page so it has its four main parts.",
   "code": L("<[[header]]><h1>My blog</h1></header>", "<[[nav]]><a href=\"#\">Home</a></nav>", "<[[main]]><p>Hello!</p></main>", "<[[footer]]><p>Made by Sam</p></footer>"),
   "extra": ["top", "links", "aside"],
   "explain": "header at the top, nav for the links, main for the content and footer at the bottom."},
  {"type": "fill", "ask": "Complete the rule so the articles sit in a row, 20 pixels apart, and wrap on a phone.",
   "code": L("main {", "  display: [[flex]];", "  [[gap]]: 20px;", "  [[flex-wrap]]: wrap;", "}"),
   "extra": ["block", "margin", "align-items"],
   "explain": "display: flex makes the row, gap spaces the articles, and flex-wrap: wrap lets them move onto a new line."},
  {"type": "code", "title": "Project: blog page layout", "project": True,
   "html": "<p>Lay out a <strong>blog page</strong>. Write the page in the body and the CSS in the style block. Your page needs:</p>"
           "<ul><li>A <strong>header</strong> with an <code>&lt;h1&gt;</code> title.</li><li>A <strong>nav</strong> with a <strong>ul</strong> list of at least <strong>three</strong> links (use <code>href=\"#\"</code>).</li><li>A <strong>main</strong> that holds <strong>two articles</strong>, each with an <code>&lt;h2&gt;</code> and a paragraph.</li><li>A <strong>footer</strong> with your name.</li></ul>"
           "<p>Then style it:</p><ul><li>The nav links sit in a <strong>row</strong> with <strong>no bullets</strong>.</li><li>The two articles sit <strong>side by side</strong> in main, with a <strong>gap</strong>, and <strong>wrap</strong> on a phone.</li><li>Give each article a border or a background colour.</li></ul><p>Press <strong>Phone</strong> to test the wrap.</p>",
   "starter": STARTER8,
   "hint": "Body: <header><h1>...</h1></header>, <nav><ul><li><a href=\"#\">Home</a></li>...</ul></nav>, <main><article>...</article><article>...</article></main>, <footer>...</footer>. Style: nav ul { list-style: none; display: flex; gap: 20px; } main { display: flex; gap: 20px; flex-wrap: wrap; } article { flex: 1; min-width: 250px; border: 2px solid gray; padding: 10px; }",
   "checks": [NO_STYLE_ATTR,
              cnt("header h1", "The header holds an h1 title", "Put an <code>&lt;h1&gt;</code> inside a <code>&lt;header&gt;</code>."),
              cnt("nav ul li a", "The nav holds a list of at least three links", "Put a <code>ul</code> with three <code>&lt;li&gt;&lt;a href=\"#\"&gt;...&lt;/a&gt;&lt;/li&gt;</code> inside the nav.", min=3),
              cnt("main > article", "The main part holds two articles", "Put two <code>&lt;article&gt;</code> tags inside main.", min=2),
              cnt("article h2", "Each article has an h2", "Give each article an <code>&lt;h2&gt;</code> heading.", min=2),
              cnt("footer", "The page has a footer", "Add a <code>&lt;footer&gt;</code> with your name."),
              tag("main", "Use one <code>&lt;main&gt;</code> tag.", min=1, max=1),
              shows("nav ul", "display", "flex", "The nav links are in a row", "Add <code>display: flex;</code> to the <code>nav ul</code> rule."),
              shows("nav li", "list-style-type", "none", "The nav links have no bullets", "Add <code>list-style: none;</code> to the <code>nav ul</code> rule.") | {"count": 3},
              shows("main", "display", "flex", "The articles sit side by side", "Add <code>display: flex;</code> to the <code>main</code> rule."),
              atleast("main", "column-gap", 1, "There is a gap between the articles", "Add <code>gap: 20px;</code> to the <code>main</code> rule."),
              shows("main", "flex-wrap", "wrap", "The articles wrap on a phone", "Add <code>flex-wrap: wrap;</code> to the <code>main</code> rule."),
              VALID],
   "solution": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>My blog</title>", "    <style>",
                "      nav {", "        background: navy;", "        padding: 10px;", "      }", "      nav ul {", "        list-style: none;", "        display: flex;", "        gap: 20px;", "        margin: 0;", "        padding: 0;", "      }", "      nav a {", "        color: white;", "      }",
                "      main {", "        display: flex;", "        gap: 20px;", "        flex-wrap: wrap;", "        margin: 20px 0;", "      }",
                "      article {", "        flex: 1;", "        min-width: 250px;", "        border: 2px solid gray;", "        padding: 10px;", "      }", "    </style>", "  </head>", "  <body>",
                "    <header>", "      <h1>Sam's blog</h1>", "    </header>", "    <nav>", "      <ul>", "        <li><a href=\"#\">Home</a></li>", "        <li><a href=\"#\">Posts</a></li>", "        <li><a href=\"#\">About</a></li>", "      </ul>", "    </nav>",
                "    <main>", "      <article>", "        <h2>My trip to the sea</h2>", "        <p>We swam all day and found a crab.</p>", "      </article>",
                "      <article>", "        <h2>My new bike</h2>", "        <p>It is red and very fast.</p>", "      </article>", "    </main>",
                "    <footer>", "      <p>Made by Sam</p>", "    </footer>", "  </body>", "</html>"]},
 ]})

for l in lessons:
    for s in l["steps"]:
        for c in s.get("checks", []):
            if c.get("text") == "":
                del c["text"]

if __name__ == "__main__":
    json.dump({"lessons": lessons}, open(C2 / "section-7.json", "w"), indent=1, ensure_ascii=False)
    open(C2 / "section-7.json", "a").write("\n")
    print("lessons", len(lessons))
