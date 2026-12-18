"""Builds content/html-course-2/notes-10.json (Section 10 notes; key word cards and alt text come from make_html2_section10.py).
Run: python3 scripts/make_html2_notes10.py
Scripts cannot run in the editor, so the JavaScript notes only read the script and build the page it needs."""
import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from make_html2_section10 import T, ALT, C2, pg, CSS, CARDS, CARDS_CSS, BTN_CSS, JS_BODY   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], "say": T[n]["say"]} for n in names]


def im(key):
    return {"src": f"html-course-2/html2-head-{key}.svg", "alt": ALT[key]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def style(*lines):
    return ["<style>"] + ["  " + x for x in lines] + ["</style>"]


STYLE_CARDS = style(*CARDS_CSS)
STYLE_CARDS_MQ = style(*CARDS_CSS, "@media (max-width: 600px) {", "  .cards {", "    flex-direction: column;", "  }", "}")
PIC = ["<h1>Sunset</h1>", "<img src=\"images/sunset.jpg\" alt=\"A sunset over the sea\" width=\"600\">"]

concepts = [
 {"id": "head-and-metatags", "lesson": "metatags", "title": "The head and metatags",
  "intro": "<p>Every page has a <strong>head</strong> and a <strong>body</strong>. The body holds what the visitor sees. The head holds <strong>metadata</strong>: information about the page. A <strong>metatag</strong> has a <code>name</code> and a <code>content</code>. The <strong>charset</strong> tag comes first. The <strong>description</strong> may be shown by search engines. Google ignores the <strong>keywords</strong> tag. The <strong>author</strong> tag names who made the page.</p>",
  "terms": terms("head", "body", "metadata", "metatag", "charset", "description", "keywords", "author"),
  "steps": ["Write <code>&lt;head&gt;</code> before the body.",
            "Add <code>&lt;meta charset=\"utf-8\"&gt;</code> as the first line of the head.",
            "Add a <code>title</code> that names this page.",
            "Add <code>&lt;meta name=\"description\" content=\"...\"&gt;</code> with one or two clear sentences.",
            "Give every page its own title and description."],
  "images": [im("parts"), im("search")],
  "example": {"title": "a complete head", "intro": "<p>Click <strong>Try it</strong> and press Run. Only the body shows on the page.</p>",
              "code": pg("Robot Club", ["<h1>Robot Club</h1>", "<p>We build robots after school.</p>"], head=["<meta name=\"author\" content=\"Sam Lee\">"], desc="A friendly after-school club where you build and program robots."), "files": {"styles.css": CSS},
              "explain": ["The charset is first.", "The title, description and author are in the head, so they do not show on the page."]},
  "mistakes": [
    {"wrong": "<body>\n  <title>My page</title>", "why": "The title is information about the page, so it belongs in the head.", "right": "<head>\n  <title>My page</title>\n</head>"},
    {"wrong": "<meta name=\"description\" text=\"A club\">", "why": "The words of a metatag go in the content attribute.", "right": "<meta name=\"description\" content=\"A club\">"},
    {"wrong": "<meta name=\"keywords\" content=\"robots\"> (to rank higher)", "why": "Google ignores the keywords tag. Write a clear title and description instead.", "right": "<meta name=\"description\" content=\"We build robots.\">"}],
  "practice": [
    {"level": "Easy", "title": "Add the title", "task": "<p>Add the title <em>Chess Club</em> to the head.</p>",
     "starter": ["<!DOCTYPE html>", "<html>", "  <head>", "    <meta charset=\"utf-8\">", "    <!-- Add the title here -->", "  </head>", "  <body>", "    <h1>Chess Club</h1>", "  </body>", "</html>"],
     "solution": pg("Chess Club", ["<h1>Chess Club</h1>"], css=False), "explain": pts("The title goes in the head.")},
    {"level": "Medium", "title": "Fix the description", "task": "<p>The description has its words in the wrong attribute. Press Check your code, then fix it.</p>",
     "starter": pg("Club", ["<h1>Club</h1>"], css=False, head=["<meta name=\"description\" text=\"We play chess.\">"]),
     "solution": pg("Club", ["<h1>Club</h1>"], css=False, desc="We play chess."), "explain": pts("Words go in content.")},
    {"level": "Challenge", "title": "A full head", "task": "<p>Write a head with the charset, a title, a description and an author.</p>",
     "starter": ["<!DOCTYPE html>", "<html>", "  <head>", "    <!-- Write the head here -->", "  </head>", "  <body>", "    <h1>Art Club</h1>", "  </body>", "</html>"],
     "solution": pg("Art Club", ["<h1>Art Club</h1>"], css=False, head=["<meta name=\"author\" content=\"Ana Cruz\">"], desc="The school art club meets on Fridays to paint and draw."),
     "explain": pts("Charset first, then the other tags.")}]},
 {"id": "viewport-notes", "lesson": "viewport", "title": "The viewport",
  "intro": "<p>The <strong>viewport</strong> is the part of the screen where the page is drawn. Without help, a phone draws a page wide and shrinks it. The tag with <strong>width=device-width</strong> makes the page as wide as the screen, and <strong>initial-scale</strong>=1 means no zoom. Computer browsers ignore it, so test on a real phone too.</p>",
  "terms": terms("viewport", "device-width", "initial-scale"),
  "steps": ["Open the head of the page.", "Add <code>&lt;meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"&gt;</code>.", "Do the same on every page of the website.", "Test with the Phone button, and on a real phone if you can."],
  "images": [im("viewport")],
  "example": {"title": "a page with a viewport tag", "intro": "<p>Click <strong>Try it</strong>. This editor is not a real phone, so the tag does not change it.</p>",
              "code": pg("Robot Club", ["<h1>Robot Club</h1>", "<p>We build robots.</p>"], css=False, vp=True),
              "explain": ["The viewport tag is in the head.", "A real phone draws this page at the width of its screen."]},
  "mistakes": [
    {"wrong": "<meta name=\"viewport\" content=\"width=device, initial-scale=1\">", "why": "The setting is width=device-width, with a hyphen.", "right": "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"},
    {"wrong": "(the viewport tag only on index.html)", "why": "Every page needs it, or visitors get tiny text on the other pages.", "right": "the viewport tag in the head of every page"}],
  "practice": [
    {"level": "Easy", "title": "Add the tag", "task": "<p>Add the viewport tag to the head.</p>",
     "starter": pg("Club", ["<h1>Club</h1>"], css=False, head=["<!-- Add the viewport tag here -->"]), "solution": pg("Club", ["<h1>Club</h1>"], css=False, vp=True), "explain": pts("It goes in the head.")},
    {"level": "Medium", "title": "Fix the setting", "task": "<p>Fix the viewport tag.</p>",
     "starter": pg("Club", ["<h1>Club</h1>"], css=False, head=["<meta name=\"viewport\" content=\"width=device, initial-scale=1\">"]), "solution": pg("Club", ["<h1>Club</h1>"], css=False, vp=True), "explain": pts("width=device-width.")},
    {"level": "Challenge", "title": "Both pages", "task": "<p>Add the viewport tag to both pages.</p>",
     "starter": pg("Home", ["<h1>Home</h1>"], head=["<!-- Viewport tag -->"]), "files": {"about.html": pg("About", ["<h1>About</h1>"], head=["<!-- Viewport tag -->"]), "styles.css": CSS},
     "solution": pg("Home", ["<h1>Home</h1>"], vp=True), "solution_files": {"about.html": pg("About", ["<h1>About</h1>"], vp=True), "styles.css": CSS}, "explain": pts("Every page needs it.")}]},
 {"id": "media-queries-notes", "lesson": "media-queries", "title": "Media queries",
  "intro": "<p><strong>Responsive design</strong> means a page changes its layout to fit the screen. A <strong>media query</strong> is a rule that only works when the screen meets a condition. <strong>max-width</strong>: 600px means 600px wide or narrower. The width where the layout changes is the <strong>breakpoint</strong>. Write the media query after the normal rules so it wins.</p>",
  "terms": terms("responsive", "media query", "breakpoint", "max-width query"),
  "steps": ["Write the normal rules first, for wide screens.", "After them, write <code>@media (max-width: 600px) { }</code>.", "Inside the curly brackets, write the rules that change on phones.", "Press Desktop, Tablet and Phone to test."],
  "images": [im("media")],
  "example": {"title": "cards that stack", "intro": "<p>Click <strong>Try it</strong>, press Run, then use the Phone and Desktop buttons.</p>",
              "code": pg("Robot Club", CARDS, css=False, vp=True, head=STYLE_CARDS_MQ),
              "explain": ["The cards sit in a row on wide screens.", "At 600px or narrower, the media query puts them in a column."]},
  "mistakes": [
    {"wrong": "@media (min-width: 600px) { nav { flex-direction: column; } }", "why": "min-width means 600px or wider, so phones are left out.", "right": "@media (max-width: 600px) { nav { flex-direction: column; } }"},
    {"wrong": "(the media query before the normal rules)", "why": "The later rule wins when two clash, so the normal rule would beat the media query.", "right": "(the media query after the normal rules)"},
    {"wrong": "@media (max-width: 600) { ... }", "why": "The width needs a unit: 600px.", "right": "@media (max-width: 600px) { ... }"}],
  "practice": [
    {"level": "Easy", "title": "Change the colour on phones", "task": "<p>Add a media query so the heading is red on screens 600px wide or narrower.</p>",
     "starter": pg("Test", ["<h1>Hello</h1>"], css=False, head=style("h1 {", "  color: navy;", "}", "/* Add the media query here */")),
     "solution": pg("Test", ["<h1>Hello</h1>"], css=False, head=style("h1 {", "  color: navy;", "}", "@media (max-width: 600px) {", "  h1 {", "    color: red;", "  }", "}")), "explain": pts("Put it after the normal rule.")},
    {"level": "Medium", "title": "Fix the breakpoint", "task": "<p>The cards should stack on phones. Fix the media query.</p>",
     "starter": pg("Robot Club", CARDS, css=False, vp=True, head=style(*CARDS_CSS, "@media (min-width: 600px) {", "  .cards {", "    flex-direction: column;", "  }", "}")),
     "solution": pg("Robot Club", CARDS, css=False, vp=True, head=STYLE_CARDS_MQ), "explain": pts("max-width is for narrow screens.")},
    {"level": "Challenge", "title": "Smaller cards on phones", "task": "<p>On screens 600px wide or narrower, put the cards in a column and make each card <code>100%</code> wide.</p>",
     "starter": pg("Robot Club", CARDS, css=False, vp=True, head=STYLE_CARDS),
     "solution": pg("Robot Club", CARDS, css=False, vp=True, head=style(*CARDS_CSS, "@media (max-width: 600px) {", "  .cards {", "    flex-direction: column;", "  }", "  .card {", "    width: auto;", "  }", "}")),
     "explain": pts("A media query can hold several rules.")}]},
 {"id": "flexible-pictures-notes", "lesson": "flexible-pictures", "title": "Pictures that shrink to fit",
  "intro": "<p>A picture wider than the screen <strong>overflows</strong>, and the visitor must scroll sideways. <strong>max-width: 100%</strong> stops a picture being wider than its box. <strong>height: auto</strong> keeps its shape.</p>",
  "terms": terms("overflow", "max-width 100", "height auto"),
  "steps": ["Add <code>img { max-width: 100%; height: auto; }</code> to your stylesheet.", "Press Phone to check that nothing is cut off.", "Keep the width attribute: it sets the size on wide screens."],
  "images": [im("pictures")],
  "example": {"title": "a picture that fits", "intro": "<p>Click <strong>Try it</strong>, press Run, then press Phone and Desktop.</p>",
              "code": pg("Sunset", PIC, css=False, vp=True, head=style("img {", "  max-width: 100%;", "  height: auto;", "}")),
              "explain": ["On Phone, the picture shrinks to the screen.", "On Desktop, it keeps its own width, 600px."]},
  "mistakes": [
    {"wrong": "img { max-width: 100%; height: 100px; }", "why": "A fixed height squashes the picture when its width shrinks.", "right": "img { max-width: 100%; height: auto; }"},
    {"wrong": "img { width: 600px; }", "why": "A fixed width cannot shrink, so a phone page scrolls sideways.", "right": "img { max-width: 100%; }"}],
  "practice": [
    {"level": "Easy", "title": "Fit the picture", "task": "<p>Add a rule so the picture never gets wider than its box.</p>",
     "starter": pg("Sunset", PIC, css=False, vp=True, head=style("/* Write the img rule here */")),
     "solution": pg("Sunset", PIC, css=False, vp=True, head=style("img {", "  max-width: 100%;", "}")), "explain": pts("max-width: 100%.")},
    {"level": "Medium", "title": "Stop the squashing", "task": "<p>The picture looks squashed. Fix the rule.</p>",
     "starter": pg("Sunset", PIC, css=False, vp=True, head=style("img {", "  max-width: 100%;", "  height: 100px;", "}")),
     "solution": pg("Sunset", PIC, css=False, vp=True, head=style("img {", "  max-width: 100%;", "  height: auto;", "}")), "explain": pts("height: auto.")},
    {"level": "Challenge", "title": "A gallery", "task": "<p>Make both pictures fit a phone and keep their shape.</p>",
     "starter": pg("Gallery", ["<img src=\"images/sunset.jpg\" alt=\"A sunset\" width=\"600\">", "<img src=\"images/tree.png\" alt=\"A tree\" width=\"400\">"], css=False, vp=True, head=style("/* Write the img rule here */")),
     "solution": pg("Gallery", ["<img src=\"images/sunset.jpg\" alt=\"A sunset\" width=\"600\">", "<img src=\"images/tree.png\" alt=\"A tree\" width=\"400\">"], css=False, vp=True, head=style("img {", "  max-width: 100%;", "  height: auto;", "}")),
     "explain": pts("One rule styles every picture.")}]},
 {"id": "three-layers-notes", "lesson": "three-layers", "title": "Three layers and a peek at JavaScript",
  "intro": "<p>A page has three layers: the <strong>content layer</strong> (HTML), the <strong>presentation layer</strong> (CSS) and the <strong>behaviour layer</strong> (JavaScript). JavaScript goes in a <strong>script tag</strong>. It reacts to an <strong>event</strong>, such as a click. The editor cannot run scripts, so here you read them and build the page they need. The script finds tags by their <code>id</code>.</p>",
  "terms": terms("content layer", "presentation layer", "behaviour layer", "script tag", "event"),
  "steps": ["Write the content in HTML.", "Style it with CSS.", "Give the tags the ids the script needs.", "Add the script at the end of the body.", "Keep each layer separate."],
  "images": [im("layers")],
  "example": {"title": "a button and a script", "intro": "<p>Click <strong>Try it</strong>. The button shows, but the editor does not run the script. On a real website, a click shows a message.</p>",
              "code": pg("Hello", JS_BODY[:2][:0] + ["<button id=\"hello\">Say hello</button>", "<p id=\"message\"></p>"] + JS_BODY[2:], css=False, head=style(*BTN_CSS)),
              "explain": ["The ids match the script.", "The style block is the presentation layer."]},
  "mistakes": [
    {"wrong": "<button id=\"helo\">", "why": "The script looks for hello, so it cannot find a button called helo.", "right": "<button id=\"hello\">"},
    {"wrong": "(styles written in the script)", "why": "Keep looks in CSS and behaviour in JavaScript, so each layer is easy to change.", "right": "button { background: navy; }"}],
  "practice": [
    {"level": "Easy", "title": "Add the button", "task": "<p>Add the button the script needs.</p>",
     "starter": pg("Hello", ["<!-- Add the button here -->", "<p id=\"message\"></p>"] + JS_BODY[2:], css=False),
     "solution": pg("Hello", ["<button id=\"hello\">Say hello</button>", "<p id=\"message\"></p>"] + JS_BODY[2:], css=False), "explain": pts("The id must match the script.")},
    {"level": "Medium", "title": "Fix the id", "task": "<p>The paragraph id does not match the script. Fix it.</p>",
     "starter": pg("Hello", ["<button id=\"hello\">Say hello</button>", "<p id=\"msg\"></p>"] + JS_BODY[2:], css=False),
     "solution": pg("Hello", ["<button id=\"hello\">Say hello</button>", "<p id=\"message\"></p>"] + JS_BODY[2:], css=False), "explain": pts("The script uses message.")},
    {"level": "Challenge", "title": "Style the button", "task": "<p>Give the button a green background in the style block.</p>",
     "starter": pg("Hello", ["<button id=\"hello\">Say hello</button>", "<p id=\"message\"></p>"] + JS_BODY[2:], css=False, head=style("/* Style the button here */")),
     "solution": pg("Hello", ["<button id=\"hello\">Say hello</button>", "<p id=\"message\"></p>"] + JS_BODY[2:], css=False, head=style("button {", "  background: green;", "  color: white;", "}")),
     "explain": pts("CSS changes the look. The script is untouched.")}]},
]
notes = {"title": "Section 10 Notes: Responsive Design and the Head",
         "summary": "Detailed notes for Section 10 of HTML and CSS Advanced: the head and body, metatags, the viewport, media queries, pictures that shrink to fit, and the three layers of a web page with a peek at JavaScript.",
         "concepts": concepts}
json.dump(notes, open(C2 / "notes-10.json", "w"), indent=1, ensure_ascii=False)
open(C2 / "notes-10.json", "a").write("\n")
print("concepts", len(concepts))
