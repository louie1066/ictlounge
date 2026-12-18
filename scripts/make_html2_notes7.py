"""Builds content/html-course-2/notes-7.json (Section 7 notes; key word cards and alt text come from make_html2_section7.py).
Run: python3 scripts/make_html2_notes7.py"""
import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from make_html2_section7 import T, ALT, C2, page, NAV, NAV_CSS   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], "say": T[n]["say"]} for n in names]


def im(key):
    return {"src": f"html-course-2/html2-layout-{key}.svg", "alt": ALT[key]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


ROW = ["<div class=\"row\">", "  <p>A</p>", "  <p>B</p>", "  <p>C</p>", "</div>"]
P_CSS = [".row p {", "  background: gold;", "  padding: 10px;", "  margin: 0;", "}"]

concepts = [
 {"id": "parts-of-a-page", "lesson": "semantic-tags", "title": "The parts of a page",
  "intro": "<p>Most web pages are made of the same parts, and HTML has a <strong>semantic tag</strong> for each one. The <strong>header</strong> is the top part, with the title and often the logo. The <strong>nav</strong> holds the main links. The <strong>main</strong> tag holds the content the visitor came for, and a page has only one main. The <strong>footer</strong> is the bottom part, with the name of the person who made the page and contact links. These tags work like a <code>div</code>: they do not change the look. Their name says what each part is for.</p>",
  "terms": terms("Semantic tag", "header", "nav", "main", "footer"),
  "steps": ["Plan the parts of your page: the top, the links, the content and the bottom.",
            "Write <code>&lt;header&gt;</code> with an <code>&lt;h1&gt;</code> title inside it.",
            "Write <code>&lt;nav&gt;</code> with your links inside it.",
            "Write one <code>&lt;main&gt;</code> for the content.",
            "Write <code>&lt;footer&gt;</code> at the bottom.",
            "Close every tag, and check that the closing tags are in the right order."],
  "images": [im("semantic")],
  "example": {"title": "a page with four parts", "intro": "<p>Click <strong>Try it</strong>. The page looks like a normal page. Then change <code>main</code> to <code>div</code> and press Run: nothing changes on the screen.</p>",
              "code": ["<header>", "  <h1>My blog</h1>", "</header>", "<nav>", "  <a href=\"#\">Home</a>", "  <a href=\"#\">About</a>", "</nav>", "<main>", "  <p>This is my first post.</p>", "</main>", "<footer>", "  <p>Made by Sam</p>", "</footer>"],
              "explain": ["Each part is a box that groups other tags.", "The tags have no look of their own: you style them with CSS.", "Their names tell screen readers and search engines what each part is."]},
  "mistakes": [
    {"wrong": "<head>\n  <h1>My blog</h1>\n</head>", "why": "head is the hidden part of the page with the title and the style block. The top of the visible page is header.", "right": "<header>\n  <h1>My blog</h1>\n</header>"},
    {"wrong": "<main>...</main>\n<main>...</main>", "why": "A page has only one main. Use article, section or aside for the other parts.", "right": "<main>...</main>\n<aside>...</aside>"},
    {"wrong": "<foot>\n  <p>Made by Jo</p>\n</foot>", "why": "There is no foot tag. The bottom part is footer.", "right": "<footer>\n  <p>Made by Jo</p>\n</footer>"}],
  "practice": [
    {"level": "Easy", "title": "Add a footer", "task": "<p>Add a footer that says <code>Made by Kim</code> under the main part.</p>",
     "starter": ["<main>", "  <p>Hello!</p>", "</main>"],
     "solution": ["<main>", "  <p>Hello!</p>", "</main>", "<footer>", "  <p>Made by Kim</p>", "</footer>"],
     "explain": pts("The footer is the bottom part of the page.")},
    {"level": "Medium", "title": "Swap the divs", "task": "<p>Change each <code>div</code> to the semantic tag that fits it.</p>",
     "starter": ["<div>", "  <h1>Pets</h1>", "</div>", "<div>", "  <p>Dogs are great.</p>", "</div>", "<div>", "  <p>Made by Ali</p>", "</div>"],
     "solution": ["<header>", "  <h1>Pets</h1>", "</header>", "<main>", "  <p>Dogs are great.</p>", "</main>", "<footer>", "  <p>Made by Ali</p>", "</footer>"],
     "explain": pts("The title goes in the header, the content in main and the small print in the footer.", "Change the closing tags too.")},
    {"level": "Challenge", "title": "A whole page", "task": "<p>Build a page about a hobby with a header, a nav with three links, a main with a heading and two paragraphs, and a footer.</p>",
     "starter": ["<!-- Write your page here -->"],
     "solution": ["<header>", "  <h1>Chess</h1>", "</header>", "<nav>", "  <a href=\"#\">Home</a>", "  <a href=\"#\">Rules</a>", "  <a href=\"#\">Clubs</a>", "</nav>",
                  "<main>", "  <h2>Why I play</h2>", "  <p>Every game is different.</p>", "  <p>I play with my grandad.</p>", "</main>", "<footer>", "  <p>Made by Lee</p>", "</footer>"],
     "explain": pts("Four parts, in order from top to bottom.", "Only one main.")}]},
 {"id": "article-section-aside", "lesson": "why-semantic-tags", "title": "article, section and aside",
  "intro": "<p>Inside main, three more tags describe the content. An <strong>article</strong> is a whole piece that makes sense on its own, such as a blog post. A <strong>section</strong> is one part about one topic, usually with its own heading. An <strong>aside</strong> holds extra information beside the main content, such as a fact box. These tags matter because people and programs read your code. A <strong>screen reader</strong> can say \"navigation\" or \"main\" and let a listener jump straight there. A search engine can tell the article from the menu.</p>",
  "terms": terms("article", "section", "aside", "Screen reader"),
  "steps": ["Ask: does this piece make sense on its own? If yes, it is an article.",
            "Split a long article into sections, each with its own heading.",
            "Put extra information, such as a fact or a list of other posts, in an aside.",
            "Keep the headings in order: h1 for the page, h2 for an article, h3 for a section.",
            "Use a div only when no semantic tag fits, for example a box just for styling."],
  "images": [im("why")],
  "example": {"title": "a blog post with a fact box", "intro": "<p>Click <strong>Try it</strong>. Find the article, its two sections and the aside.</p>",
              "code": ["<main>", "  <article>", "    <h2>My trip to the sea</h2>", "    <section>", "      <h3>Day 1</h3>", "      <p>We swam all day.</p>", "    </section>", "    <section>", "      <h3>Day 2</h3>", "      <p>We found a crab.</p>", "    </section>", "  </article>",
                       "  <aside>", "    <p>Fun fact: crabs walk sideways.</p>", "  </aside>", "</main>"],
              "explain": ["The article is the whole trip story.", "Each section is one day, with an h3 heading.", "The aside is extra to the story."]},
  "mistakes": [
    {"wrong": "<article>\n  <p>Fun fact: crabs walk sideways.</p>\n</article>", "why": "A one-line fact beside the story is extra information, not a whole piece. Use aside.", "right": "<aside>\n  <p>Fun fact: crabs walk sideways.</p>\n</aside>"},
    {"wrong": "<section>\n  <p>We swam.</p>\n</section>", "why": "A section is a part with its own topic, so it should start with a heading.", "right": "<section>\n  <h3>Day 1</h3>\n  <p>We swam.</p>\n</section>"},
    {"wrong": "<div class=\"nav\">\n  <a href=\"#\">Home</a>\n</div>", "why": "A div with the class nav looks the same, but a screen reader cannot tell that it holds the main links.", "right": "<nav>\n  <a href=\"#\">Home</a>\n</nav>"}],
  "practice": [
    {"level": "Easy", "title": "Wrap the post", "task": "<p>Put the heading and paragraph inside an <code>article</code>.</p>",
     "starter": ["<main>", "  <h2>My cat</h2>", "  <p>She sleeps all day.</p>", "</main>"],
     "solution": ["<main>", "  <article>", "    <h2>My cat</h2>", "    <p>She sleeps all day.</p>", "  </article>", "</main>"],
     "explain": pts("The post makes sense on its own, so it is an article.")},
    {"level": "Medium", "title": "Add a fact box", "task": "<p>Add an aside after the article with the fact <code>Cats sleep for 15 hours a day.</code></p>",
     "starter": ["<main>", "  <article>", "    <h2>My cat</h2>", "    <p>She sleeps all day.</p>", "  </article>", "</main>"],
     "solution": ["<main>", "  <article>", "    <h2>My cat</h2>", "    <p>She sleeps all day.</p>", "  </article>", "  <aside>", "    <p>Cats sleep for 15 hours a day.</p>", "  </aside>", "</main>"],
     "explain": pts("The fact is extra to the post, so it goes in an aside.")},
    {"level": "Challenge", "title": "Split into sections", "task": "<p>Split the article into two sections, <code>Morning</code> and <code>Afternoon</code>, each with an h3 heading and one paragraph.</p>",
     "starter": ["<article>", "  <h2>Sports day</h2>", "  <p>We ran races.</p>", "  <p>Red team won the cup.</p>", "</article>"],
     "solution": ["<article>", "  <h2>Sports day</h2>", "  <section>", "    <h3>Morning</h3>", "    <p>We ran races.</p>", "  </section>", "  <section>", "    <h3>Afternoon</h3>", "    <p>Red team won the cup.</p>", "  </section>", "</article>"],
     "explain": pts("Each section is one topic and starts with a heading.", "The h3 headings sit under the article's h2.")}]},
 {"id": "flex-rows", "lesson": "flexbox-row", "title": "Flexbox rows",
  "intro": "<p>Tags such as <code>p</code>, <code>div</code> and <code>article</code> start on a new line, so boxes go down the page. To put boxes side by side, write <strong>display: flex</strong> in the rule for the box that holds them. That box is the <strong>flex container</strong>, and each child inside it is a <strong>flex item</strong>. The rule always goes on the parent, never on each child.</p>",
  "terms": terms("display: flex", "Flex container", "Flex item"),
  "steps": ["Put the boxes you want in a row inside one parent box, such as a div with a class.",
            "Write a rule for the parent, such as <code>.row { }</code>.",
            "Add <code>display: flex;</code> to that rule.",
            "Press Run: the children now sit side by side.",
            "Style the children (colour, padding) with a separate rule, such as <code>.row p { }</code>."],
  "images": [im("flex")],
  "example": {"title": "three boxes in a row", "intro": "<p>Click <strong>Try it</strong>. Then delete <code>display: flex;</code> and press Run.</p>",
              "code": page([".row {", "  display: flex;", "}"] + P_CSS, ROW, "Row"),
              "explain": ["The div with the class row is the flex container.", "The three paragraphs are the flex items.", "Without display: flex they go back to one under another."]},
  "mistakes": [
    {"wrong": ".row p {\n  display: flex;\n}", "why": "This makes each paragraph a flex container for its own text. The paragraphs still go one under another.", "right": ".row {\n  display: flex;\n}"},
    {"wrong": ".row {\n  display: flexbox;\n}", "why": "The value is flex. flexbox is the name of the idea, not a value.", "right": ".row {\n  display: flex;\n}"},
    {"wrong": "<div class=\".row\">", "why": "The dot is only used in the CSS selector, not in the class attribute.", "right": "<div class=\"row\">"}],
  "practice": [
    {"level": "Easy", "title": "Make a row", "task": "<p>Make the three boxes sit side by side.</p>",
     "starter": page([".row {", "}"] + P_CSS, ROW, "Row"),
     "solution": page([".row {", "  display: flex;", "}"] + P_CSS, ROW, "Row"),
     "explain": pts("display: flex goes in the rule for the parent.")},
    {"level": "Medium", "title": "Move the rule", "task": "<p>The flex rule is on the wrong selector. Fix it so A, B and C sit in a row.</p>",
     "starter": page([".row p {", "  display: flex;", "  background: gold;", "  padding: 10px;", "}"], ROW, "Fix"),
     "solution": page([".row {", "  display: flex;", "}", ".row p {", "  background: gold;", "  padding: 10px;", "}"], ROW, "Fix"),
     "explain": pts("The row is made by the parent, .row.", "The colour and padding stay on the children.")},
    {"level": "Challenge", "title": "Two rows", "task": "<p>Make two rows of three coloured boxes. Use one class, <code>row</code>, for both rows.</p>",
     "starter": ["<!-- Write your page here -->"],
     "solution": page([".row {", "  display: flex;", "}"] + P_CSS, ROW + ["<div class=\"row\">", "  <p>D</p>", "  <p>E</p>", "  <p>F</p>", "</div>"], "Rows"),
     "explain": pts("One rule styles every element with the class row.", "Each row is its own flex container, so the rows stack.")}]},
 {"id": "spacing-and-lining-up", "lesson": "justify-content-gap", "title": "Spacing and lining up",
  "intro": "<p>Three properties change a flex row. Write them all in the rule for the flex container. <strong>justify-content</strong> spreads the items from left to right: <code>flex-start</code> (the default), <code>center</code>, <code>flex-end</code>, <code>space-between</code> or <code>space-around</code>. <strong>gap</strong> puts the same space between every item, such as <code>gap: 20px;</code>. <strong>align-items</strong> lines the items up from top to bottom: <code>flex-start</code>, <code>center</code>, <code>flex-end</code> or <code>stretch</code> (the default).</p>",
  "terms": terms("justify-content", "gap", "align-items"),
  "steps": ["Make the row first with <code>display: flex;</code>.",
            "Choose where the items go along the row, and add <code>justify-content</code>.",
            "Add <code>gap</code> for space between the items, instead of a margin on each one.",
            "If the items are different heights, choose <code>align-items</code>.",
            "Press Run after each change so you can see what it does."],
  "images": [im("justify"), im("align")],
  "example": {"title": "a header row", "intro": "<p>Click <strong>Try it</strong>. Change <code>space-between</code> to <code>center</code>, then change <code>center</code> in align-items to <code>flex-start</code>.</p>",
              "code": page(["header {", "  display: flex;", "  justify-content: space-between;", "  align-items: center;", "  gap: 20px;", "  background: lightblue;", "  padding: 10px;", "}"],
                           ["<header>", "  <h1>Sam's blog</h1>", "  <p>Menu</p>", "</header>"], "Header"),
              "explain": ["space-between puts the title on the left and Menu on the right.", "align-items: center lines up the big title and the small word in the middle.", "gap keeps them apart on a narrow screen."]},
  "mistakes": [
    {"wrong": ".row {\n  justify-content: space-between;\n}", "why": "justify-content only works on a flex container. Add display: flex first.", "right": ".row {\n  display: flex;\n  justify-content: space-between;\n}"},
    {"wrong": ".row {\n  display: flex;\n  align-item: center;\n}", "why": "The property is align-items, with an s. A wrong name is ignored.", "right": ".row {\n  display: flex;\n  align-items: center;\n}"},
    {"wrong": ".row {\n  display: flex;\n  justify-content: middle;\n}", "why": "There is no value called middle. Use center, spelled the American way.", "right": ".row {\n  display: flex;\n  justify-content: center;\n}"}],
  "practice": [
    {"level": "Easy", "title": "Centre the row", "task": "<p>Put the three boxes in the centre of the row.</p>",
     "starter": page([".row {", "  display: flex;", "}"] + P_CSS, ROW, "Centre"),
     "solution": page([".row {", "  display: flex;", "  justify-content: center;", "}"] + P_CSS, ROW, "Centre"),
     "explain": pts("justify-content: center puts the items in the middle of the row.")},
    {"level": "Medium", "title": "Space them out", "task": "<p>Spread the boxes across the row and put 10 pixels between them.</p>",
     "starter": page([".row {", "  display: flex;", "}"] + P_CSS, ROW, "Spread"),
     "solution": page([".row {", "  display: flex;", "  justify-content: space-between;", "  gap: 10px;", "}"] + P_CSS, ROW, "Spread"),
     "explain": pts("space-between pushes the first and last items to the ends.", "gap is the smallest space between items.")},
    {"level": "Challenge", "title": "Line up at the bottom", "task": "<p>The row is 150 pixels tall. Line the boxes up along the bottom of the row.</p>",
     "starter": page([".row {", "  display: flex;", "  height: 150px;", "  border: 2px dashed gray;", "}"] + P_CSS, ROW, "Bottom"),
     "solution": page([".row {", "  display: flex;", "  height: 150px;", "  border: 2px dashed gray;", "  align-items: flex-end;", "}"] + P_CSS, ROW, "Bottom"),
     "explain": pts("align-items works from top to bottom.", "flex-end is the bottom of the row.")}]},
 {"id": "wrap-and-nav-bars", "lesson": "flex-wrap", "title": "Wrapping and nav bars",
  "intro": "<p>A flex row keeps every item on one line, so on a narrow screen the items squash. <strong>flex-wrap: wrap</strong> lets them keep their width and move onto a new line when the row is full. Use the <strong>Phone</strong>, <strong>Tablet</strong> and <strong>Desktop</strong> buttons above the preview to test it. A navigation bar puts these ideas together: a <code>ul</code> list of links inside a <code>nav</code>, with <code>list-style: none</code> to remove the bullets and <code>display: flex</code> on the list.</p>",
  "terms": terms("flex-wrap"),
  "steps": ["Give each card a width, such as <code>width: 200px;</code>.",
            "Add <code>flex-wrap: wrap;</code> to the flex container.",
            "Press Run, then press <strong>Phone</strong> to see the cards wrap.",
            "For a nav bar, put a <code>ul</code> of links inside <code>nav</code>.",
            "In the rule for <code>nav ul</code>, write <code>list-style: none;</code>, <code>display: flex;</code> and a <code>gap</code>.",
            "Set the list's <code>margin</code> and <code>padding</code> to 0 to remove the space on the left."],
  "images": [im("wrap"), im("navbar")],
  "example": {"title": "a nav bar", "intro": "<p>Click <strong>Try it</strong>. Then press <strong>Phone</strong>. Add <code>flex-wrap: wrap;</code> to the <code>nav ul</code> rule if the links do not fit.</p>",
              "code": page(NAV_CSS, NAV, "Nav bar"),
              "explain": ["The list is the flex container and each li is a flex item.", "list-style: none removes the bullets.", "margin: 0 and padding: 0 remove the space a list has on the left."]},
  "mistakes": [
    {"wrong": ".card {\n  flex-wrap: wrap;\n}", "why": "flex-wrap goes on the parent, the flex container, not on each card.", "right": ".cards {\n  display: flex;\n  flex-wrap: wrap;\n}"},
    {"wrong": "nav {\n  display: flex;\n}", "why": "The only child of nav is the ul, so the links stay one under another. Put flex on the list.", "right": "nav ul {\n  display: flex;\n}"},
    {"wrong": "nav ul {\n  display: flex;\n  bullets: none;\n}", "why": "There is no bullets property. Use list-style: none.", "right": "nav ul {\n  display: flex;\n  list-style: none;\n}"}],
  "practice": [
    {"level": "Easy", "title": "Let them wrap", "task": "<p>Make the cards move onto a new line when the row is full. Press <strong>Phone</strong> to test.</p>",
     "starter": page([".cards {", "  display: flex;", "  gap: 10px;", "}", ".card {", "  background: lightblue;", "  width: 200px;", "}"], ["<div class=\"cards\">"] + [f"  <div class=\"card\">{n}</div>" for n in ["Lion", "Tiger", "Bear", "Wolf"]] + ["</div>"], "Wrap"),
     "solution": page([".cards {", "  display: flex;", "  gap: 10px;", "  flex-wrap: wrap;", "}", ".card {", "  background: lightblue;", "  width: 200px;", "}"], ["<div class=\"cards\">"] + [f"  <div class=\"card\">{n}</div>" for n in ["Lion", "Tiger", "Bear", "Wolf"]] + ["</div>"], "Wrap"),
     "explain": pts("flex-wrap: wrap goes with display: flex on the parent.")},
    {"level": "Medium", "title": "Remove the bullets", "task": "<p>The nav links are in a row, but they still have bullets. Remove them.</p>",
     "starter": page(["nav ul {", "  display: block;", "}", "nav li {", "  display: inline-block;", "  margin-right: 20px;", "}"], NAV, "Bullets"),
     "solution": page(["nav ul {", "  list-style: none;", "  display: flex;", "  gap: 20px;", "  padding: 0;", "}"], NAV, "Bullets"),
     "explain": pts("list-style: none removes the bullets.", "display: flex and gap are a simpler way to make the row.")},
    {"level": "Challenge", "title": "A centred nav bar", "task": "<p>Build a nav bar with four links on a dark background, with the links in the centre of the bar.</p>",
     "starter": ["<!-- Write your nav bar here -->"],
     "solution": page(["nav {", "  background: black;", "  padding: 10px;", "}", "nav ul {", "  list-style: none;", "  display: flex;", "  justify-content: center;", "  gap: 20px;", "  margin: 0;", "  padding: 0;", "}", "nav a {", "  color: white;", "}"],
                      ["<nav>", "  <ul>", "    <li><a href=\"#\">Home</a></li>", "    <li><a href=\"#\">Games</a></li>", "    <li><a href=\"#\">News</a></li>", "    <li><a href=\"#\">Contact</a></li>", "  </ul>", "</nav>"], "Centred"),
     "explain": pts("justify-content: center puts the links in the middle of the bar.", "White link text is easy to read on a dark background.")}]},
]
notes = {"title": "Section 7 Notes: Page Layout",
         "summary": "Detailed notes for Section 7 of HTML and CSS Advanced: the semantic tags header, nav, main, footer, article, section and aside, why screen readers and search engines use them, and flexbox rows with display: flex, justify-content, gap, align-items and flex-wrap, with a navigation bar, diagrams, worked examples, common mistakes and practice tasks.",
         "concepts": concepts}
json.dump(notes, open(C2 / "notes-7.json", "w"), indent=1, ensure_ascii=False)
open(C2 / "notes-7.json", "a").write("\n")
print("concepts", len(concepts))
