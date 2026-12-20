"""Builds content/html-course-2/section-11.json (HTML and CSS Advanced, Section 11 Final Project).
Run: python3 scripts/make_html2_section11.py
Diagrams come from scripts/make_html2_diagrams.py (section_11). Notes: scripts/make_html2_notes11.py reuses T, ALT, REM, SITE and the page helpers.
The project is a three-page Space Club website: index.html, events.html, join.html and one stylesheet, styles.css (file tabs).
Lesson 5 carries "certificate": true (printable certificate, js/html-course.js) and the course's next_course link (course.json).
No Exam corner (Mark, 18 Dec 2026)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html2_section2 import C2, VALID, img, L                                    # noqa: E402,F401
from make_html2_section3 import cnt, lacks, has                                      # noqa: E402,F401
from make_html2_section9 import attr_, on, link_to, css_in                           # noqa: E402,F401
from make_html2_section10 import pg, meta, at, in_media, VIEWPORT                    # noqa: E402,F401

PICS = Path(__file__).resolve().parent.parent / "images" / "html-course-2"


def alt_of(name):
    """The longer alt text is the <title> of the diagram, so the two always match."""
    return re.search(r"<title>(.*?)</title>", (PICS / f"{name}.svg").read_text(encoding="utf-8"), re.S).group(1)


ALT = {k: alt_of(f"html2-final-{k}") for k in ["sitemap", "wireframe", "palette", "template", "checklist", "online"]}

T = {
    "site map": {"word": "site map", "say": "A drawing of every page in a website and the links between the pages.", "eg": "Home links to Events and Join", "mark": "Home"},
    "wireframe": {"word": "wireframe", "say": "A rough sketch of how a page will be laid out, drawn before any code.", "eg": "boxes for the header, menu, main part and footer", "mark": "boxes"},
    "consistent": {"word": "consistent", "say": "The same menu, fonts and colours on every page, so the pages look like one website.", "eg": "every page links to the same styles.css", "mark": "styles.css"},
    "shared stylesheet": {"word": "shared stylesheet", "say": "One CSS file that every page links to, so a change is made once.", "eg": "<link rel=\"stylesheet\" href=\"styles.css\">", "mark": "styles.css"},
    "colour palette": {"word": "colour palette", "say": "The small set of colours used across a website.", "eg": "navy, white and orange", "mark": "navy"},
    "contrast": {"word": "contrast", "say": "How clearly text stands out from its background.", "eg": "dark navy text on white is easy to read", "mark": "navy"},
    "page template": {"word": "page template", "say": "A page skeleton you copy for each new page.", "eg": "charset, viewport, title and stylesheet link already in the head", "mark": "viewport"},
    "heading order": {"word": "heading order", "say": "Using h1, then h2, then h3 in order, without skipping a level.", "eg": "h1 then h2, not h1 then h4", "mark": "h2"},
    "accessibility": {"word": "accessibility", "say": "Making a website usable by everyone, including people who use screen readers.", "eg": "alt text, labels and clear headings", "mark": "alt text"},
    "web host": {"word": "web host", "say": "A computer that stores your website's files so visitors can open them.", "eg": "a company that keeps your site online", "mark": "keeps"},
    "domain name": {"word": "domain name", "say": "The address people type to visit a website.", "eg": "www.spaceclub.example", "mark": "spaceclub"},
    "upload": {"word": "upload", "say": "Copy your website files to a web host.", "eg": "send index.html and styles.css to the host", "mark": "send"},
}

REM = {
    1: ["A site map shows every page and the links between them.", "Plan the pages before you write code.", "Give every page the same menu."],
    2: ["Write one shared stylesheet and link every page to it.", "Set the fonts, colours and menu once.", "Use a small colour palette with good contrast."],
    3: ["Start every page from the same page template.", "Use header, nav, main and footer, one <code>h1</code> per page, and headings in order.", "Use a list for items, a table for data, and a form with labels for questions.", "Give every picture alt text."],
    4: ["Click every link and check each path.", "Check Phone, Tablet and Desktop.", "Check the spelling, the alt text and the headings.", "Fix one mistake at a time, then test again."],
    5: ["A website is a set of files that work together.", "To put it online, upload the files to a web host.", "Visitors find it by its domain name."],
}

# ---------- the Space Club website ----------
NAV3 = ["<nav>", "  <a href=\"index.html\">Home</a>", "  <a href=\"events.html\">Events</a>", "  <a href=\"join.html\">Join</a>", "</nav>"]
FOOT = ["<footer>", "  <p>Space Club, Room 12. Everyone is welcome.</p>", "</footer>"]


def full(h1, main, title, desc, nav=None):
    body = ["<header>", f"  <h1>{h1}</h1>", "</header>"] + (NAV3 if nav is None else nav) + ["<main>"] + ["  " + m if m else "" for m in main] + ["</main>"] + FOOT
    return pg(title, body, vp=True, desc=desc)


def tr(a, b, th=False):
    t = "th" if th else "td"
    return ["  <tr>", f"    <{t}>{a}</{t}>", f"    <{t}>{b}</{t}>", "  </tr>"]


MAIN_HOME = ["<h2>What we do</h2>", "<ul>", "  <li>Watch the night sky</li>", "  <li>Build model rockets</li>", "  <li>Learn about planets and stars</li>", "</ul>",
             "<img src=\"images/rocket.png\" alt=\"A rocket flying into space\" width=\"400\">"]
MAIN_EVENTS = ["<h2>This term</h2>", "<table>", "  <caption>Events this term</caption>"] + tr("Date", "Event", True) + tr("5 March", "Night sky walk") + tr("12 March", "Rocket building day") + tr("19 March", "Visit to the planetarium") + ["</table>"]
MAIN_JOIN = ["<h2>Sign up</h2>", "<form>", "  <p>", "    <label for=\"name\">Your name</label>", "    <input type=\"text\" id=\"name\" name=\"name\" required>", "  </p>",
             "  <p>", "    <label for=\"email\">Your email</label>", "    <input type=\"email\" id=\"email\" name=\"email\" required>", "  </p>",
             "  <p>", "    <label for=\"year\">Your year</label>", "    <select id=\"year\" name=\"year\">", "      <option>Year 7</option>", "      <option>Year 8</option>", "      <option>Year 9</option>", "    </select>", "  </p>",
             "  <button type=\"submit\">Join the club</button>", "</form>"]
D_HOME, D_EVENTS, D_JOIN = "A school club for people who love space. We watch the sky and build rockets.", "The dates of the Space Club events this term.", "Sign up for the Space Club in one minute."
HOME = full("Space Club", MAIN_HOME, "Space Club", D_HOME)
EVENTS = full("Club events", MAIN_EVENTS, "Events - Space Club", D_EVENTS)
JOIN = full("Join the club", MAIN_JOIN, "Join - Space Club", D_JOIN)

CSS_FULL = ["body {", "  font-family: Arial, sans-serif;", "  margin: 0;", "}", "header {", "  background: #1e3a8a;", "  color: white;", "  padding: 12px;", "}", "nav {", "  display: flex;", "  gap: 20px;", "  background: #dbeafe;", "  padding: 12px;", "}",
            "main {", "  padding: 12px;", "}", "footer {", "  background: #e2e8f0;", "  padding: 12px;", "}", "table {", "  border-collapse: collapse;", "}", "th, td {", "  border: 1px solid #1e3a8a;", "  padding: 6px;", "}",
            "img {", "  max-width: 100%;", "  height: auto;", "}", "@media (max-width: 600px) {", "  nav {", "    flex-direction: column;", "  }", "}"]
CSS_BASE = CSS_FULL[:CSS_FULL.index("img {")]            # no picture rule and no media query yet
CSS_NO_MQ = CSS_FULL[:CSS_FULL.index("@media (max-width: 600px) {")]
SITE = {"index.html": HOME, "events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_FULL}   # used by the notes script


def others(*names, css=None):
    """The files of the website other than the main one, as the editor tabs."""
    d = {}
    for n in names:
        d[n] = {"events.html": EVENTS, "join.html": JOIN, "index.html": HOME}[n]
    d["styles.css"] = css if css is not None else CSS_FULL
    return d


def swap_main(page_lines, old_main_lines, new_main_lines):
    """Replace the main lines of a finished page (used to make starters and bug pages)."""
    text = "\n".join(page_lines)
    old = "\n".join("      " + m if m else "" for m in old_main_lines)
    new = "\n".join("      " + m if m else "" for m in new_main_lines)
    assert old in text, "main block not found"
    return text.replace(old, new).split("\n")


def starter_main(h1, title, desc, comment):
    return full(h1, [comment], title, desc)


lessons = []

# ---------- Lesson 1: plan your website ----------
FILES_PLAN = {"events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_FULL}
lessons.append({"id": "plan-your-website", "title": "Plan Your Website",
 "summary": "Plan a three-page website before you write any code: draw a site map and a wireframe, and keep every page consistent.",
 "steps": [
  {"type": "learn", "title": "Start with a site map",
   "html": "<p>In this final project you will build a small website for a school <strong>Space Club</strong>. It has three pages. Do not start with code. Start with a plan.</p>"
           "<p>A <strong>site map</strong> is a drawing of every page and the links between them. Look at the picture. Each page links to the other two, and all three share one stylesheet.</p><!--term-->"
           "<p>Our site has <code>index.html</code> (Home), <code>events.html</code> (Events) and <code>join.html</code> (Join).</p>",
   "terms": [T["site map"]], "image": img("html2-final-sitemap", ALT["sitemap"]),
   "code": HOME, "files": FILES_PLAN,
   "after": "<ul><li>Try it. Press Run, then look at the menu.</li><li>Each file in the site map has a tab above the code box.</li><li>Click the <strong>events.html</strong> tab and press Run to see the Events page.</li></ul>",
   "cheat": [{"code": "index.html", "say": "The home page. A web server opens it first."}, {"code": "<a href=\"events.html\">Events</a>", "say": "A link to another page of your website."}]},
  {"type": "learn", "title": "Draw each page and keep it consistent",
   "html": "<p>A <strong>wireframe</strong> is a rough sketch of one page, with a box for each part. You draw it before you write code. Look at the picture. It shows the desktop layout and the phone layout.</p><!--term-->"
           "<p>All three pages must look like one website. They should be <strong>consistent</strong>: the same menu, fonts and colours on every page.</p><!--term-->"
           "<p>One way to stay consistent is to link every page to the same stylesheet and to copy the same <code>nav</code> menu onto every page.</p>",
   "terms": [T["wireframe"], T["consistent"]], "image": img("html2-final-wireframe", ALT["wireframe"]),
   "code": HOME, "files": FILES_PLAN,
   "after": "<ul><li>Try it. Click the <strong>events.html</strong> tab and press Run. The Events page has the same header, menu and footer as the Home page.</li><li>Click the other tabs. The menu is the same on every page.</li></ul>",
   "cheat": [{"code": "<header> <nav> <main> <footer>", "say": "The parts of a page. Draw them as boxes in a wireframe."}]},
  {"type": "quiz", "ask": "What does a site map show?",
   "options": ["Every page and the links between the pages", "The colours of the website", "The size of every picture", "The words on the home page"], "answer": 0,
   "explain": "A site map is a drawing of all the pages of a website and how they link to each other."},
  {"type": "quiz", "ask": "True or false? You should write all the code before you plan the pages.",
   "options": ["True", "False"], "answer": 1,
   "explain": "Plan first. A site map and a wireframe help you build the right pages, and you change less code later."},
  {"type": "quiz", "predict": True, "ask": "Predict what the menu looks like. Choose your answer, then run it to check.",
   "code": HOME, "files": FILES_PLAN,
   "options": ["Home, Events and Join in a row", "Home, Events and Join in a column", "Only Home", "No menu at all"], "answer": 0,
   "explain": "The nav uses display: flex in the shared stylesheet, so the three links sit in a row on a wide screen.",
   "remember": REM[1]},
  {"type": "fill", "ask": "Complete the menu that goes on every page.",
   "code": L("<[[nav]]>", "  <a [[href]]=\"index.html\">Home</a>", "  <a href=\"[[events.html]]\">Events</a>", "  <a href=\"join.html\">Join</a>", "</nav>"),
   "extra": ["menu", "src", "event.html"],
   "explain": "The nav tag holds the menu. Each link uses href and the exact file name of the page."},
  {"type": "code", "title": "Spot the bug: a broken menu link",
   "html": "<p>The Events link on the Home page does not work. Press <strong>Check your code</strong>, then fix it. Look at the file names in the tabs.</p>",
   "starter": [x.replace("href=\"events.html\"", "href=\"event.html\"") for x in HOME], "files": FILES_PLAN,
   "hint": "The page is called events.html, with an s. Change href=\"event.html\" to href=\"events.html\".",
   "checks": [cnt("nav a[href=\"events.html\"]", "The menu links to events.html", "The Events link must use <code>href=\"events.html\"</code>, the same name as the file."),
              cnt("nav a[href=\"join.html\"]", "The menu still links to join.html", "Keep the link to join.html."), VALID],
   "solution": HOME, "solution_files": FILES_PLAN},
  {"type": "code", "title": "Your turn: start the home page",
   "html": "<p>Start the Home page. Press <strong>Run</strong> when you are ready. Its head needs:</p><ul><li>the <code>charset</code> utf-8 and the <strong>viewport</strong> tag</li><li>the title <em>Space Club</em></li>"
           "<li>a link to <strong>styles.css</strong></li></ul><p>In the body, add a <code>nav</code> menu with links to <strong>index.html</strong>, <strong>events.html</strong> and <strong>join.html</strong>.</p>",
   "starter": ["<!DOCTYPE html>", "<html>", "  <head>", "    <!-- Write the head here -->", "  </head>", "  <body>", "    <h1>Space Club</h1>", "    <!-- Add the nav menu here -->", "  </body>", "</html>"],
   "files": {"events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_FULL},
   "hint": "Head: <meta charset=\"utf-8\">, <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">, <title>Space Club</title>, <link rel=\"stylesheet\" href=\"styles.css\">. Body: <nav> with three <a href=\"...\"> links.",
   "checks": [meta(None, "The head has charset utf-8", "Add <code>&lt;meta charset=\"utf-8\"&gt;</code> to the head.", content="utf-8", charset=True),
              meta("viewport", "The head has the viewport tag", "Add the viewport tag to the head.", content="width=device-width, initial-scale=1"),
              cnt("head title", "The head has a title", "Add <code>&lt;title&gt;Space Club&lt;/title&gt;</code> to the head."), link_to(),
              cnt("nav a[href=\"index.html\"]", "The menu links to index.html", "Add <code>&lt;a href=\"index.html\"&gt;Home&lt;/a&gt;</code> to a nav."),
              cnt("nav a[href=\"events.html\"]", "The menu links to events.html", "Add a link to events.html."), cnt("nav a[href=\"join.html\"]", "The menu links to join.html", "Add a link to join.html."), VALID],
   "solution": pg("Space Club", ["<h1>Space Club</h1>"] + NAV3, vp=True), "solution_files": {"events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_FULL}},
 ]})

# ---------- Lesson 2: the stylesheet first ----------
EMPTY_CSS = ["/* Write the rules for the whole website here */"]
lessons.append({"id": "stylesheet-first", "title": "Build the Stylesheet First",
 "summary": "Write one shared stylesheet with a colour palette and good contrast, so all three pages look the same.",
 "steps": [
  {"type": "learn", "title": "One stylesheet for all three pages",
   "html": "<p>Build the stylesheet <strong>before</strong> the pages. Then every page you make looks right at once.</p>"
           "<p>A <strong>shared stylesheet</strong> is one CSS file that every page links to. You change a colour once, and all three pages change.</p><!--term-->"
           "<p>Choose a <strong>colour palette</strong> first: three or four colours for the whole website. Look at the picture.</p><!--term-->"
           "<p>Check the <strong>contrast</strong>. Dark text on a light background, or white text on a dark background, is easy to read. Pale text on white is not.</p><!--term-->",
   "terms": [T["shared stylesheet"], T["colour palette"], T["contrast"]], "image": img("html2-final-palette", ALT["palette"]),
   "code": HOME, "files": others("events.html", "join.html"),
   "after": "<ul><li>Try it. Open the <strong>styles.css</strong> tab.</li><li>Change <code>#1e3a8a</code> in the header rule to <code>orange</code>, then press Run. All three pages change, because they share one stylesheet.</li></ul>",
   "cheat": [{"code": "<link rel=\"stylesheet\" href=\"styles.css\">", "say": "Links a page to the shared stylesheet. It goes in the head."}, {"code": "color: white; background: #1e3a8a;", "say": "Light text on a dark background has good contrast."}]},
  {"type": "quiz", "ask": "Why use one shared stylesheet for the whole website?",
   "options": ["You change a rule once and every page changes", "Pages load without a head", "The pages need no HTML", "Pictures shrink by themselves"], "answer": 0,
   "explain": "Every page links to the same file, so one change in styles.css changes all the pages."},
  {"type": "quiz", "ask": "True or false? Pale grey text on a white background has good contrast.",
   "options": ["True", "False"], "answer": 1,
   "explain": "Pale text on white is hard to read. Choose a dark colour for text on a light background."},
  {"type": "quiz", "predict": True, "ask": "Predict what the header looks like. Choose your answer, then run it to check.",
   "code": HOME, "files": others("events.html", "join.html"),
   "options": ["White words on a navy bar", "Navy words on a white bar", "Black words on a navy bar", "White words on a white bar"], "answer": 0,
   "explain": "The header rule sets a navy background and white text, which gives good contrast.",
   "remember": REM[2]},
  {"type": "fill", "ask": "Complete the rules for the menu and the pictures.",
   "code": L("nav {", "  display: [[flex]];", "  gap: 20px;", "}", "img {", "  [[max-width]]: 100%;", "  height: [[auto]];", "}"),
   "extra": ["grid", "width", "none"],
   "explain": "display: flex puts the menu links in a row. max-width: 100% and height: auto make every picture fit its box and keep its shape."},
  {"type": "code", "title": "Spot the bug: the stylesheet has a mistake",
   "html": "<p>The shared stylesheet has two small mistakes, so the navy header does not show. Press <strong>Check your code</strong>, then fix them. Open the <strong>styles.css</strong> tab.</p>",
   "starter": HOME, "files": others("events.html", "join.html", css=["body {", "  font-family: Arial, sans-serif", "}", "header {", "  background: #1e3a8a;", "  color: white;", "  padding: 12px;"]),
   "hint": "Write a semicolon at the end of the font-family line, and close the header rule with }.",
   "checks": [css_in("body", "font-family", label="styles.css sets a font for the body"), css_in("header", "background", label="styles.css gives the header a background"), VALID],
   "solution": HOME, "solution_files": others("events.html", "join.html", css=["body {", "  font-family: Arial, sans-serif;", "}", "header {", "  background: #1e3a8a;", "  color: white;", "  padding: 12px;", "}"])},
  {"type": "code", "title": "Your turn: write the stylesheet",
   "html": "<p>The stylesheet is empty. Open the <strong>styles.css</strong> tab and write rules for the whole website:</p>"
           "<ul><li><code>body</code>: a font, and <code>margin: 0</code></li><li><code>header</code>: a navy <code>background</code> and white <code>color</code></li>"
           "<li><code>nav</code>: <code>display: flex</code> and a <code>gap</code></li><li><code>img</code>: <code>max-width: 100%</code></li>"
           "<li>a <strong>media query</strong> for screens <code>600px</code> wide or narrower that puts the nav in a <strong>column</strong></li></ul>",
   "starter": HOME, "files": others("events.html", "join.html", css=EMPTY_CSS),
   "hint": "body { font-family: Arial, sans-serif; margin: 0; } header { background: #1e3a8a; color: white; } nav { display: flex; gap: 20px; } img { max-width: 100%; } @media (max-width: 600px) { nav { flex-direction: column; } }",
   "checks": [css_in("body", "font-family", label="styles.css sets a font for the body"), css_in("body", "margin", "0", label="The body has margin: 0"),
              css_in("header", "background", label="The header has a background colour"), css_in("header", "color", "white", label="The header text is white"),
              css_in("nav", "display", "flex", label="The nav uses display: flex"), css_in("nav", "gap", label="The nav has a gap"),
              css_in("img", "max-width", "100%", label="Pictures have max-width: 100%"),
              in_media("nav", "flex-direction", "column", "max-width", "A media query puts the nav in a column", "Add <code>@media (max-width: 600px) { nav { flex-direction: column; } }</code> to styles.css.", file="styles.css"),
              at(390, "nav", "flex-direction", "column", "On a phone the menu is in a column", "On a phone the menu needs <code>flex-direction: column</code>."), VALID],
   "solution": HOME, "solution_files": others("events.html", "join.html", css=CSS_FULL)},
 ]})

# ---------- Lesson 3: build the pages ----------
HOME_S = starter_main("Space Club", "Space Club", D_HOME, "<!-- Add the h2, the list and the picture here -->")
EVENTS_S = starter_main("Club events", "Events - Space Club", D_EVENTS, "<!-- Add the h2 and the table here -->")
JOIN_S = starter_main("Join the club", "Join - Space Club", D_JOIN, "<!-- Add the h2 and the form here -->")
HOME_BAD = swap_main(HOME, MAIN_HOME, ["<h4>What we do</h4>", "<ul>", "  <li>Watch the night sky</li>", "  <li>Build model rockets</li>", "  <li>Learn about planets and stars</li>", "</ul>", "<img src=\"images/rocket.png\" width=\"400\">"])
lessons.append({"id": "build-the-pages", "title": "Build the Pages",
 "summary": "Build the three pages from one page template, with a list, a picture, a table and a form, and keep the headings in order.",
 "steps": [
  {"type": "learn", "title": "Start every page from a template",
   "html": "<p>A <strong>page template</strong> is a page skeleton that you copy for each new page. The head and the menu are the same, so you only change the title and the main part.</p><!--term-->"
           "<p>Look at the picture. Every page has the charset, the viewport, a title, a description and the link to the stylesheet. The body has a header, a nav, a main part and a footer.</p>"
           "<p>Keep the <strong>heading order</strong>. Use one <code>h1</code> for the page, then <code>h2</code> for its parts, then <code>h3</code>. Do not jump from <code>h1</code> to <code>h4</code>.</p><!--term-->",
   "terms": [T["page template"], T["heading order"]], "image": img("html2-final-template", ALT["template"]),
   "code": HOME, "files": others("events.html", "join.html"),
   "after": "<ul><li>Try it. Look at all three tabs. The head, the header, the menu and the footer match.</li><li>Only the title, the <code>h1</code> and the <code>main</code> part change from page to page.</li></ul>",
   "cheat": [{"code": "<header> <nav> <main> <footer>", "say": "The body of every page."}, {"code": "<h1> then <h2> then <h3>", "say": "Headings in order."}]},
  {"type": "quiz", "ask": "Which part of a page changes from page to page?",
   "options": ["The main part", "The charset line", "The link to the stylesheet", "The viewport tag"], "answer": 0,
   "explain": "The head lines and the menu stay the same. The title, the h1 and the main part are different on each page."},
  {"type": "quiz", "ask": "True or false? Going from an h1 straight to an h4 keeps the headings in order.",
   "options": ["True", "False"], "answer": 1,
   "explain": "Do not skip a level. After an h1, use an h2."},
  {"type": "quiz", "ask": "Which tag gives each box in a form a name that people can click?",
   "options": ["label", "caption", "legend", "option"], "answer": 0,
   "explain": "A label with a for attribute is tied to the box with the matching id. Clicking the label selects the box."},
  {"type": "quiz", "predict": True, "ask": "Predict what the main part of the Home page shows. Choose your answer, then run it to check.",
   "code": HOME, "files": others("events.html", "join.html"),
   "options": ["A heading, a list of three items and a picture", "A heading and a table", "A heading and a form", "Only a picture"], "answer": 0,
   "explain": "The Home page has an h2 heading, a list of three things the club does, and a picture of a rocket. The table is on the Events page and the form is on the Join page.",
   "remember": REM[3]},
  {"type": "code", "title": "Your turn: build the Home page",
   "html": "<p>The page template is ready. In the <code>main</code> part of the Home page, add:</p><ul><li>an <code>h2</code> heading</li><li>a <strong>list</strong> of at least three items</li>"
           "<li>the picture <strong>images/rocket.png</strong> with alt text</li></ul>",
   "starter": HOME_S, "files": others("events.html", "join.html"),
   "hint": "<h2>What we do</h2> <ul> <li>...</li> <li>...</li> <li>...</li> </ul> <img src=\"images/rocket.png\" alt=\"A rocket flying into space\">",
   "checks": [cnt("main h2", "The main part has an h2 heading", "Add an <code>h2</code> inside <code>main</code>."), cnt("main ul li", "The list has three items", "Add a <code>ul</code> with three <code>li</code> items.", min=3),
              cnt("main img[src=\"images/rocket.png\"][alt]", "The picture rocket.png has alt text", "Add <code>&lt;img src=\"images/rocket.png\" alt=\"...\"&gt;</code>."), VALID],
   "solution": HOME, "solution_files": others("events.html", "join.html")},
  {"type": "code", "title": "Your turn: build the Events page",
   "html": "<p>Click the <strong>events.html</strong> tab. In its <code>main</code> part, add an <code>h2</code> and a <strong>table</strong> with a <code>caption</code>, a row of <code>th</code> headings (Date and Event) and at least two rows of <code>td</code> cells.</p>",
   "starter": HOME, "files": {"events.html": EVENTS_S, "join.html": JOIN, "styles.css": CSS_FULL},
   "hint": "<table> <caption>Events this term</caption> <tr> <th>Date</th> <th>Event</th> </tr> <tr> <td>5 March</td> <td>Night sky walk</td> </tr> ... </table>",
   "checks": [on("events.html", cnt("main h2", "events.html has an h2 heading", "Add an <code>h2</code> inside <code>main</code> on events.html.")),
              on("events.html", cnt("table caption", "The table has a caption", "Add a <code>caption</code> inside the table.")),
              on("events.html", cnt("th", "The table has two th headings", "Add <code>th</code> headings for Date and Event.", min=2)),
              on("events.html", cnt("td", "The table has four td cells", "Add at least two rows of two <code>td</code> cells.", min=4)), VALID],
   "solution": HOME, "solution_files": {"events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_FULL}},
  {"type": "code", "title": "Your turn: build the Join page",
   "html": "<p>Click the <strong>join.html</strong> tab. In its <code>main</code> part, add an <code>h2</code> and a <strong>form</strong> with:</p><ul><li>two boxes, each with a <code>label</code>, and both <strong>required</strong></li><li>a <code>select</code> with at least two <code>option</code> items</li><li>a <strong>button</strong></li></ul>",
   "starter": HOME, "files": {"events.html": EVENTS, "join.html": JOIN_S, "styles.css": CSS_FULL},
   "hint": "<form> <label for=\"name\">Your name</label> <input type=\"text\" id=\"name\" name=\"name\" required> ... <select id=\"year\" name=\"year\"> <option>Year 7</option> ... </select> <button type=\"submit\">Join the club</button> </form>",
   "checks": [on("join.html", cnt("main h2", "join.html has an h2 heading", "Add an <code>h2</code> inside <code>main</code> on join.html.")),
              on("join.html", cnt("form label", "The form has two labels", "Add a <code>label</code> for each box.", min=2)),
              on("join.html", cnt("form input[required]", "Two boxes are required", "Add <code>required</code> to the boxes.", min=2)),
              on("join.html", cnt("form select option", "The select has two options", "Add at least two <code>option</code> items.", min=2)),
              on("join.html", cnt("form button", "The form has a button", "Add a <code>button</code> to the form.")), VALID],
   "solution": HOME, "solution_files": {"events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_FULL}},
  {"type": "code", "title": "Spot the bug: headings and a picture",
   "html": "<p>The Home page has two accessibility problems. Press <strong>Check your code</strong>, then fix them. The heading skips a level, and the picture has no alt text.</p>",
   "starter": HOME_BAD, "files": others("events.html", "join.html"),
   "hint": "Change the h4 to an h2. Add alt=\"A rocket flying into space\" to the img.",
   "checks": [cnt("main h2", "The heading after the h1 is an h2", "Change the <code>h4</code> to an <code>h2</code>."), cnt("main h4", "There is no h4", "Remove the <code>h4</code>.", min=0, max=0),
              cnt("img[alt]", "The picture has alt text", "Add <code>alt=\"...\"</code> to the picture."), VALID],
   "solution": HOME, "solution_files": others("events.html", "join.html")},
 ]})

# ---------- Lesson 4: test your website ----------
BAD_HOME = [x.replace("href=\"events.html\"", "href=\"event.html\"").replace("images/rocket.png", "C:\\Users\\Sam\\rocket.png").replace(" alt=\"A rocket flying into space\"", "") for x in HOME]
BAD_EVENTS = [x for x in EVENTS if "viewport" not in x]
lessons.append({"id": "test-your-website", "title": "Test Your Website",
 "summary": "Test the website like a visitor: click every link, check the paths, the phone width, the spelling and the alt text, then fix one mistake at a time.",
 "steps": [
  {"type": "learn", "title": "Test it like a visitor",
   "html": "<p>Before anyone sees your website, test it. Look at the checklist in the picture.</p>"
           "<ul><li>Click <strong>every link</strong>. Does it go to the right page?</li><li>Check <strong>every path</strong>. Use relative paths such as <code>images/rocket.png</code>, never <code>C:\\Users\\...</code>.</li>"
           "<li>Press <strong>Phone</strong>, <strong>Tablet</strong> and <strong>Desktop</strong> to check the layout.</li><li>Read the <strong>spelling</strong> of every page.</li></ul>"
           "<p>Then check <strong>accessibility</strong>: give every picture alt text, put every form box in a label, and keep the headings in order. Good accessibility helps everyone.</p><!--term-->"
           "<p>Fix <strong>one mistake at a time</strong>, then test again.</p>",
   "terms": [T["accessibility"]], "image": img("html2-final-checklist", ALT["checklist"]), "remember": REM[4],
   "code": HOME, "files": others("events.html", "join.html"),
   "after": "<ul><li>Try it. Press Run, then press <strong>Phone</strong>. Does the menu move into a column?</li><li>Click each tab and check the page.</li></ul>",
   "cheat": [{"code": "images/rocket.png", "say": "A relative path. It still works when the website moves."}, {"code": "C:\\Users\\Sam\\rocket.png", "say": "An absolute path on one computer. It breaks."}]},
  {"type": "quiz", "ask": "Which picture path will break when the website moves to another computer?",
   "options": ["<code>C:\\Users\\Sam\\rocket.png</code>", "<code>images/rocket.png</code>", "<code>rocket.png</code>", "<code>images/stars/sky.png</code>"], "answer": 0,
   "explain": "A path that starts with a drive letter only works on one computer. Use relative paths."},
  {"type": "quiz", "ask": "True or false? Alt text helps people who use a screen reader.",
   "options": ["True", "False"], "answer": 0,
   "explain": "A screen reader reads the alt text out loud, so people who cannot see the picture know what it shows."},
  {"type": "quiz", "ask": "The menu link says <code>href=\"event.html\"</code> but the file is <code>events.html</code>. What happens when you click it?",
   "options": ["The page is not found", "The Events page opens", "The Home page opens", "The picture changes"], "answer": 0,
   "explain": "The file name must match exactly, including the s. Otherwise the link is broken."},
  {"type": "fill", "ask": "Complete the picture so it follows the test checklist.",
   "code": L("<img [[src]]=\"images/rocket.png\"", "     [[alt]]=\"A rocket flying into space\"", "     width=\"400\">"),
   "extra": ["href", "title", "name"],
   "explain": "The src is a relative path to the picture. The alt text describes what it shows."},
  {"type": "code", "title": "Spot the bug: test the website and fix four mistakes",
   "html": "<p>This website has <strong>four</strong> mistakes that a test would find. Press <strong>Check your code</strong> and use the checklist to fix them:</p>"
           "<ol><li>a menu link with a wrong file name</li><li>a picture path that starts with <code>C:\\</code></li><li>a picture with no alt text</li><li>a page with no viewport tag (look at the <strong>events.html</strong> tab)</li></ol>",
   "starter": BAD_HOME, "files": {"events.html": BAD_EVENTS, "join.html": JOIN, "styles.css": CSS_FULL},
   "hint": "Home page: href=\"events.html\", src=\"images/rocket.png\" and alt=\"A rocket flying into space\". Events page: add the viewport tag to the head.",
   "checks": [cnt("nav a[href=\"events.html\"]", "The menu links to events.html", "Fix the Events link: <code>href=\"events.html\"</code>."),
              cnt("img[src=\"images/rocket.png\"]", "The picture uses a relative path", "Use <code>src=\"images/rocket.png\"</code>."),
              cnt("img[alt]", "The picture has alt text", "Add <code>alt=\"...\"</code> to the picture."),
              on("events.html", meta("viewport", "events.html has the viewport tag", "Add the viewport tag to events.html.", content="width=device-width, initial-scale=1")), VALID],
   "solution": HOME, "solution_files": {"events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_FULL}},
  {"type": "code", "title": "Your turn: make the form easier to use",
   "html": "<p>Click the <strong>join.html</strong> tab. The name box has no label, so a screen reader cannot say what it is for. Add a <code>label</code> for the name box, tied to it with <code>for</code> and <code>id</code>. Then add a <code>description</code> metatag to the head.</p>",
   "starter": HOME,
   "files": {"events.html": EVENTS, "join.html": [x for x in JOIN if "Your name" not in x and "meta name=\"description\"" not in x], "styles.css": CSS_FULL},
   "hint": "<label for=\"name\">Your name</label> before <input type=\"text\" id=\"name\" ...>, and <meta name=\"description\" content=\"...\"> in the head.",
   "checks": [on("join.html", cnt("label[for=\"name\"]", "The name box has a label", "Add <code>&lt;label for=\"name\"&gt;Your name&lt;/label&gt;</code>.")),
              on("join.html", cnt("input#name", "The label matches the box id", "The box needs <code>id=\"name\"</code>.")),
              on("join.html", meta("description", "join.html has a description", "Add a description metatag to join.html.")), VALID],
   "solution": HOME, "solution_files": {"events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_FULL}},
 ]})

# ---------- Lesson 5: final quiz and project ----------
P_HOME0 = ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Space Club</title>", "  </head>", "  <body>", "    <!-- Build the Home page here -->", "  </body>", "</html>"]
P_EVENTS0 = ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Events - Space Club</title>", "  </head>", "  <body>", "    <!-- Build the Events page here -->", "  </body>", "</html>"]
P_JOIN0 = ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Join - Space Club</title>", "  </head>", "  <body>", "    <!-- Build the Join page here -->", "  </body>", "</html>"]


def per_page(check_for_index):
    """The same check on all three pages."""
    return [check_for_index, on("events.html", check_for_index), on("join.html", check_for_index)]


def vp_check(page_label):
    return meta("viewport", f"{page_label} has the viewport tag", f"Add the viewport tag to {page_label}.", content="width=device-width, initial-scale=1")


def desc_check(page_label):
    return meta("description", f"{page_label} has a description", f"Add a description metatag to {page_label}.")


FINAL_CHECKS = (
    [link_to(), link_to("events.html"), link_to("join.html")] +
    [vp_check("index.html"), on("events.html", vp_check("events.html")), on("join.html", vp_check("join.html"))] +
    [desc_check("index.html"), on("events.html", desc_check("events.html")), on("join.html", desc_check("join.html"))] +
    [cnt("header h1", "index.html has a header with an h1", "Add a <code>header</code> with an <code>h1</code>."), cnt("nav a", "index.html has a nav with three links", "Add a <code>nav</code> with three links.", min=3),
     on("events.html", cnt("nav a", "events.html has the same nav with three links", "Add the same <code>nav</code> to events.html.", min=3)),
     on("join.html", cnt("nav a", "join.html has the same nav with three links", "Add the same <code>nav</code> to join.html.", min=3)),
     cnt("main", "index.html has a main part", "Add a <code>main</code> part."), cnt("footer", "index.html has a footer", "Add a <code>footer</code>."),
     cnt("main ul li", "The Home page has a list of three items", "Add a <code>ul</code> with three <code>li</code> items.", min=3),
     cnt("img[src=\"images/rocket.png\"][alt]", "The Home page has the rocket picture with alt text", "Add <code>&lt;img src=\"images/rocket.png\" alt=\"...\"&gt;</code>."),
     on("events.html", cnt("table caption", "The Events page has a table with a caption", "Add a <code>table</code> with a <code>caption</code> to events.html.")),
     on("events.html", cnt("th", "The table has th headings", "Add <code>th</code> headings.", min=2)), on("events.html", cnt("td", "The table has td cells", "Add at least two rows of <code>td</code> cells.", min=4)),
     on("join.html", cnt("form label", "The Join page has a form with two labels", "Add a <code>form</code> with a <code>label</code> for each box.", min=2)),
     on("join.html", cnt("form input[required]", "Two boxes are required", "Add <code>required</code> to two boxes.", min=2)),
     on("join.html", cnt("form select option", "The form has a select with options", "Add a <code>select</code> with at least two <code>option</code> items.", min=2)),
     on("join.html", cnt("form button", "The form has a button", "Add a <code>button</code>.")),
     css_in("body", "font-family", label="styles.css sets a font for the body"), css_in("nav", "display", "flex", label="styles.css puts the nav in a row with flexbox"),
     css_in("img", "max-width", "100%", label="styles.css makes pictures shrink to fit"),
     in_media("nav", "flex-direction", "column", "max-width", "styles.css has a media query that puts the nav in a column", "Add <code>@media (max-width: 600px) { nav { flex-direction: column; } }</code> to styles.css.", file="styles.css"),
     at(390, "nav", "flex-direction", "column", "On a phone the menu is in a column", "On a phone the menu needs <code>flex-direction: column</code>."), VALID])

QUIZ5 = [
  {"type": "quiz", "ask": "Which lines go in the head of every page?",
   "options": ["Charset, viewport, title, description and the stylesheet link", "The nav and the footer", "The h1 and the first paragraph", "The table and the form"], "answer": 0,
   "explain": "These lines are the same on every page, except the title and the description, which describe each page."},
  {"type": "quiz", "ask": "True or false? A website needs a different stylesheet for every page.",
   "options": ["True", "False"], "answer": 1,
   "explain": "One shared stylesheet is better. Every page links to it, so the pages stay consistent."},
  {"type": "quiz", "ask": "Which rule puts the menu in a column on a phone?",
   "options": ["<code>@media (max-width: 600px) { nav { flex-direction: column; } }</code>", "<code>nav { flex-direction: column; } @media (min-width: 600px) { }</code>", "<code>@media (max-width: 600) { nav { display: column; } }</code>", "<code>nav { column: phone; }</code>"], "answer": 0,
   "explain": "A max-width media query holds rules for narrow screens, and flex-direction: column stacks the links."},
  {"type": "quiz", "ask": "Which attribute gives a picture a description for people who cannot see it?",
   "options": ["alt", "src", "width", "title"], "answer": 0,
   "explain": "The alt text is read out by a screen reader and shown if the picture does not load."},
  {"type": "quiz", "ask": "What do you do to put a website online?",
   "options": ["Upload the files to a web host", "Print the files", "Email the files to every visitor", "Rename the files to .exe"], "answer": 0,
   "explain": "A web host stores your files so visitors can open them from anywhere."},
  {"type": "quiz", "ask": "What do visitors type to find your website?",
   "options": ["The domain name", "The file size", "The viewport", "The alt text"], "answer": 0,
   "explain": "A domain name, such as www.spaceclub.example, is the address of your website."},
]
lessons.append({"id": "section-11-quiz-and-project", "title": "Final Quiz and Project",
 "summary": "Answer the final quiz, then build the whole three-page Space Club website with one stylesheet, and get your certificate.",
 "certificate": True, "certificate_text": "and built a website of three pages with one shared stylesheet.",
 "steps": [
  {"type": "learn", "title": "Putting a website online",
   "html": "<p>You can plan, style, build and test a website. The last step is to put it online.</p>"
           "<p>A <strong>web host</strong> is a computer that stores your website's files so visitors can open them.</p><!--term-->"
           "<p>You <strong>upload</strong> your files to the web host. You keep the same folders, so every relative path still works.</p><!--term-->"
           "<p>Visitors find your site by its <strong>domain name</strong>, the address they type in the browser.</p><!--term-->",
   "terms": [T["web host"], T["upload"], T["domain name"]], "image": img("html2-final-online", ALT["online"]),
   "remember": REM[5]},
  *QUIZ5,
  {"type": "fill", "ask": "Complete the head of a page from the Space Club template.",
   "code": L("<head>", "  <meta [[charset]]=\"utf-8\">", "  <meta name=\"[[viewport]]\" content=\"width=device-width, initial-scale=1\">", "  <title>Space Club</title>", "  <link rel=\"stylesheet\" [[href]]=\"styles.css\">", "</head>"),
   "extra": ["author", "src", "device"],
   "explain": "The charset comes first, then the viewport, the title and the link to the shared stylesheet."},
  {"type": "fill", "ask": "Complete the Events table.",
   "code": L("<[[table]]>", "  <[[caption]]>Events this term</caption>", "  <tr><[[th]]>Date</th><th>Event</th></tr>", "  <tr><td>5 March</td><td>Night sky walk</td></tr>", "</table>"),
   "extra": ["list", "label", "td"],
   "explain": "A table holds the rows. The caption names it, and th marks a heading cell."},
  {"type": "code", "title": "Final project: the Space Club website", "project": True,
   "html": "<p>Build the whole <strong>Space Club website</strong>. Use the file tabs. Plan it with your site map: <code>index.html</code>, <code>events.html</code>, <code>join.html</code> and <code>styles.css</code>. Your website needs:</p>"
           "<ul><li>In the head of <strong>all three pages</strong>: a <strong>viewport</strong> tag, a <strong>description</strong> of your own, and a link to <strong>styles.css</strong>.</li>"
           "<li>The same <code>nav</code> menu on all three pages, linking to each page.</li>"
           "<li><strong>Home:</strong> a <code>header</code> with an <code>h1</code>, a <code>main</code> part, a <strong>list</strong> of three items, the picture <strong>images/rocket.png</strong> with alt text, and a <code>footer</code>.</li>"
           "<li><strong>Events:</strong> a <strong>table</strong> with a caption, <code>th</code> headings and at least two rows.</li>"
           "<li><strong>Join:</strong> a <strong>form</strong> with two labelled, required boxes, a <code>select</code> and a button.</li>"
           "<li><strong>styles.css:</strong> a body font, a flex nav, <code>img { max-width: 100% }</code>, and a media query that puts the nav in a column on a phone.</li></ul>"
           "<p>Press <strong>Phone</strong> to test it. When every check passes, press <strong>Save</strong> to keep your website in one ZIP folder.</p>",
   "starter": P_HOME0, "files": {"events.html": P_EVENTS0, "join.html": P_JOIN0, "styles.css": EMPTY_CSS},
   "hint": "Start from the page template: copy the head and the nav onto every page. Build styles.css first. Home: header, nav, main (h2, ul, img), footer. Events: a table. Join: a form with labels.",
   "checks": FINAL_CHECKS, "solution": HOME, "solution_files": {"events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_FULL}},
  {"type": "learn", "title": "What next?",
   "html": "<p>Well done! You finished HTML and CSS Advanced. You can now plan and build a small, modern website that works on a phone.</p>"
           "<ul><li>Try the <a href=\"../tools/html-css-js-editor.html\">Code Editor tool</a> to build your own pages with HTML, CSS and JavaScript.</li>"
           "<li>Make your pages do things with <a href=\"../js-course/index.html\">JavaScript Basic</a>.</li><li>Learn to program with the <a href=\"../python-course/index.html\">Python Basic</a>.</li></ul>"
           "<p>Press <strong>Finish lesson</strong> to print your certificate.</p>"},
 ]})

for l in lessons:
    for s in l["steps"]:
        for c in s.get("checks", []):
            if c.get("text") == "":
                del c["text"]

if __name__ == "__main__":
    json.dump({"lessons": lessons}, open(C2 / "section-11.json", "w"), indent=1, ensure_ascii=False)
    open(C2 / "section-11.json", "a").write("\n")
    print("lessons", len(lessons))
