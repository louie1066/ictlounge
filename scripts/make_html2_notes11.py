"""Builds content/html-course-2/notes-11.json (Section 11 notes; key word cards and alt text come from make_html2_section11.py).
Run: python3 scripts/make_html2_notes11.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html2_section11 import (T, ALT, C2, pg, NAV3, HOME, EVENTS, JOIN, CSS_FULL, CSS_BASE, MAIN_HOME, MAIN_EVENTS, MAIN_JOIN, full, D_HOME, D_EVENTS, D_JOIN)   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], "say": T[n]["say"]} for n in names]


def im(key):
    return {"src": f"html-course-2/html2-final-{key}.svg", "alt": ALT[key]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def rep(lines, old, new):
    out = [x.replace(old, new) for x in lines]
    assert out != lines, old
    return out


def without(lines, *parts):
    return [x for x in lines if not any(p in x for p in parts)]


EV_FILES = {"events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_FULL}
HOME_ONLY = {"styles.css": CSS_FULL}
SMALL = ["<h1>Space Club</h1>", "<p>We love space.</p>"]
HEAD_CSS = ["body {", "  font-family: Arial, sans-serif;", "}", "h1 {", "  color: navy;", "}"]

concepts = [
 {"id": "plan-notes", "lesson": "plan-your-website", "title": "Plan a website",
  "intro": "<p>Plan before you code. A <strong>site map</strong> is a drawing of every page and the links between them. A <strong>wireframe</strong> is a rough sketch of one page, drawn before any code. A website must be <strong>consistent</strong>: the same menu, fonts and colours on every page.</p>",
  "terms": terms("site map", "wireframe", "consistent"),
  "steps": ["List the pages your website needs.", "Draw a site map with an arrow for every link.", "Sketch a wireframe of each page, with a box for the header, menu, main part and footer.", "Name the files with small letters and no spaces, such as <code>events.html</code>.", "Plan one menu and use it on every page."],
  "images": [im("sitemap"), im("wireframe")],
  "example": {"title": "the home page of the plan", "intro": "<p>Click <strong>Try it</strong>, press Run, then open the other tabs.</p>", "code": HOME, "files": EV_FILES,
              "explain": ["The menu links to all three pages.", "Every page uses the same <code>styles.css</code>."]},
  "mistakes": [
    {"wrong": "(start writing code with no plan)", "why": "You may build pages you do not need, and have to change a lot later.", "right": "(draw a site map, then a wireframe, then write code)"},
    {"wrong": "<a href=\"Events Page.html\">", "why": "File names with capital letters and spaces cause broken links.", "right": "<a href=\"events.html\">"},
    {"wrong": "(a different menu on each page)", "why": "Visitors get lost when the menu changes.", "right": "(the same nav on every page)"}],
  "practice": [
    {"level": "Easy", "title": "Add the menu", "task": "<p>Add a <code>nav</code> with links to index.html, events.html and join.html.</p>",
     "starter": pg("Space Club", ["<h1>Space Club</h1>", "<!-- Add the nav here -->"], vp=True), "files": EV_FILES,
     "solution": pg("Space Club", ["<h1>Space Club</h1>"] + NAV3, vp=True), "solution_files": EV_FILES, "explain": pts("A nav holds the menu links.")},
    {"level": "Medium", "title": "Fix the broken link", "task": "<p>The Events link does not work. Press Check your code, then fix it.</p>",
     "starter": rep(HOME, "href=\"events.html\"", "href=\"event.html\""), "files": EV_FILES, "solution": HOME, "solution_files": EV_FILES, "explain": pts("The link must match the file name exactly.")},
    {"level": "Challenge", "title": "The same menu on the second page", "task": "<p>Click the <strong>events.html</strong> tab. Add the same nav menu as the Home page, under the header.</p>",
     "starter": HOME, "files": {"events.html": without(EVENTS, "<nav>", "href=\"index.html\"", "href=\"events.html\"", "href=\"join.html\"", "</nav>"), "join.html": JOIN, "styles.css": CSS_FULL},
     "solution": HOME, "solution_files": EV_FILES, "explain": pts("Copy the nav to every page.")}]},
 {"id": "stylesheet-notes", "lesson": "stylesheet-first", "title": "The shared stylesheet",
  "intro": "<p>A <strong>shared stylesheet</strong> is one CSS file that every page links to. Choose a <strong>colour palette</strong> of three or four colours first. Check the <strong>contrast</strong> between text and background, so the words are easy to read.</p>",
  "terms": terms("shared stylesheet", "colour palette", "contrast"),
  "steps": ["Create <code>styles.css</code>.", "Choose three or four colours.", "Write rules for the body, header, nav, main, footer and pictures.", "Add the media query for phones at the end.", "Link every page with <code>&lt;link rel=\"stylesheet\" href=\"styles.css\"&gt;</code>."],
  "images": [im("palette")],
  "example": {"title": "a stylesheet with a palette", "intro": "<p>Click <strong>Try it</strong>. Open the <strong>styles.css</strong> tab and change a colour.</p>", "code": HOME, "files": {"events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_FULL},
              "explain": ["The header is navy with white text.", "All three pages share these rules."]},
  "mistakes": [
    {"wrong": "header { background: white; color: #e2e8f0; }", "why": "Pale text on white is almost invisible. The contrast is poor.", "right": "header { background: white; color: #1e3a8a; }"},
    {"wrong": "(a link to styles.css on only the home page)", "why": "The other pages have no styles.", "right": "(a link to styles.css on every page)"},
    {"wrong": "href=\"C:\\site\\styles.css\"", "why": "An absolute path breaks on another computer.", "right": "href=\"styles.css\""}],
  "practice": [
    {"level": "Easy", "title": "Link the stylesheet", "task": "<p>Link the page to <strong>styles.css</strong>.</p>",
     "starter": pg("Space Club", SMALL, css=False, head=["<!-- Link the stylesheet here -->"]), "files": {"styles.css": HEAD_CSS},
     "solution": pg("Space Club", SMALL), "solution_files": {"styles.css": HEAD_CSS}, "explain": pts("The link goes in the head.")},
    {"level": "Medium", "title": "Fix the contrast", "task": "<p>The heading is too pale to read. Open <strong>styles.css</strong> and make it dark navy.</p>",
     "starter": pg("Space Club", SMALL), "files": {"styles.css": ["body {", "  font-family: Arial, sans-serif;", "}", "h1 {", "  color: #e2e8f0;", "}"]},
     "solution": pg("Space Club", SMALL), "solution_files": {"styles.css": HEAD_CSS}, "explain": pts("Dark text on a light background has good contrast.")},
    {"level": "Challenge", "title": "Style the menu", "task": "<p>In <strong>styles.css</strong>, put the nav in a row with a gap of 20px and a light blue background.</p>",
     "starter": HOME, "files": {"events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_BASE[:CSS_BASE.index("nav {")] + CSS_BASE[CSS_BASE.index("main {"):]},
     "solution": HOME, "solution_files": EV_FILES, "explain": pts("One rule styles the menu on every page.")}]},
 {"id": "pages-notes", "lesson": "build-the-pages", "title": "Build the pages",
  "intro": "<p>Start every page from a <strong>page template</strong>: the same head and menu, and a new title and main part. Keep the <strong>heading order</strong>: one <code>h1</code>, then <code>h2</code>, then <code>h3</code>. Use a list for items, a table for data, and a form with labels for questions.</p>",
  "terms": terms("page template", "heading order"),
  "steps": ["Copy the template for the new page.", "Change the title, the description and the <code>h1</code>.", "Build the main part: a list, a table or a form.", "Give every picture alt text.", "Give every form box a label."],
  "images": [im("template")],
  "example": {"title": "the events page", "intro": "<p>Click <strong>Try it</strong>, then click the <strong>events.html</strong> tab and press Run. This page uses a table, because dates and events are data.</p>", "code": HOME, "files": EV_FILES,
              "explain": ["The caption names the table.", "The th cells are headings."]},
  "mistakes": [
    {"wrong": "<h1>Club</h1> <h4>Events</h4>", "why": "The headings skip levels, so a screen reader user gets confused.", "right": "<h1>Club</h1> <h2>Events</h2>"},
    {"wrong": "<input type=\"text\" name=\"name\">", "why": "The box has no label, so people do not know what to type.", "right": "<label for=\"name\">Name</label> <input type=\"text\" id=\"name\" name=\"name\">"},
    {"wrong": "<img src=\"images/rocket.png\">", "why": "No alt text. A screen reader cannot describe the picture.", "right": "<img src=\"images/rocket.png\" alt=\"A rocket\">"}],
  "practice": [
    {"level": "Easy", "title": "Fix the heading order", "task": "<p>The second heading skips a level. Fix it.</p>",
     "starter": full("Space Club", ["<h4>What we do</h4>", "<p>We watch the sky.</p>"], "Space Club", D_HOME), "solution": full("Space Club", ["<h2>What we do</h2>", "<p>We watch the sky.</p>"], "Space Club", D_HOME),
     "files": EV_FILES, "solution_files": EV_FILES, "explain": pts("After an h1, use an h2.")},
    {"level": "Medium", "title": "Name the table", "task": "<p>Click the <strong>events.html</strong> tab. Add a <code>caption</code> to the table.</p>",
     "starter": HOME, "files": {"events.html": full("Club events", [x for x in MAIN_EVENTS if "caption" not in x], "Events - Space Club", D_EVENTS), "join.html": JOIN, "styles.css": CSS_FULL},
     "solution": HOME, "solution_files": EV_FILES, "explain": pts("The caption goes right after the table tag.")},
    {"level": "Challenge", "title": "Label the box", "task": "<p>Add a label for the name box, tied to it with <code>for</code> and <code>id</code>.</p>",
     "starter": full("Join the club", ["<form>", "  <input type=\"text\" id=\"name\" name=\"name\" required>", "  <button type=\"submit\">Join the club</button>", "</form>"], "Join - Space Club", D_JOIN),
     "solution": full("Join the club", ["<form>", "  <label for=\"name\">Your name</label>", "  <input type=\"text\" id=\"name\" name=\"name\" required>", "  <button type=\"submit\">Join the club</button>", "</form>"], "Join - Space Club", D_JOIN),
     "files": EV_FILES, "solution_files": EV_FILES, "explain": pts("The for and the id must match.")}]},
 {"id": "test-notes", "lesson": "test-your-website", "title": "Test your website",
  "intro": "<p>Test your website like a visitor. Click every link, check every path, press Phone, Tablet and Desktop, and read the spelling. Check <strong>accessibility</strong> too: alt text, labels and headings in order. Fix one mistake at a time, then test again.</p>",
  "terms": terms("accessibility"),
  "steps": ["Click every link in the menu.", "Check that every path is relative.", "Press Phone, Tablet and Desktop.", "Read every page for spelling mistakes.", "Check the alt text, the labels and the headings.", "Fix one mistake, then test again."],
  "images": [im("checklist")],
  "example": {"title": "a tested page", "intro": "<p>Click <strong>Try it</strong>, press Run, then press Phone.</p>", "code": HOME, "files": {"events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_FULL},
              "explain": ["On a phone the menu is a column.", "The picture has alt text and a relative path."]},
  "mistakes": [
    {"wrong": "src=\"C:\\Users\\Sam\\rocket.png\"", "why": "An absolute path works only on one computer.", "right": "src=\"images/rocket.png\""},
    {"wrong": "(testing only on a desktop screen)", "why": "Many visitors use a phone.", "right": "(press Phone, Tablet and Desktop)"},
    {"wrong": "(fixing five mistakes, then testing)", "why": "You will not know which change caused a new problem.", "right": "(fix one mistake, then test again)"}],
  "practice": [
    {"level": "Easy", "title": "Make the path relative", "task": "<p>The picture path only works on one computer. Fix it.</p>",
     "starter": rep(HOME, "images/rocket.png", "C:\\Users\\Sam\\rocket.png"), "files": {"events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_FULL}, "solution": HOME, "solution_files": {"events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_FULL},
     "explain": pts("Use a relative path.")},
    {"level": "Medium", "title": "Add the alt text", "task": "<p>Add alt text to the picture.</p>",
     "starter": rep(HOME, " alt=\"A rocket flying into space\"", ""), "files": {"events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_FULL}, "solution": HOME, "solution_files": {"events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_FULL},
     "explain": pts("Alt text describes the picture.")},
    {"level": "Challenge", "title": "Menu and viewport", "task": "<p>The Join link is wrong, and the Events page has no viewport tag. Fix both.</p>",
     "starter": rep(HOME, "href=\"join.html\"", "href=\"joinus.html\""), "files": {"events.html": without(EVENTS, "viewport"), "join.html": JOIN, "styles.css": CSS_FULL}, "solution": HOME, "solution_files": {"events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_FULL},
     "explain": pts("Test every page, not only the home page.")}]},
 {"id": "online-notes", "lesson": "section-11-quiz-and-project", "title": "Putting a website online",
  "intro": "<p>A website is a set of files that work together. A <strong>web host</strong> is a computer that stores the files so visitors can open them. You <strong>upload</strong> your files to the host. Visitors find your site by its <strong>domain name</strong>.</p>",
  "terms": terms("web host", "upload", "domain name"),
  "steps": ["Test the website on your own computer.", "Download your website as a ZIP.", "Choose a web host.", "Upload the files and keep the same folders.", "Open the domain name and test again."],
  "images": [im("online")],
  "example": {"title": "a website ready to upload", "intro": "<p>Click <strong>Try it</strong>. Every link and path is relative, so the website works wherever it is stored.</p>", "code": HOME, "files": {"events.html": EVENTS, "join.html": JOIN, "styles.css": CSS_FULL},
              "explain": ["The files link to each other with short names.", "The folders stay the same after the upload."]},
  "mistakes": [
    {"wrong": "href=\"file:///C:/club/events.html\"", "why": "This link points to a file on one computer.", "right": "href=\"events.html\""},
    {"wrong": "(uploading only index.html)", "why": "The other pages, the stylesheet and the pictures are missing.", "right": "(upload every file and folder)"},
    {"wrong": "(changing the folder names after the upload)", "why": "The relative paths no longer match.", "right": "(keep the same folders)"}],
  "practice": [
    {"level": "Easy", "title": "A link that survives the upload", "task": "<p>Fix the Events link so it works on any computer.</p>",
     "starter": rep(HOME, "href=\"events.html\"", "href=\"file:///C:/club/events.html\""), "files": EV_FILES, "solution": HOME, "solution_files": EV_FILES, "explain": pts("Use the file name only.")},
    {"level": "Medium", "title": "A stylesheet that survives the upload", "task": "<p>Fix the stylesheet link.</p>",
     "starter": rep(HOME, "href=\"styles.css\"", "href=\"C:\\club\\styles.css\""), "files": EV_FILES, "solution": HOME, "solution_files": EV_FILES, "explain": pts("A relative path works after the upload.")},
    {"level": "Challenge", "title": "Ready for phones", "task": "<p>Add the viewport tag to the Join page before you upload.</p>",
     "starter": HOME, "files": {"events.html": EVENTS, "join.html": without(JOIN, "viewport"), "styles.css": CSS_FULL}, "solution": HOME, "solution_files": EV_FILES, "explain": pts("Every page needs the viewport tag.")}]},
]
notes = {"title": "Section 11 Notes: Final Project",
         "summary": "Detailed notes for Section 11 of HTML and CSS Advanced: planning a website with a site map and a wireframe, the shared stylesheet, building the pages from a template, testing and accessibility, and putting a website online.",
         "concepts": concepts}
json.dump(notes, open(C2 / "notes-11.json", "w"), indent=1, ensure_ascii=False)
open(C2 / "notes-11.json", "a").write("\n")
print("concepts", len(concepts))
