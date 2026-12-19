"""Builds content/html-course-2/section-10.json (HTML and CSS Advanced, Section 10 Responsive Design and the Head).
Run: python3 scripts/make_html2_section10.py
Diagrams come from scripts/make_html2_diagrams.py (section_10). Notes: scripts/make_html2_notes10.py reuses T, ALT, REM and the page helpers.
New check types in use: meta (a named metatag, or charset), css_rule with media, at_width (computed at a phone width).
The preview cannot run JavaScript (it is sandboxed), so the JavaScript peek in lesson 6 is read, predict and fill in the gaps, and the
task builds the button and message box that the script needs. at_width cannot test picture widths (style checks draw pages without
their pictures), so picture tasks use css_rule checks.
No Exam corner (Mark, 18 Dec 2026)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html2_section2 import C2, VALID, img, L, page, rule, shows   # noqa: E402,F401
from make_html2_section3 import cnt, lacks, has, changed              # noqa: E402,F401
from make_html2_section9 import attr_, on                             # noqa: E402,F401

PICS = Path(__file__).resolve().parent.parent / "images" / "html-course-2"


def alt_of(name):
    """The longer alt text is the <title> of the diagram, so the two always match."""
    return re.search(r"<title>(.*?)</title>", (PICS / f"{name}.svg").read_text(encoding="utf-8"), re.S).group(1)


ALT = {k: alt_of(f"html2-head-{k}") for k in ["parts", "search", "viewport", "media", "pictures", "layers"]}

VIEWPORT = "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"


def pg(title, body, css=True, head=None, vp=False, desc=None):
    """A whole page. The head starts with the charset, then (optional) the viewport and description, then the lines in head, the title and the stylesheet link."""
    h = ["<meta charset=\"utf-8\">"]
    if vp:
        h.append(VIEWPORT)
    if desc:
        h.append(f"<meta name=\"description\" content=\"{desc}\">")
    h += list(head or []) + [f"<title>{title}</title>"]
    if css:
        h.append("<link rel=\"stylesheet\" href=\"styles.css\">")
    return ["<!DOCTYPE html>", "<html>", "  <head>"] + ["    " + x for x in h] + ["  </head>", "  <body>"] + ["    " + b if b else "" for b in body] + ["  </body>", "</html>"]


def meta(name, label, fail, content=None, page_=None, charset=False):
    c = {"type": "meta", "label": label, "fail": fail}
    if charset:
        c["charset"] = True
    else:
        c["name"] = name
    if content is not None:
        c["content"] = content
    if page_:
        c["page"] = page_
    return c


def at(width, selector, prop, is_, label, fail, page_=None):
    """at_width: the page really shows this value when it is drawn this wide."""
    c = {"type": "at_width", "width": width, "selector": selector, "prop": prop, "is": is_, "label": label, "fail": fail}
    if page_:
        c["page"] = page_
    return c


def in_media(sel, prop, value, media, label, fail, file=None):
    """css_rule check: the rule is inside an @media group whose condition contains `media`."""
    c = {"type": "css_rule", "selector": sel, "prop": prop, "value": value, "media": media, "label": label, "fail": fail}
    if file:
        c["file"] = file
    return c


def css_rule_in(sel, prop, value, label, fail, file=None):
    c = {"type": "css_rule", "selector": sel, "prop": prop, "value": value, "label": label, "fail": fail}
    if file:
        c["file"] = file
    return c


T = {
    "head": {"word": "head", "say": "Holds information about the page. Most of it does not show on the page.", "eg": "<head> ... </head>", "mark": "head"},
    "body": {"word": "body", "say": "Holds everything the visitor sees on the page.", "eg": "<body> <h1>Hello</h1> </body>", "mark": "body"},
    "metadata": {"word": "metadata", "say": "Information about the page, not part of the page. Browsers and search engines read it.", "eg": "the title, the description, the author", "mark": "title"},
    "metatag": {"word": "metatag", "say": "A tag in the head that gives information about the page. It has no closing tag.", "eg": "<meta name=\"author\" content=\"Sam\">", "mark": "<meta"},
    "charset": {"word": "charset", "say": "Says which letters and symbols the page uses. Use UTF-8.", "eg": "<meta charset=\"utf-8\">", "mark": "charset"},
    "description": {"word": "description", "say": "A short summary of the page. A search engine may show it under the title.", "eg": "<meta name=\"description\" content=\"We build robots.\">", "mark": "description"},
    "keywords": {"word": "keywords", "say": "A list of words about the page. Google ignores it, so you do not need it.", "eg": "<meta name=\"keywords\" content=\"robots, club\">", "mark": "keywords"},
    "author": {"word": "author", "say": "The name of the person who made the page.", "eg": "<meta name=\"author\" content=\"Sam\">", "mark": "author"},
    "viewport": {"word": "viewport", "say": "The part of the screen where the page is drawn.", "eg": "<meta name=\"viewport\" content=\"width=device-width\">", "mark": "viewport"},
    "device-width": {"word": "width=device-width", "say": "Makes the page as wide as the phone's screen.", "eg": "content=\"width=device-width\"", "mark": "width=device-width"},
    "initial-scale": {"word": "initial-scale", "say": "How zoomed in the page starts. 1 means no zoom.", "eg": "initial-scale=1", "mark": "initial-scale=1"},
    "responsive": {"word": "responsive design", "say": "A page that changes its layout to fit the screen.", "eg": "three cards in a row, then in a column", "mark": "column"},
    "media query": {"word": "media query", "say": "A rule that only works when the screen meets a condition, such as being narrow.", "eg": "@media (max-width: 600px) { ... }", "mark": "@media"},
    "breakpoint": {"word": "breakpoint", "say": "The screen width where the layout changes, such as 600px.", "eg": "(max-width: 600px)", "mark": "600px"},
    "max-width query": {"word": "max-width", "say": "In a media query: the screen is this wide or narrower.", "eg": "@media (max-width: 600px)", "mark": "max-width"},
    "overflow": {"word": "overflow", "say": "When something is wider than its box and sticks out, so the page scrolls sideways.", "eg": "a 600px picture on a 390px phone", "mark": "600px"},
    "max-width 100": {"word": "max-width: 100%", "say": "A picture never gets wider than the box it is in.", "eg": "img { max-width: 100%; }", "mark": "max-width: 100%"},
    "height auto": {"word": "height: auto", "say": "Keeps the picture's shape when its width changes.", "eg": "img { height: auto; }", "mark": "height: auto"},
    "content layer": {"word": "content layer", "say": "HTML: the words, pictures and links.", "eg": "<button>Say hello</button>", "mark": "button"},
    "presentation layer": {"word": "presentation layer", "say": "CSS: how the page looks.", "eg": "button { background: navy; }", "mark": "background"},
    "behaviour layer": {"word": "behaviour layer", "say": "JavaScript: what the page does when someone clicks or types.", "eg": "show a message when the button is clicked", "mark": "click"},
    "script tag": {"word": "script tag", "say": "Holds JavaScript code.", "eg": "<script> ... </script>", "mark": "<script>"},
    "event": {"word": "event", "say": "Something that happens on a page, such as a click.", "eg": "addEventListener(\"click\", ...)", "mark": "click"},
}

REM = {
    1: ["The head holds information about the page. The body holds what the visitor sees.", "The <code>title</code>, <code>meta</code>, <code>link</code>, <code>style</code> and <code>base</code> tags go in the head."],
    2: ["A metatag has a <code>name</code> and a <code>content</code>, such as <code>name=\"description\"</code>.", "Put <code>&lt;meta charset=\"utf-8\"&gt;</code> first in the head.", "Write a description of one or two clear sentences.", "Google ignores the keywords tag."],
    3: ["Add <code>&lt;meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"&gt;</code> to the head of every page.", "Without it, a phone draws the page wide, then shrinks it, so the text is tiny."],
    4: ["<code>@media (max-width: 600px) { ... }</code> holds rules that only work on screens 600px wide or narrower.", "Put it after the normal rules, so it wins.", "Use the Phone, Tablet and Desktop buttons to see it work."],
    5: ["<code>img { max-width: 100%; height: auto; }</code> makes every picture shrink to fit.", "A picture with a fixed width in px can make a phone page scroll sideways."],
    6: ["HTML is the content, CSS is the presentation, and JavaScript is the behaviour.", "Keep each layer in its own place, so you can change one without breaking the others."],
    7: ["Every page needs <code>charset</code>, a title, a viewport tag and a description in its head.", "A media query changes the layout on phones, and <code>max-width: 100%</code> keeps pictures on the screen."],
}

CSS = ["body {", "  font-family: Arial, sans-serif;", "}", "h1 {", "  color: navy;", "}"]
CARDS_CSS = ["body {", "  font-family: Arial, sans-serif;", "  margin: 0;", "  padding: 12px;", "}", "h1 {", "  color: navy;", "}", ".cards {", "  display: flex;", "  gap: 12px;", "}", ".card {", "  background: #dbeafe;", "  border: 2px solid #1e3a8a;", "  padding: 12px;", "  width: 150px;", "}"]
CARDS = ["<h1>Robot Club</h1>", "<div class=\"cards\">", "  <div class=\"card\">Build</div>", "  <div class=\"card\">Code</div>", "  <div class=\"card\">Race</div>", "</div>"]

lessons = []

# ---------- Lesson 1: head and body ----------
lessons.append({"id": "head-and-body", "title": "The Head and the Body",
 "summary": "Remember what goes in the head and what goes in the body, and see what a visitor sees and what only browsers and search engines read.",
 "steps": [
  {"type": "learn", "title": "Two parts of every page",
   "html": "<p>Every page has two parts. The <strong>head</strong> holds information about the page. Most of it does not show on the page. The browser and search engines read it.</p><!--term-->"
           "<p>The <strong>body</strong> holds everything the visitor sees: headings, paragraphs, pictures and links.</p><!--term-->"
           "<p>Information about the page is called <strong>metadata</strong>. The title, the description and the author's name are all metadata. Look at the picture.</p><!--term-->",
   "terms": [T["head"], T["body"], T["metadata"]],
   "image": img("html2-head-parts", ALT["parts"]),
   "code": pg("Robot Club", ["<h1>Robot Club</h1>", "<p>We build robots after school.</p>"], desc="A friendly after-school club for building robots."), "files": {"styles.css": CSS},
   "after": "<ul><li>Try it. Press Run. The preview shows only what is in the body.</li><li>The title is in the head. It shows in the browser tab, not on the page.</li><li>Change the words in the title, then press Run. The page does not change.</li></ul>",
   "cheat": [{"code": "<head> ... </head>", "say": "Information about the page."}, {"code": "<body> ... </body>", "say": "What the visitor sees."}, {"code": "<title>Robot Club</title>", "say": "The name in the browser tab. It goes in the head."}]},
  {"type": "quiz", "ask": "Which of these goes in the head?",
   "options": ["The title tag", "A heading", "A paragraph", "A picture"], "answer": 0,
   "explain": "The title is information about the page, so it goes in the head. Headings, paragraphs and pictures are for the visitor, so they go in the body."},
  {"type": "quiz", "ask": "True or false? Everything in the head is drawn on the page.",
   "options": ["True", "False"], "answer": 1,
   "explain": "The head holds information about the page. The browser uses it, but most of it is not drawn on the page."},
  {"type": "quiz", "predict": True, "ask": "Predict what the preview shows. Choose your answer, then run it to check.",
   "code": pg("Secret title", ["<p>Hello from the body!</p>"], css=False, desc="Hidden words for search engines."),
   "options": ["Only the words Hello from the body!", "Hello from the body! and the title", "Hello from the body! and the description", "Nothing at all"], "answer": 0,
   "explain": "Only the body is drawn on the page. The title shows in the browser tab, and the description is for search engines.",
   "remember": REM[1]},
  {"type": "fill", "ask": "Complete the page. Put each part in the right place.",
   "code": L("<html>", "  <[[head]]>", "    <[[meta]] charset=\"utf-8\">", "    <title>Space Club</title>", "  </head>", "  <[[body]]>", "    <h1>Space Club</h1>", "  </body>", "</html>"),
   "extra": ["header", "main", "link"],
   "explain": "The head holds information about the page, such as the charset and the title. The body holds what the visitor sees."},
  {"type": "code", "title": "Spot the bug: the title is in the wrong place",
   "html": "<p>The title should be in the head, but it was written in the body. Press <strong>Check your code</strong>, then move it into the head.</p>",
   "starter": ["<!DOCTYPE html>", "<html>", "  <head>", "    <meta charset=\"utf-8\">", "  </head>", "  <body>", "    <title>Robot Club</title>", "    <h1>Robot Club</h1>", "  </body>", "</html>"],
   "hint": "Cut the title line from the body and paste it inside the head, under the meta tag.",
   "checks": [cnt("head title", "The title is in the head", "Move <code>&lt;title&gt;Robot Club&lt;/title&gt;</code> into the head."), cnt("body h1", "The heading is in the body", "Keep the <code>h1</code> inside the body."), VALID],
   "solution": ["<!DOCTYPE html>", "<html>", "  <head>", "    <meta charset=\"utf-8\">", "    <title>Robot Club</title>", "  </head>", "  <body>", "    <h1>Robot Club</h1>", "  </body>", "</html>"]},
  {"type": "code", "title": "Your turn: add a head",
   "html": "<p>This page has a body but no head. Add a <strong>head</strong> before the body, with:</p><ul><li>a <code>meta</code> tag with <code>charset=\"utf-8\"</code></li><li>a <strong>title</strong>, <em>Chess Club</em></li></ul>",
   "starter": ["<!DOCTYPE html>", "<html>", "  <!-- Add the head here -->", "  <body>", "    <h1>Chess Club</h1>", "    <p>We play on Mondays.</p>", "  </body>", "</html>"],
   "hint": "<head> <meta charset=\"utf-8\"> <title>Chess Club</title> </head>, written before <body>.",
   "checks": [meta(None, "The head has charset utf-8", "Add <code>&lt;meta charset=\"utf-8\"&gt;</code> to the head.", content="utf-8", charset=True),
              cnt("head title", "The head has a title", "Add <code>&lt;title&gt;Chess Club&lt;/title&gt;</code> to the head."),
              cnt("body h1", "The heading is in the body", "Keep the <code>h1</code> inside the body."), VALID],
   "solution": ["<!DOCTYPE html>", "<html>", "  <head>", "    <meta charset=\"utf-8\">", "    <title>Chess Club</title>", "  </head>", "  <body>", "    <h1>Chess Club</h1>", "    <p>We play on Mondays.</p>", "  </body>", "</html>"]},
 ]})

# ---------- Lesson 2: metatags ----------
lessons.append({"id": "metatags", "title": "Metatags",
 "summary": "Add metatags to the head: the charset, a description that search engines may show, and the author's name.",
 "steps": [
  {"type": "learn", "title": "Tags that describe the page",
   "html": "<p>A <strong>metatag</strong> is a tag in the head that gives information about the page. It has no closing tag. Most have two attributes: a <code>name</code> and a <code>content</code>.</p><!--term-->"
           "<p>The most important one is <strong>charset</strong>. It tells the browser which letters and symbols the page uses. Use <code>utf-8</code>, which covers almost every language. Put it first in the head.</p><!--term-->",
   "terms": [T["metatag"], T["charset"]],
   "code": pg("Robot Club", ["<h1>Robot Club</h1>", "<p>Welcome, caf\u00e9 lovers and robot builders!</p>"]), "files": {"styles.css": CSS},
   "after": "<ul><li>Try it. Press Run. The \u00e9 in caf\u00e9 shows correctly because of the charset.</li><li>Delete the charset line and press Run. In this editor the page may look the same, but a real server could show odd symbols.</li><li>Always write the charset first, so the browser knows how to read the rest.</li></ul>",
   "cheat": [{"code": "<meta charset=\"utf-8\">", "say": "Which letters and symbols the page uses."}, {"code": "<meta name=\"author\" content=\"Sam\">", "say": "A metatag with a name and a content."}]},
  {"type": "learn", "title": "Telling search engines about your page",
   "html": "<p>The <strong>description</strong> is a short summary of the page. A search engine may show it under the title in its results. Write one or two clear sentences. Look at the picture.</p><!--term-->"
           "<p>The <strong>keywords</strong> metatag is a list of words about the page. It used to help, but Google ignores it now. You do not need it.</p><!--term-->"
           "<p>The <strong>author</strong> metatag holds the name of the person who made the page.</p><!--term-->",
   "terms": [T["description"], T["keywords"], T["author"]],
   "image": img("html2-head-search", ALT["search"]),
   "code": pg("Robot Club", ["<h1>Robot Club</h1>", "<p>We build robots after school.</p>"], head=["<meta name=\"author\" content=\"Sam Lee\">"], desc="A friendly after-school club where you build and program your own robots."), "files": {"styles.css": CSS},
   "after": "<ul><li>Try it. None of these tags shows on the page. They are for browsers and search engines.</li><li>Change the description to describe your own club.</li><li>Every page needs its own title and its own description.</li></ul>",
   "cheat": [{"code": "<meta name=\"description\" content=\"...\">", "say": "A short summary a search engine may show."}, {"code": "<meta name=\"author\" content=\"Sam\">", "say": "Who made the page."}]},
  {"type": "quiz", "ask": "Which metatag should come first in the head?",
   "options": ["<code>&lt;meta charset=\"utf-8\"&gt;</code>", "<code>&lt;meta name=\"author\" content=\"Sam\"&gt;</code>", "<code>&lt;meta name=\"keywords\" content=\"robots\"&gt;</code>", "<code>&lt;meta name=\"description\" content=\"A club\"&gt;</code>"], "answer": 0,
   "explain": "The charset comes first, so the browser knows how to read everything after it."},
  {"type": "quiz", "ask": "True or false? Google uses the keywords metatag to decide where your page appears.",
   "options": ["True", "False"], "answer": 1,
   "explain": "Google does not use the keywords tag, so it has no effect. A clear title and description matter more."},
  {"type": "quiz", "predict": True, "ask": "The head has four metatags. Predict how many of them show on the page. Choose your answer, then run it to check.",
   "code": pg("Robot Club", ["<h1>Robot Club</h1>", "<p>We build robots.</p>"], css=False, head=["<meta name=\"author\" content=\"Sam Lee\">", "<meta name=\"keywords\" content=\"robots, club, school\">"], desc="A club for building robots."),
   "options": ["None of them", "All four", "Only the description", "Only the author"], "answer": 0,
   "explain": "Metatags are information about the page. They are read by browsers and search engines, and they are not drawn on the page.",
   "remember": REM[2]},
  {"type": "fill", "ask": "Complete the head: the charset and a description.",
   "code": L("<head>", "  <meta [[charset]]=\"utf-8\">", "  <[[meta]] [[name]]=\"description\" [[content]]=\"We build robots.\">", "</head>"),
   "extra": ["title", "text", "href"],
   "explain": "charset is an attribute of its own. The description is a meta tag with a name, and its words go in content."},
  {"type": "code", "title": "Spot the bug: the description is empty",
   "html": "<p>A search engine cannot read this description, because its words are in the wrong attribute. Press <strong>Check your code</strong> and fix it.</p>",
   "starter": pg("Robot Club", ["<h1>Robot Club</h1>"], css=False, head=["<meta name=\"description\" text=\"We build robots after school.\">"]),
   "hint": "The words of a metatag go in the content attribute, not text.",
   "checks": [meta("description", "The description metatag has its words in content", "Change <code>text=</code> to <code>content=</code>."), VALID],
   "solution": pg("Robot Club", ["<h1>Robot Club</h1>"], css=False, desc="We build robots after school.")},
  {"type": "code", "title": "Your turn: the head of a school club",
   "html": "<p>Write the head for the page of a school club. It needs:</p><ul><li><code>charset</code> <strong>utf-8</strong></li><li>a <strong>title</strong></li><li>a <strong>description</strong> of one or two sentences, about your club</li><li>an <strong>author</strong> metatag with your name</li></ul>",
   "starter": ["<!DOCTYPE html>", "<html>", "  <head>", "    <!-- Write the head here -->", "  </head>", "  <body>", "    <h1>Our club</h1>", "  </body>", "</html>"],
   "hint": "<meta charset=\"utf-8\">, <title>Our club</title>, <meta name=\"description\" content=\"...\"> and <meta name=\"author\" content=\"...\">",
   "checks": [meta(None, "The head has charset utf-8", "Add <code>&lt;meta charset=\"utf-8\"&gt;</code>.", content="utf-8", charset=True),
              cnt("head title", "The head has a title", "Add a <code>title</code> to the head."),
              meta("description", "The head has a description", "Add <code>&lt;meta name=\"description\" content=\"...\"&gt;</code> with your own words."),
              meta("author", "The head has an author", "Add <code>&lt;meta name=\"author\" content=\"...\"&gt;</code> with your name."), VALID],
   "solution": ["<!DOCTYPE html>", "<html>", "  <head>", "    <meta charset=\"utf-8\">", "    <title>Our club</title>", "    <meta name=\"description\" content=\"Our school club meets every week to learn and have fun.\">", "    <meta name=\"author\" content=\"Sam Lee\">", "  </head>", "  <body>", "    <h1>Our club</h1>", "  </body>", "</html>"]},
 ]})

# ---------- Lesson 3: viewport ----------
V_HOME = pg("Robot Club", ["<h1>Robot Club</h1>", "<p>We build robots after school.</p>"], vp=True)
V_ABOUT = pg("About us", ["<h1>About us</h1>", "<p>We meet on Mondays.</p>"], vp=True)
lessons.append({"id": "viewport", "title": "The Viewport",
 "summary": "Add the viewport metatag so a phone draws your page at the width of its screen instead of shrinking a wide page.",
 "steps": [
  {"type": "learn", "title": "Why phones need a viewport tag",
   "html": "<p>The <strong>viewport</strong> is the part of the screen where the page is drawn. On a computer, it is the browser window.</p><!--term-->"
           "<p>A phone does not know that your page was made for small screens. Without help, it draws the page as if the screen were wide, then shrinks everything to fit. The text becomes tiny. Look at the picture.</p>"
           "<p>The viewport metatag fixes this. <strong>width=device-width</strong> makes the page as wide as the phone's screen.</p><!--term-->"
           "<p><strong>initial-scale</strong> sets how zoomed in the page starts. <code>1</code> means no zoom.</p><!--term-->",
   "terms": [T["viewport"], T["device-width"], T["initial-scale"]],
   "image": img("html2-head-viewport", ALT["viewport"]),
   "code": V_HOME, "files": {"styles.css": CSS},
   "after": "<ul><li>Try it. This editor is not a real phone, so it ignores the viewport tag. The picture shows what a real phone does.</li><li>Press <strong>Phone</strong> above the preview to see how narrow a phone screen is.</li><li>Copy the viewport tag to every page of your website. It goes in the head.</li></ul>",
   "cheat": [{"code": "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">", "say": "In the head of every page: fit the phone's screen."}]},
  {"type": "quiz", "ask": "Which tag makes a page fit the width of a phone screen?",
   "options": ["<code>&lt;meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"&gt;</code>", "<code>&lt;meta name=\"phone\" content=\"small\"&gt;</code>", "<code>&lt;meta charset=\"utf-8\"&gt;</code>", "<code>&lt;meta name=\"description\" content=\"mobile\"&gt;</code>"], "answer": 0,
   "explain": "The viewport metatag with width=device-width tells the phone to draw the page at the width of its screen."},
  {"type": "quiz", "ask": "True or false? A page with a viewport tag still needs CSS to look good on a phone.",
   "options": ["True", "False"], "answer": 0,
   "explain": "The viewport tag only sets the width the page is drawn at. CSS, such as media queries, changes the layout."},
  {"type": "quiz", "predict": True, "ask": "Predict what happens to the preview when you add the viewport tag. Choose your answer, then run it to check.",
   "code": V_HOME, "files": {"styles.css": CSS},
   "options": ["Nothing changes in this editor, because it is not a real phone", "The page gets narrower", "The page turns blue", "An error message appears"], "answer": 0,
   "explain": "A computer browser ignores the viewport tag. It only matters on a real phone, which is why every page needs it.",
   "remember": REM[3]},
  {"type": "fill", "ask": "Complete the viewport tag.",
   "code": L("<meta [[name]]=\"viewport\" [[content]]=\"[[width=device-width]], initial-scale=1\">"),
   "extra": ["charset", "phone-width", "href"],
   "explain": "The tag is a meta tag with the name viewport. Its settings go in content, and width=device-width fits the screen."},
  {"type": "code", "title": "Spot the bug: the page is still tiny on a phone",
   "html": "<p>The viewport tag is there, but one setting is wrong, so phones still shrink the page. Fix it.</p>",
   "starter": pg("Robot Club", ["<h1>Robot Club</h1>"], css=False, head=["<meta name=\"viewport\" content=\"width=device, initial-scale=1\">"]),
   "hint": "The setting is width=device-width, with a hyphen and the word width at the end.",
   "checks": [meta("viewport", "The viewport tag says width=device-width, initial-scale=1", "Write <code>content=\"width=device-width, initial-scale=1\"</code>.", content="width=device-width, initial-scale=1"), VALID],
   "solution": pg("Robot Club", ["<h1>Robot Club</h1>"], css=False, vp=True)},
  {"type": "code", "title": "Your turn: fit both pages to phones",
   "html": "<p>Neither page has a viewport tag yet. Add one to the head of <strong>both</strong> pages. Use the file tabs.</p>",
   "starter": pg("Robot Club", ["<h1>Robot Club</h1>", "<p>We build robots after school.</p>"], head=["<!-- Add the viewport tag here -->"]),
   "files": {"about.html": pg("About us", ["<h1>About us</h1>", "<p>We meet on Mondays.</p>"], head=["<!-- Add the viewport tag here -->"]), "styles.css": CSS},
   "hint": "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"> in the head of index.html and of about.html.",
   "checks": [meta("viewport", "index.html has the viewport tag", "Add <code>&lt;meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"&gt;</code> to index.html.", content="width=device-width, initial-scale=1"),
              meta("viewport", "about.html has the viewport tag", "Add the viewport tag to the head of about.html too.", content="width=device-width, initial-scale=1", page_="about.html"), VALID],
   "solution": V_HOME, "solution_files": {"about.html": V_ABOUT, "styles.css": CSS}},
 ]})

# ---------- Lesson 4: media queries ----------
MQ_PAGE = pg("Robot Club", CARDS, vp=True)
lessons.append({"id": "media-queries", "title": "Media Queries",
 "summary": "Write rules that only work on narrow screens, so three cards in a row become a column on a phone.",
 "steps": [
  {"type": "learn", "title": "One page, many screens",
   "html": "<p>People visit your page on phones, tablets and big computer screens. <strong>Responsive design</strong> means the page changes its layout to fit the screen.</p><!--term-->"
           "<p>A <strong>media query</strong> makes this possible. It is a rule that only works when the screen meets a condition, such as being narrow. Look at the picture: the cards sit in a row on a wide screen, and in a column on a phone.</p><!--term-->",
   "terms": [T["responsive"], T["media query"]],
   "image": img("html2-head-media", ALT["media"]),
   "code": MQ_PAGE, "files": {"styles.css": CARDS_CSS + ["@media (max-width: 600px) {", "  .cards {", "    flex-direction: column;", "  }", "}"]},
   "after": "<ul><li>Try it. Press Run, then press <strong>Desktop</strong>, <strong>Tablet</strong> and <strong>Phone</strong> above the preview.</li><li>On the Phone button the three cards sit in a column.</li><li>The rule that does this is inside the <code>@media</code> group at the end of styles.css.</li></ul>",
   "cheat": [{"code": "@media (max-width: 600px) {\n  .cards {\n    flex-direction: column;\n  }\n}", "say": "On screens 600px wide or narrower, put the cards in a column."}]},
  {"type": "learn", "title": "Writing a media query",
   "html": "<p>A media query starts with <code>@media</code>, then a condition in brackets, then a pair of curly brackets that hold normal rules.</p>"
           "<p>The screen width where the layout changes is the <strong>breakpoint</strong>. A common one for phones is <code>600px</code>.</p><!--term-->"
           "<p><strong>max-width</strong> means \"this wide or narrower\". So <code>(max-width: 600px)</code> is true on phones, and false on laptops.</p><!--term-->"
           "<p>Write the media query <strong>after</strong> the normal rules. When two rules clash, the later one wins, so the phone rule wins on phones.</p>",
   "terms": [T["breakpoint"], T["max-width query"]],
   "code": ["<!DOCTYPE html>", "<html>", "  <head>", "    <meta charset=\"utf-8\">", "    <title>Colours</title>", "    <style>", "      body {", "        background: lightyellow;", "      }", "      @media (max-width: 600px) {", "        body {", "          background: lightgreen;", "        }", "      }", "    </style>", "  </head>", "  <body>", "    <h1>Wide: yellow. Phone: green.</h1>", "  </body>", "</html>"],
   "after": "<ul><li>Try it. Press Run, then press <strong>Desktop</strong> and <strong>Phone</strong>. The background changes colour.</li><li>Change <code>600px</code> to <code>1000px</code> and try <strong>Tablet</strong> too.</li><li>The media query comes last, so it wins when the screen is narrow.</li></ul>",
   "cheat": [{"code": "@media (max-width: 600px) { ... }", "say": "Rules that only work on screens up to 600px wide."}]},
  {"type": "quiz", "ask": "What does <code>@media (max-width: 600px)</code> mean?",
   "options": ["The rules inside work on screens 600px wide or narrower", "The rules inside work on screens wider than 600px", "The rules inside work on screens exactly 600px wide", "The rules inside only work when printing"], "answer": 0,
   "explain": "max-width means this wide or narrower. So these rules work on phones and small tablets."},
  {"type": "quiz", "ask": "True or false? A media query should come before the normal rules, so it is read first.",
   "options": ["True", "False"], "answer": 1,
   "explain": "The later rule wins when two rules clash. Put the media query after the normal rules, so it wins on small screens."},
  {"type": "quiz", "predict": True, "ask": "Predict the colour of the heading when you press Phone, then when you press Desktop. Choose your answer, then run it and use the buttons to check.",
   "code": pg("Test", ["<h1>Hello</h1>"], css=False, head=["<style>", "  h1 {", "    color: navy;", "  }", "  @media (max-width: 600px) {", "    h1 {", "      color: red;", "    }", "  }", "</style>"]),
   "options": ["Red on Phone, navy on Desktop", "Navy on both", "Red on both", "Navy on Phone, red on Desktop"], "answer": 0,
   "explain": "The phone is 390px wide, which is 600px or narrower, so the media query applies. The desktop is wider, so the normal rule applies.",
   "remember": REM[4]},
  {"type": "fill", "ask": "Complete the media query: on screens 600px wide or narrower, put the cards in a column.",
   "code": L("@[[media]] ([[max-width]]: 600px) {", "  .cards {", "    flex-direction: [[column]];", "  }", "}"),
   "extra": ["min-width", "row", "query"],
   "explain": "@media starts a media query. max-width: 600px is the condition, and flex-direction: column stacks the cards."},
  {"type": "code", "title": "Spot the bug: the menu does not stack on phones",
   "html": "<p>The menu should stack in a column on a phone, but it stays in a row. Press <strong>Phone</strong> above the preview to see it. Fix the media query.</p>",
   "starter": pg("Chess Club", ["<nav>", "  <a href=\"index.html\">Home</a>", "  <a href=\"about.html\">About</a>", "  <a href=\"contact.html\">Contact</a>", "</nav>", "<h1>Chess Club</h1>"], css=False,
                 head=["<style>", "  nav {", "    display: flex;", "    gap: 16px;", "  }", "  @media (min-width: 600px) {", "    nav {", "      flex-direction: column;", "    }", "  }", "</style>"], vp=True),
   "files": {"about.html": pg("About us", ["<h1>About us</h1>"], css=False, vp=True), "contact.html": pg("Contact", ["<h1>Contact</h1>"], css=False, vp=True)},
   "hint": "min-width means this wide or wider. Phones need max-width.",
   "checks": [in_media("nav", "flex-direction", "column", "max-width", "The menu rule is inside a max-width media query", "Change <code>min-width</code> to <code>max-width</code> in the <code>@media</code> line."),
              at(390, "nav", "flex-direction", "column", "On a phone the menu is in a column", "On a phone the menu should use <code>flex-direction: column</code>."), VALID],
   "solution": pg("Chess Club", ["<nav>", "  <a href=\"index.html\">Home</a>", "  <a href=\"about.html\">About</a>", "  <a href=\"contact.html\">Contact</a>", "</nav>", "<h1>Chess Club</h1>"], css=False,
                  head=["<style>", "  nav {", "    display: flex;", "    gap: 16px;", "  }", "  @media (max-width: 600px) {", "    nav {", "      flex-direction: column;", "    }", "  }", "</style>"], vp=True),
   "solution_files": {"about.html": pg("About us", ["<h1>About us</h1>"], css=False, vp=True), "contact.html": pg("Contact", ["<h1>Contact</h1>"], css=False, vp=True)}},
  {"type": "code", "title": "Your turn: cards that stack on phones",
   "html": "<p>The three cards sit in a row. Add a <strong>media query</strong> at the end of the style block so that on screens <code>600px</code> wide or narrower the cards sit in a <strong>column</strong>. Press <strong>Phone</strong> and <strong>Desktop</strong> to test it.</p>",
   "starter": pg("Robot Club", CARDS, css=False, vp=True, head=["<style>"] + ["  " + x for x in CARDS_CSS] + ["  /* Add the media query here */", "</style>"]),
   "hint": "@media (max-width: 600px) { .cards { flex-direction: column; } } after the other rules, inside the style block.",
   "checks": [in_media(".cards", "flex-direction", "column", "max-width", "A max-width media query puts .cards in a column", "Add <code>@media (max-width: 600px) { .cards { flex-direction: column; } }</code>."),
              at(390, ".cards", "flex-direction", "column", "On a phone the cards are in a column", "On a phone, the cards need <code>flex-direction: column</code>."),
              at(1280, ".cards", "flex-direction", "row", "On a desktop the cards stay in a row", "Keep the cards in a row on wide screens: put <code>flex-direction: column</code> only inside the media query."), VALID],
   "solution": pg("Robot Club", CARDS, css=False, vp=True, head=["<style>"] + ["  " + x for x in CARDS_CSS] + ["  @media (max-width: 600px) {", "    .cards {", "      flex-direction: column;", "    }", "  }", "</style>"])},
 ]})

# ---------- Lesson 5: pictures that shrink ----------
PIC_BODY = ["<h1>Sunset</h1>", "<img src=\"images/sunset.jpg\" alt=\"A sunset over the sea\" width=\"600\">"]
lessons.append({"id": "flexible-pictures", "title": "Pictures that Shrink to Fit",
 "summary": "Stop wide pictures from making a phone page scroll sideways with max-width: 100% and height: auto.",
 "steps": [
  {"type": "learn", "title": "A picture that is too wide",
   "html": "<p>This picture is <code>600px</code> wide. A phone screen is only about <code>390px</code> wide. The picture is wider than the screen, so it <strong>overflows</strong>: it sticks out, and the visitor has to scroll sideways. Look at the picture.</p><!--term-->",
   "terms": [T["overflow"]],
   "image": img("html2-head-pictures", ALT["pictures"]),
   "code": pg("Sunset", PIC_BODY, vp=True), "files": {"styles.css": CSS},
   "after": "<ul><li>Try it. Press Run, then press <strong>Phone</strong>. The picture is cut off at the edge.</li><li>Visitors on phones hate scrolling sideways, and Google counts it as a problem for mobile pages.</li><li>The next step fixes it with one rule.</li></ul>",
   "cheat": [{"code": "<img src=\"images/sunset.jpg\" alt=\"A sunset\" width=\"600\">", "say": "A picture with a fixed width: too wide for a phone."}]},
  {"type": "learn", "title": "One rule for every picture",
   "html": "<p><strong>max-width: 100%</strong> means the picture is never wider than the box it is in. On a big screen it keeps its own size. On a phone it shrinks to fit.</p><!--term-->"
           "<p>When the width shrinks, the height must shrink too. <strong>height: auto</strong> works out the right height, so the picture keeps its shape and is not squashed.</p><!--term-->",
   "terms": [T["max-width 100"], T["height auto"]],
   "code": pg("Sunset", PIC_BODY, vp=True), "files": {"styles.css": CSS + ["img {", "  max-width: 100%;", "  height: auto;", "}"]},
   "after": "<ul><li>Try it. Press Run, then press <strong>Phone</strong>. Now the picture shrinks to fit the screen.</li><li>Press <strong>Desktop</strong>. The picture keeps its own size, 600px.</li><li>Put this rule in every stylesheet. It works for every picture on the website.</li></ul>",
   "cheat": [{"code": "img {\n  max-width: 100%;\n  height: auto;\n}", "say": "Every picture shrinks to fit and keeps its shape."}]},
  {"type": "quiz", "ask": "Which rule makes every picture shrink to fit a small screen?",
   "options": ["<code>img { max-width: 100%; height: auto; }</code>", "<code>img { width: 600px; }</code>", "<code>img { min-width: 100%; }</code>", "<code>img { overflow: 100%; }</code>"], "answer": 0,
   "explain": "max-width: 100% stops the picture getting wider than its box, and height: auto keeps its shape."},
  {"type": "quiz", "ask": "True or false? <code>height: auto</code> stops a shrunk picture from being squashed.",
   "options": ["True", "False"], "answer": 0,
   "explain": "With height: auto, the browser works out the height from the new width, so the picture keeps its shape."},
  {"type": "quiz", "predict": True, "ask": "The picture has <code>width=\"600\"</code> and this rule. Predict what it looks like when you press Phone. Choose your answer, then run it and press Phone to check.",
   "code": pg("Sunset", PIC_BODY, vp=True), "files": {"styles.css": CSS + ["img {", "  max-width: 100%;", "  height: auto;", "}"]},
   "options": ["As wide as the screen, with nothing cut off", "600px wide, so the page scrolls sideways", "Hidden", "Stretched tall and thin"], "answer": 0,
   "explain": "max-width: 100% stops the picture getting wider than the screen, so it shrinks to fit. height: auto keeps its shape.",
   "remember": REM[5]},
  {"type": "fill", "ask": "Complete the rule so every picture fits its box.",
   "code": L("img {", "  [[max-width]]: [[100%]];", "  [[height]]: [[auto]];", "}"),
   "extra": ["width", "min-width", "50px"],
   "explain": "max-width: 100% keeps the picture inside its box. height: auto keeps its shape."},
  {"type": "code", "title": "Spot the bug: the picture is squashed",
   "html": "<p>The picture fits a phone, but it looks squashed. One value in the rule is wrong. Fix it.</p>",
   "starter": pg("Sunset", PIC_BODY, css=False, vp=True, head=["<style>", "  img {", "    max-width: 100%;", "    height: 100px;", "  }", "</style>"]),
   "hint": "A fixed height squashes the picture when its width changes. Use height: auto.",
   "checks": [css_rule_in("img", "max-width", "100%", "The picture is never wider than its box", "Keep <code>max-width: 100%;</code> in the <code>img</code> rule."),
              css_rule_in("img", "height", "auto", "The height is auto", "Change the height to <code>auto</code>."), VALID],
   "solution": pg("Sunset", PIC_BODY, css=False, vp=True, head=["<style>", "  img {", "    max-width: 100%;", "    height: auto;", "  }", "</style>"])},
  {"type": "code", "title": "Your turn: a gallery that fits a phone",
   "html": "<p>This gallery has two wide pictures. Write an <code>img</code> rule in the style block so both pictures shrink to fit a small screen and keep their shape. Press <strong>Phone</strong> to test it.</p>",
   "starter": pg("Gallery", ["<h1>My gallery</h1>", "<img src=\"images/sunset.jpg\" alt=\"A sunset over the sea\" width=\"600\">", "<img src=\"images/tree.png\" alt=\"A tall green tree\" width=\"400\">"], css=False, vp=True,
                 head=["<style>", "  /* Write the img rule here */", "</style>"]),
   "hint": "img { max-width: 100%; height: auto; }",
   "checks": [css_rule_in("img", "max-width", "100%", "Pictures are never wider than their box", "Add <code>max-width: 100%;</code> to an <code>img</code> rule."),
              css_rule_in("img", "height", "auto", "Pictures keep their shape", "Add <code>height: auto;</code> to the <code>img</code> rule."),
              cnt("img", "The page still has both pictures", "Keep both <code>img</code> tags.", min=2), VALID],
   "solution": pg("Gallery", ["<h1>My gallery</h1>", "<img src=\"images/sunset.jpg\" alt=\"A sunset over the sea\" width=\"600\">", "<img src=\"images/tree.png\" alt=\"A tall green tree\" width=\"400\">"], css=False, vp=True,
                  head=["<style>", "  img {", "    max-width: 100%;", "    height: auto;", "  }", "</style>"])},
 ]})

# ---------- Lesson 6: three layers and a peek at JavaScript ----------
JS_BODY = ["<button id=\"hello\">Say hello</button>", "<p id=\"message\"></p>", "<script>", "  document.getElementById(\"hello\").addEventListener(\"click\", function () {",
           "    document.getElementById(\"message\").textContent = \"Hello, Sam!\";", "  });", "</script>"]
BTN_CSS = ["button {", "  background: navy;", "  color: white;", "  padding: 8px 16px;", "  font-size: 18px;", "}"]
lessons.append({"id": "three-layers", "title": "Three Layers and a Peek at JavaScript",
 "summary": "See how HTML, CSS and JavaScript do three different jobs, and take a first look at a script that shows a message when a button is clicked.",
 "steps": [
  {"type": "learn", "title": "HTML, CSS and JavaScript",
   "html": "<p>A web page is made of three layers. Each has its own job.</p>"
           "<p>The <strong>content layer</strong> is HTML: the words, pictures and links.</p><!--term-->"
           "<p>The <strong>presentation layer</strong> is CSS: colours, fonts and layout.</p><!--term-->"
           "<p>The <strong>behaviour layer</strong> is JavaScript: what the page does when someone clicks or types.</p><!--term-->"
           "<p>Keep the layers apart. Then you can change how a page looks without touching its words. Look at the picture.</p>",
   "terms": [T["content layer"], T["presentation layer"], T["behaviour layer"]],
   "image": img("html2-head-layers", ALT["layers"]),
   "code": pg("Layers", ["<button>Say hello</button>"], css=False, head=["<style>"] + ["  " + x for x in BTN_CSS] + ["</style>"]),
   "after": "<ul><li>Try it. The button tag is the content. The style block is the presentation.</li><li>Change <code>navy</code> to <code>green</code>. Only the look changes.</li><li>Clicking the button does nothing yet. That is the job of the third layer.</li></ul>",
   "cheat": [{"code": "<button>Say hello</button>", "say": "Content: HTML."}, {"code": "button { background: navy; }", "say": "Presentation: CSS."}]},
  {"type": "learn", "title": "A peek at JavaScript",
   "html": "<p>JavaScript is a programming language that runs in the browser. This course only gives you a peek. You read the code, and you build the page that it needs.</p><p>Want more? Try <a href=\"../js-course/index.html\">JavaScript Basic</a>, where you write and run your own scripts.</p>"
           "<p>JavaScript goes in a <strong>script tag</strong>. This script finds the button and waits for a click.</p><!--term-->"
           "<p>A click is an <strong>event</strong>: something that happens on the page. When the event happens, the script puts a message in the paragraph.</p><!--term-->"
           "<p><strong>Note:</strong> this editor does not run JavaScript, to keep your computer safe. You will see the button, but clicking it does nothing here. On a real website, a click shows <em>Hello, Sam!</em></p>",
   "terms": [T["script tag"], T["event"]],
   "code": pg("Hello", JS_BODY, css=False, head=["<style>"] + ["  " + x for x in BTN_CSS] + ["</style>"]),
   "after": "<ul><li>Read the script. <code>getElementById(\"hello\")</code> finds the tag with <code>id=\"hello\"</code>, the button.</li><li><code>addEventListener(\"click\", ...)</code> says what to do when it is clicked.</li><li>The script finds tags by their <code>id</code>, so the HTML must have the right ids.</li></ul>",
   "cheat": [{"code": "<script> ... </script>", "say": "Holds JavaScript."}, {"code": "document.getElementById(\"hello\")", "say": "Finds the tag with id=\"hello\"."}, {"code": "addEventListener(\"click\", ...)", "say": "Do something when it is clicked."}]},
  {"type": "quiz", "ask": "Which layer decides what happens when a visitor clicks a button?",
   "options": ["JavaScript", "CSS", "HTML", "The title"], "answer": 0,
   "explain": "JavaScript is the behaviour layer. It reacts to clicks and typing."},
  {"type": "quiz", "ask": "Which layer makes the heading navy?",
   "options": ["CSS", "JavaScript", "HTML", "The viewport tag"], "answer": 0,
   "explain": "CSS is the presentation layer. It sets colours, fonts and layout."},
  {"type": "quiz", "predict": True, "ask": "Read the script. Predict what appears when a visitor clicks the button on a real website. This editor cannot run scripts, so you cannot check by pressing Run. Read the explanation after you answer.",
   "code": pg("Hello", JS_BODY, css=False),
   "options": ["The message Hello, Sam! appears under the button", "The button disappears", "The page turns red", "Nothing, because there is no CSS"], "answer": 0,
   "explain": "The script waits for a click on the button. Then it puts the words Hello, Sam! into the paragraph with the id message. CSS is not needed for this.",
   "remember": REM[6]},
  {"type": "fill", "ask": "Complete the script: wait for a click on the button.",
   "code": L("<[[script]]>", "  hello.[[addEventListener]](\"[[click]]\", showMessage);", "</script>"),
   "extra": ["style", "onclick", "mouse"],
   "explain": "JavaScript goes in a script tag. addEventListener waits for an event, and click is the event."},
  {"type": "code", "title": "Spot the bug: the script cannot find the button",
   "html": "<p>The script looks for a tag with the id <code>hello</code>, but the button has a different id. Fix the HTML so the script can find it.</p>",
   "starter": pg("Hello", ["<button id=\"helo\">Say hello</button>", "<p id=\"message\"></p>"] + JS_BODY[2:], css=False),
   "hint": "The script uses getElementById(\"hello\"), so the button needs id=\"hello\".",
   "checks": [cnt("button#hello", "The button has the id hello", "Change the button to <code>id=\"hello\"</code>, to match the script."), cnt("p#message", "The paragraph has the id message", "Keep <code>id=\"message\"</code> on the paragraph."), VALID],
   "solution": pg("Hello", ["<button id=\"hello\">Say hello</button>", "<p id=\"message\"></p>"] + JS_BODY[2:], css=False)},
  {"type": "code", "title": "Your turn: build the page for the script",
   "html": "<p>The script is already written. Build the page it needs:</p><ul><li>Add a <strong>button</strong> with the id <code>hello</code> and the words <em>Say hello</em>.</li><li>Add an empty <strong>paragraph</strong> with the id <code>message</code>.</li><li>In the style block, give the <code>button</code> a background colour.</li></ul><p>The script will not run in this editor, but it would on a real website.</p>",
   "starter": pg("Hello", ["<!-- Add the button and the paragraph here -->"] + JS_BODY[2:], css=False, head=["<style>", "  /* Style the button here */", "</style>"]),
   "hint": "<button id=\"hello\">Say hello</button> and <p id=\"message\"></p>. In the style block: button { background: navy; color: white; }",
   "checks": [cnt("button#hello", "There is a button with the id hello", "Add <code>&lt;button id=\"hello\"&gt;Say hello&lt;/button&gt;</code>."),
              cnt("p#message", "There is a paragraph with the id message", "Add <code>&lt;p id=\"message\"&gt;&lt;/p&gt;</code>."),
              rule("button", "background", label="The style block gives the button a background"),
              has("<script>[\\s\\S]*getElementById", "The script is still there", "Keep the script at the end of the body."), VALID],
   "solution": pg("Hello", ["<button id=\"hello\">Say hello</button>", "<p id=\"message\"></p>"] + JS_BODY[2:], css=False, head=["<style>", "  button {", "    background: navy;", "    color: white;", "  }", "</style>"])},
 ]})

# ---------- Lesson 7: quiz and project ----------
P_HOME0 = pg("Chess Club", ["<nav>", "  <a href=\"index.html\">Home</a>", "  <a href=\"about.html\">About</a>", "</nav>", "<h1>Chess Club</h1>", "<p>Welcome to the school chess club.</p>",
                            "<img src=\"images/sunset.jpg\" alt=\"Our club room at sunset\" width=\"500\">"], head=["<!-- Add the metatags here -->"])
P_ABOUT0 = pg("About the club", ["<nav>", "  <a href=\"index.html\">Home</a>", "  <a href=\"about.html\">About</a>", "</nav>", "<h1>About the club</h1>", "<p>We meet every Monday after school.</p>"], head=["<!-- Add the metatags here -->"])
P_HOME0 = [x for x in P_HOME0 if "charset" not in x]   # the project asks the learner to add the charset too
P_ABOUT0 = [x for x in P_ABOUT0 if "charset" not in x]
P_CSS0 = ["body {", "  font-family: Arial, sans-serif;", "  margin: 0;", "}", "nav {", "  display: flex;", "  gap: 20px;", "  background: #1e3a8a;", "  padding: 12px;", "}", "nav a {", "  color: white;", "}", "h1, p {", "  margin: 12px;", "}"]
P_CSS = P_CSS0 + ["img {", "  max-width: 100%;", "  height: auto;", "}", "@media (max-width: 600px) {", "  nav {", "    flex-direction: column;", "  }", "}"]
P_HOME = pg("Chess Club", ["<nav>", "  <a href=\"index.html\">Home</a>", "  <a href=\"about.html\">About</a>", "</nav>", "<h1>Chess Club</h1>", "<p>Welcome to the school chess club.</p>",
                           "<img src=\"images/sunset.jpg\" alt=\"Our club room at sunset\" width=\"500\">"], vp=True, desc="The school chess club: meet other players and learn new moves.")
P_ABOUT = pg("About the club", ["<nav>", "  <a href=\"index.html\">Home</a>", "  <a href=\"about.html\">About</a>", "</nav>", "<h1>About the club</h1>", "<p>We meet every Monday after school.</p>"], vp=True, desc="When and where the school chess club meets.")
lessons.append({"id": "section-10-quiz-and-project", "title": "Section 10 Quiz and Project",
 "summary": "Check what you know about the head, metatags, the viewport, media queries and pictures, then make a two-page website work on a phone.",
 "steps": [
  {"type": "learn", "title": "Section 10 review",
   "html": "<p>Time to check what you have learned in Section 10.</p><ol><li>Answer six quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: make the two-page chess club website work on a phone.</li></ol><p>Look at the picture to remember the head and the body.</p>",
   "image": img("html2-head-parts", ALT["parts"]),
   "remember": REM[7]},
  {"type": "quiz", "ask": "Where do metatags go?",
   "options": ["In the head", "In the body", "In a heading", "After the closing html tag"], "answer": 0,
   "explain": "Metatags are information about the page, so they go in the head."},
  {"type": "quiz", "ask": "True or false? The keywords metatag helps a page rank higher on Google.",
   "options": ["True", "False"], "answer": 1,
   "explain": "Google ignores the keywords tag. A clear title and description are more useful."},
  {"type": "quiz", "ask": "Which tag makes a page fit the width of a phone screen?",
   "options": ["<code>&lt;meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"&gt;</code>", "<code>&lt;meta charset=\"utf-8\"&gt;</code>", "<code>&lt;meta name=\"phone\" content=\"small\"&gt;</code>", "<code>&lt;title&gt;Phone&lt;/title&gt;</code>"], "answer": 0,
   "explain": "The viewport tag with width=device-width tells a phone to draw the page at the width of its screen."},
  {"type": "quiz", "predict": True, "ask": "Predict the colour of the heading when you press Phone, then when you press Desktop. Choose your answer, then run it and use the buttons to check.",
   "code": pg("Test", ["<h1>Hello</h1>"], css=False, head=["<style>", "  h1 {", "    color: navy;", "  }", "  @media (min-width: 600px) {", "    h1 {", "      color: red;", "    }", "  }", "</style>"]),
   "options": ["Navy on Phone, red on Desktop", "Red on Phone, navy on Desktop", "Navy on both", "Red on both"], "answer": 0,
   "explain": "min-width means this wide or wider. A phone is narrower than 600px, so the query does not apply. A desktop is wider, so the heading turns red."},
  {"type": "quiz", "ask": "Which rule stops a picture being wider than a phone screen?",
   "options": ["<code>img { max-width: 100%; }</code>", "<code>img { width: 800px; }</code>", "<code>img { min-width: 100%; }</code>", "<code>img { border: 100%; }</code>"], "answer": 0,
   "explain": "max-width: 100% keeps the picture inside its box, so it shrinks on small screens."},
  {"type": "quiz", "ask": "Which layer of a web page holds its words, pictures and links?",
   "options": ["HTML", "CSS", "JavaScript", "The viewport"], "answer": 0,
   "explain": "HTML is the content layer. CSS is the presentation, and JavaScript is the behaviour."},
  {"type": "fill", "ask": "Complete the head of a page that is ready for phones.",
   "code": L("<head>", "  <meta [[charset]]=\"utf-8\">", "  <title>About us</title>", "  <meta name=\"[[viewport]]\" content=\"width=device-width, initial-scale=1\">", "</head>"),
   "extra": ["author", "description", "device"],
   "explain": "The charset comes first. The viewport tag makes a phone draw the page at the width of its screen."},
  {"type": "fill", "ask": "Complete the rule so every picture shrinks to fit and keeps its shape.",
   "code": L("img {", "  [[max-width]]: [[100%]];", "  [[height]]: [[auto]];", "}"),
   "extra": ["min-width", "width", "600px"],
   "explain": "max-width: 100% stops the picture getting wider than its box, and height: auto keeps its shape."},
  {"type": "code", "title": "Project: make the club website work on a phone", "project": True,
   "html": "<p>The two-page chess club website from Section 9 needs to work on a phone. Use the file tabs. Your website needs:</p>"
           "<ul><li>In the head of <strong>both pages</strong>: <code>charset</code> utf-8, a <strong>viewport</strong> tag, and a <strong>description</strong> of your own.</li>"
           "<li>In <strong>styles.css</strong>: a <strong>media query</strong> for screens <code>600px</code> wide or narrower, so the menu sits in a <strong>column</strong>.</li>"
           "<li>In <strong>styles.css</strong>: an <code>img</code> rule so the picture shrinks to fit.</li></ul><p>Press <strong>Phone</strong> to test it.</p>",
   "starter": P_HOME0, "files": {"about.html": P_ABOUT0, "styles.css": P_CSS0},
   "hint": "Head of each page: <meta charset=\"utf-8\">, <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"> and <meta name=\"description\" content=\"...\">. styles.css: @media (max-width: 600px) { nav { flex-direction: column; } } and img { max-width: 100%; height: auto; }",
   "checks": [meta(None, "index.html has charset utf-8", "Add <code>&lt;meta charset=\"utf-8\"&gt;</code> to index.html.", content="utf-8", charset=True),
              meta(None, "about.html has charset utf-8", "Add <code>&lt;meta charset=\"utf-8\"&gt;</code> to about.html.", content="utf-8", charset=True, page_="about.html"),
              meta("viewport", "index.html has the viewport tag", "Add the viewport tag to index.html.", content="width=device-width, initial-scale=1"),
              meta("viewport", "about.html has the viewport tag", "Add the viewport tag to about.html.", content="width=device-width, initial-scale=1", page_="about.html"),
              meta("description", "index.html has a description", "Add <code>&lt;meta name=\"description\" content=\"...\"&gt;</code> to index.html."),
              meta("description", "about.html has a description", "Add a description metatag to about.html.", page_="about.html"),
              in_media("nav", "flex-direction", "column", "max-width", "styles.css has a media query that puts the menu in a column", "In styles.css add <code>@media (max-width: 600px) { nav { flex-direction: column; } }</code>.", file="styles.css"),
              at(390, "nav", "flex-direction", "column", "On a phone the menu is in a column", "On a phone the menu needs <code>flex-direction: column</code>."),
              css_rule_in("img", "max-width", "100%", "styles.css makes the picture shrink to fit", "In styles.css add <code>img { max-width: 100%; height: auto; }</code>.", file="styles.css"),
              VALID],
   "solution": P_HOME, "solution_files": {"about.html": P_ABOUT, "styles.css": P_CSS}},
 ]})

for l in lessons:
    for s in l["steps"]:
        for c in s.get("checks", []):
            if c.get("text") == "":
                del c["text"]

if __name__ == "__main__":
    json.dump({"lessons": lessons}, open(C2 / "section-10.json", "w"), indent=1, ensure_ascii=False)
    open(C2 / "section-10.json", "a").write("\n")
    print("lessons", len(lessons))
