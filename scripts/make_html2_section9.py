"""Builds content/html-course-2/section-9.json (HTML and CSS Advanced, Section 9 A Website with Several Files).
Run: python3 scripts/make_html2_section9.py
Diagrams come from scripts/make_html2_diagrams.py (section_9). Notes: scripts/make_html2_notes9.py reuses T, ALT, REM and the page helpers.
First section that uses file tabs in its content: "files" / "solution_files" hold the other files of the website (index.html is the
main code). Checks with "page" look at another page, and css_rule / code_has / code_lacks with "file" look at one file.
No Exam corner (Mark, 18 Dec 2026)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html2_section2 import C2, VALID, img, L, page, rule, shows   # noqa: E402,F401
from make_html2_section3 import cnt, lacks, has, changed, NO_STYLE_ATTR   # noqa: E402,F401

PICS = Path(__file__).resolve().parent.parent / "images" / "html-course-2"


def alt_of(name):
    """The longer alt text is the <title> of the diagram, so the two always match."""
    return re.search(r"<title>(.*?)</title>", (PICS / f"{name}.svg").read_text(encoding="utf-8"), re.S).group(1)


ALT = {k: alt_of(f"html2-site-{k}") for k in ["folder", "stylesheet", "paths", "menu", "cascade", "mailto", "targets"]}


def site(title, body, css=True, head=None):
    """A whole page that links to styles.css (css=False: no link). head: extra lines for the head."""
    return (["<!DOCTYPE html>", "<html>", "  <head>", f"    <title>{title}</title>"] +
            (["    <link rel=\"stylesheet\" href=\"styles.css\">"] if css else []) + ["    " + h for h in (head or [])] +
            ["  </head>", "  <body>"] + ["    " + b if b else "" for b in body] + ["  </body>", "</html>"])


def link_to(css_page=None, href="styles.css"):
    """file_link check: the page (index.html, or css_page) links to the stylesheet with a relative path."""
    c = {"type": "file_link", "href": href, "label": f"{css_page or 'index.html'} links to {href}",
         "fail": f"In the head of {css_page or 'index.html'}, add <code>&lt;link rel=\"stylesheet\" href=\"{href}\"&gt;</code>."}
    if css_page:
        c["page"] = css_page
    return c


def attr_(selector, name, label, fail, value=None, contains=None, pg=None):
    c = {"type": "attr", "selector": selector, "name": name, "label": label, "fail": fail}
    if value is not None:
        c["value"] = value
    if contains is not None:
        c["contains"] = contains
    if pg:
        c["page"] = pg
    return c


def on(pg, check):
    """The same check, on another page of the website."""
    return dict(check, page=pg)


def css_in(sel, prop, value=None, label=None, fail=None):
    """css_rule check in styles.css only."""
    c = rule(sel, prop, value, label=label)
    c["file"] = "styles.css"
    c["fail"] = fail or f"In styles.css, add <code>{prop}: {value or '...'};</code> to the <code>{sel}</code> rule."
    return c


NAV = ["<nav>", "  <a href=\"index.html\">Home</a>", "  <a href=\"about.html\">About</a>", "</nav>"]
NAV3 = ["<nav>", "  <a href=\"index.html\">Home</a>", "  <a href=\"about.html\">About</a>", "  <a href=\"contact.html\">Contact</a>", "</nav>"]
CSS = ["body {", "  font-family: Arial, sans-serif;", "  background: #f0f9ff;", "}", "h1 {", "  color: navy;", "}"]

T = {
    "website": {"word": "website", "say": "A folder of pages, a stylesheet and pictures that work together.", "eg": "club-website/", "mark": "club-website/"},
    "file name": {"word": "file name", "say": "Use small letters and no spaces, and end with .html, .css or .png.", "eg": "about.html", "mark": "about.html"},
    "folder": {"word": "folder", "say": "Holds files. A slash after a name means a folder.", "eg": "images/robot.png", "mark": "images/"},
    "index.html": {"word": "index.html", "say": "The home page. A web server opens it first.", "eg": "club-website/index.html", "mark": "index.html"},
    "external stylesheet": {"word": "external stylesheet", "say": "A .css file of rules that can style every page of a website.", "eg": "styles.css", "mark": "styles.css"},
    "link tag": {"word": "link tag", "say": "Joins a page to a stylesheet. It goes in the head.", "eg": "<link rel=\"stylesheet\" href=\"styles.css\">", "mark": "<link"},
    ".css file": {"word": ".css file", "say": "Holds only CSS rules. It has no style tags.", "eg": "h1 { color: navy; }", "mark": "h1"},
    "path": {"word": "path", "say": "Says where a file is, so a page can find it.", "eg": "<img src=\"images/robot.png\">", "mark": "images/robot.png"},
    "relative path": {"word": "relative path", "say": "Starts from the page's own folder. It works on any computer.", "eg": "href=\"about.html\"", "mark": "about.html"},
    "absolute path": {"word": "absolute path", "say": "The whole way from the top, such as C:\\Users\\... or https://... For your own files it breaks when the website moves.", "eg": "C:\\Users\\Sam\\robot.png", "mark": "C:\\Users\\Sam\\"},
    "../": {"word": "../", "say": "Means go up one folder.", "eg": "<a href=\"../index.html\">Home</a>", "mark": "../"},
    "internal link": {"word": "internal link", "say": "A link to another page of your own website, with a relative path.", "eg": "<a href=\"about.html\">About</a>", "mark": "href=\"about.html\""},
    "navigation menu": {"word": "navigation menu", "say": "The same links on every page, so visitors can always move around.", "eg": "<nav> <a href=\"index.html\">Home</a> </nav>", "mark": "<nav>"},
    "cascade": {"word": "cascade", "say": "The rules that decide which style wins when two styles clash.", "eg": "stylesheet, then <style>, then style=\"\"", "mark": "style=\"\""},
    "internal style": {"word": "internal style", "say": "A style block in the head. It styles one page only.", "eg": "<style> h1 { color: green; } </style>", "mark": "<style>"},
    "inline style": {"word": "inline style", "say": "A style attribute on one tag. It beats the other two.", "eg": "<p style=\"color: red;\">", "mark": "style=\"color: red;\""},
    "mailto:": {"word": "mailto:", "say": "Starts a link that opens the visitor's email app, with a new email to that address.", "eg": "<a href=\"mailto:club@school.com\">", "mark": "mailto:"},
    "subject": {"word": "subject", "say": "?subject= fills in the email's subject line. Use %20 for a space.", "eg": "mailto:club@school.com?subject=Join%20us", "mark": "?subject="},
    "target": {"word": "target", "say": "Says where a link opens.", "eg": "<a href=\"news.html\" target=\"_blank\">", "mark": "target"},
    "_blank and _self": {"word": "_blank and _self", "say": "_blank opens a new tab. _self opens in the same tab, which is the default.", "eg": "target=\"_blank\"", "mark": "_blank"},
    "named window": {"word": "named window", "say": "A target with your own name opens one window, and every link with that name uses it again.", "eg": "target=\"pics\"", "mark": "pics"},
    "base target": {"word": "base target", "say": "Sets the target for every link on the page. It goes in the head.", "eg": "<base target=\"_blank\">", "mark": "<base"},
}

REM = {
    1: ["A website is a folder of files: pages, a stylesheet and a folder of pictures.", "The home page is called <code>index.html</code>.", "Use small letters and no spaces in file names."],
    2: ["A .css file holds only CSS rules, with no <code>style</code> tags.", "Link it in the head with <code>&lt;link rel=\"stylesheet\" href=\"styles.css\"&gt;</code>.", "One stylesheet can style every page."],
    3: ["Use relative paths for your own files: <code>images/robot.png</code>.", "A path such as <code>C:\\Users\\...</code> only works on one computer, so it breaks when the website moves.", "Full web addresses (<code>https://...</code>) are for other websites."],
    4: ["Link to your own pages with relative paths, such as <code>&lt;a href=\"about.html\"&gt;</code>.", "Put the same menu on every page, so visitors never get lost."],
    5: ["When two rules with the same selector clash, the last one wins, so a <code>style</code> block after the link beats the stylesheet.", "An inline style beats both.", "Use the stylesheet for the whole site, a <code>style</code> block for one page, and inline styles hardly ever."],
    6: ["A <code>mailto:</code> link opens the visitor's email app, addressed to you.", "Add <code>?subject=</code> to fill in the subject line, and use <code>%20</code> for a space."],
    7: ["<code>target=\"_blank\"</code> opens a new tab, and <code>_self</code> uses the same one.", "A named target opens one window and uses it again.", "<code>&lt;base target=\"...\"&gt;</code> in the head sets the target for every link on the page."],
    8: ["A website shares one stylesheet across all its pages.", "Use relative paths, the same menu on every page, and a <code>mailto:</code> link for contact."],
}

lessons = []

# ---------- Lesson 1: files and folders ----------
ABOUT1 = site("About us", ["<h1>About us</h1>", "<p>We meet on Mondays.</p>", "<a href=\"index.html\">Back home</a>"], css=False)
HOME1 = site("Robot Club", ["<h1>Robot Club</h1>", "<img src=\"images/robot.png\" alt=\"A small robot\" width=\"150\">", "<p><a href=\"about.html\">About us</a></p>"], css=False)
lessons.append({"id": "files-and-folders", "title": "Files and Folders",
 "summary": "See how a website is a folder of pages, a stylesheet and pictures, and use file tabs to work on several pages at once.",
 "steps": [
  {"type": "learn", "title": "A website is a folder",
   "html": "<p>Until now, each page was one file on its own. A real <strong>website</strong> is a folder of files that work together: pages, a stylesheet and pictures.</p><!--term-->"
           "<p>Each file needs a good <strong>file name</strong>. Use small letters, no spaces and the right ending. Computers on the web often treat <code>About.html</code> and <code>about.html</code> as two different files.</p><!--term-->"
           "<p>A <strong>folder</strong> keeps files tidy. Pictures usually go in a folder called <code>images</code>. In a path, a slash after a name means a folder: <code>images/robot.png</code>.</p><!--term-->"
           "<p>The home page is always called <strong>index.html</strong>. When someone visits your website, the web server opens it first. Look at the picture.</p><!--term-->",
   "terms": [T["website"], T["file name"], T["folder"], T["index.html"]],
   "image": img("html2-site-folder", ALT["folder"]),
   "code": HOME1, "files": {"about.html": ABOUT1},
   "after": "<ul><li>Try it. Above the code there are two <strong>file tabs</strong>: index.html and about.html. Click a tab to see that file.</li><li>Press Run, then click <strong>About us</strong> in the preview. The about.html page opens.</li><li>The picture comes from the <code>images</code> folder of this course.</li></ul>",
   "cheat": [{"code": "index.html", "say": "The home page of a website."}, {"code": "images/robot.png", "say": "The file robot.png in the images folder."}, {"code": "<a href=\"about.html\">About</a>", "say": "A link to another page of the website."}]},
  {"type": "quiz", "ask": "Which is the best file name for the home page of a website?",
   "options": ["index.html", "Home Page.html", "MY HOME.HTM", "home page"], "answer": 0,
   "explain": "The home page is called index.html, in small letters with no spaces. A web server opens it first."},
  {"type": "quiz", "ask": "True or false? <code>My Pets.html</code> is a good file name.",
   "options": ["True", "False"], "answer": 1,
   "explain": "It has a capital letter and a space. A better name is my-pets.html or pets.html."},
  {"type": "quiz", "predict": True, "ask": "Predict what happens when you press Run and click <strong>Our robots</strong>. Choose your answer, then run it to check.",
   "code": site("Robot Club", ["<h1>Robot Club</h1>", "<a href=\"robots.html\">Our robots</a>"], css=False),
   "files": {"robots.html": site("Our robots", ["<h1>Our robots</h1>", "<p>We have built three robots.</p>"], css=False)},
   "options": ["The robots.html page opens in the preview", "Nothing, because a link cannot open another file", "The home page goes blank", "A new browser tab opens"], "answer": 0,
   "explain": "robots.html is one of the files of the website, so the link opens it. Clicking a file tab only shows its code.",
   "remember": REM[1]},
  {"type": "fill", "ask": "Complete the home page so it links to about.html and shows robot.png from the images folder.",
   "code": L("<a href=\"[[about.html]]\">About us</a>", "<img src=\"[[images]]/robot.png\" alt=\"A robot\">"),
   "extra": ["About Us.html", "pictures", "robot"],
   "explain": "File names must match exactly, so the link is about.html. The picture is in the images folder, so its path starts with images/."},
  {"type": "code", "title": "Spot the bug: the link does not work",
   "html": "<p>Press Run and click <strong>About us</strong>. The page does not open. Then press <strong>Check your code</strong>. Fix the link so it matches the file name in the tab.</p>",
   "starter": site("Robot Club", ["<h1>Robot Club</h1>", "<p><a href=\"About Us.html\">About us</a></p>"], css=False),
   "files": {"about.html": ABOUT1},
   "hint": "The file tab says about.html: small letters and no space. Write href=\"about.html\".",
   "checks": [cnt("a[href=\"about.html\"]", "The link goes to about.html", "Change the link to <code>href=\"about.html\"</code>, exactly like the file tab."), VALID],
   "solution": site("Robot Club", ["<h1>Robot Club</h1>", "<p><a href=\"about.html\">About us</a></p>"], css=False),
   "solution_files": {"about.html": ABOUT1}},
  {"type": "code", "title": "Your turn: a home page for three files",
   "html": "<p>This website has three pages. Click the tabs to see them. On the home page, index.html:</p><ul><li>Add a link to <strong>about.html</strong> and a link to <strong>contact.html</strong>.</li><li>Show the picture <strong>rocket.png</strong> from the <strong>images</strong> folder, with alt text.</li></ul><p>Press Run and test both links.</p>",
   "starter": site("Space Club", ["<h1>Space Club</h1>", "<!-- Add the picture and the two links here -->"], css=False),
   "files": {"about.html": site("About us", ["<h1>About us</h1>", "<a href=\"index.html\">Home</a>"], css=False),
             "contact.html": site("Contact", ["<h1>Contact</h1>", "<a href=\"index.html\">Home</a>"], css=False)},
   "hint": "<img src=\"images/rocket.png\" alt=\"A rocket\"> then <p><a href=\"about.html\">About us</a></p> and the same for contact.html.",
   "checks": [cnt("a[href=\"about.html\"]", "The home page links to about.html", "Add <code>&lt;a href=\"about.html\"&gt;About us&lt;/a&gt;</code>."),
              cnt("a[href=\"contact.html\"]", "The home page links to contact.html", "Add <code>&lt;a href=\"contact.html\"&gt;Contact&lt;/a&gt;</code>."),
              cnt("img[src=\"images/rocket.png\"][alt]", "The picture comes from images/rocket.png, with alt text", "Add <code>&lt;img src=\"images/rocket.png\" alt=\"A rocket\"&gt;</code>."), VALID],
   "solution": site("Space Club", ["<h1>Space Club</h1>", "<img src=\"images/rocket.png\" alt=\"A rocket\" width=\"150\">", "<p><a href=\"about.html\">About us</a></p>", "<p><a href=\"contact.html\">Contact</a></p>"], css=False),
   "solution_files": {"about.html": site("About us", ["<h1>About us</h1>", "<a href=\"index.html\">Home</a>"], css=False),
                      "contact.html": site("Contact", ["<h1>Contact</h1>", "<a href=\"index.html\">Home</a>"], css=False)}},
 ]})

# ---------- Lesson 2: external stylesheets ----------
HOME2 = site("Robot Club", ["<h1>Robot Club</h1>", "<p>We build robots after school.</p>", "<a href=\"about.html\">About us</a>"])
ABOUT2 = site("About us", ["<h1>About us</h1>", "<p>We meet on Mondays.</p>", "<a href=\"index.html\">Home</a>"])
lessons.append({"id": "external-stylesheets", "title": "External Stylesheets",
 "summary": "Move your CSS into its own file, styles.css, and link every page to it with the link tag.",
 "steps": [
  {"type": "learn", "title": "One stylesheet for every page",
   "html": "<p>A <code>style</code> block only styles its own page. A website with ten pages would need ten copies of the same rules. Instead, put the rules in one <strong>external stylesheet</strong>, a file called <code>styles.css</code>.</p><!--term-->"
           "<p>Each page joins itself to the stylesheet with a <strong>link tag</strong> in its head. Now every page uses the same rules. Change one rule, and every page changes. Look at the picture.</p><!--term-->"
           "<p>A <strong>.css file</strong> holds only CSS rules. Do not write <code>&lt;style&gt;</code> tags in it. Those belong in an HTML page.</p><!--term-->",
   "terms": [T["external stylesheet"], T["link tag"], T[".css file"]],
   "image": img("html2-site-stylesheet", ALT["stylesheet"]),
   "code": HOME2, "files": {"about.html": ABOUT2, "styles.css": CSS},
   "after": "<ul><li>Try it. Press Run. Both pages have a pale blue background and a navy heading.</li><li>Click the <strong>styles.css</strong> tab and change <code>navy</code> to <code>purple</code>. Press Run, then click <strong>About us</strong>. Both pages changed.</li><li><code>rel=\"stylesheet\"</code> says what the file is. <code>href</code> says where it is.</li></ul>",
   "cheat": [{"code": "<link rel=\"stylesheet\" href=\"styles.css\">", "say": "In the head: use the rules in styles.css."}, {"code": "h1 {\n  color: navy;\n}", "say": "A rule in styles.css. No style tags around it."}]},
  {"type": "quiz", "ask": "Where does the link tag for a stylesheet go?",
   "options": ["In the head of each page", "At the end of the stylesheet", "Inside a style block", "After the closing html tag"], "answer": 0,
   "explain": "The link tag goes in the head, so the browser loads the rules before it draws the page."},
  {"type": "quiz", "ask": "True or false? A .css file should start with <code>&lt;style&gt;</code>.",
   "options": ["True", "False"], "answer": 1,
   "explain": "A .css file holds only rules. The style tag is HTML, so it is only used inside a page."},
  {"type": "quiz", "predict": True, "ask": "Predict what colour the heading is. Choose your answer, then run it to check.",
   "code": site("Robot Club", ["<h1>Robot Club</h1>"], head=[]) [:4] + ["    <link rel=\"stylesheet\" href=\"style.css\">"] + site("Robot Club", ["<h1>Robot Club</h1>"])[5:],
   "files": {"styles.css": ["h1 {", "  color: red;", "}"]},
   "options": ["Black, because the file name in the link is wrong", "Red", "Blue", "The page shows an error message"], "answer": 0,
   "explain": "The link asks for style.css, but the file is called styles.css. The browser cannot find it, so the heading keeps its normal black colour.",
   "remember": REM[2]},
  {"type": "fill", "ask": "Complete the head so the page uses the rules in styles.css.",
   "code": L("<head>", "  <title>Robot Club</title>", "  <[[link]] [[rel]]=\"stylesheet\" [[href]]=\"styles.css\">", "</head>"),
   "extra": ["style", "src", "type"],
   "explain": "The link tag joins the page to the stylesheet. rel says it is a stylesheet, and href says where the file is."},
  {"type": "code", "title": "Spot the bug: the heading is not green",
   "html": "<p>The heading should be green, but it is black. Click the <strong>styles.css</strong> tab and look for something that does not belong in a .css file. Fix it.</p>",
   "starter": HOME2, "files": {"about.html": ABOUT2, "styles.css": ["<style>", "h1 {", "  color: green;", "}", "</style>"]},
   "hint": "Delete the <style> and </style> lines from styles.css. A .css file holds only rules.",
   "checks": [{"type": "code_lacks", "file": "styles.css", "pattern": "<\\/?style", "label": "styles.css has no style tags", "fail": "Delete <code>&lt;style&gt;</code> and <code>&lt;/style&gt;</code> from styles.css."},
              shows("h1", "color", "green", "The heading is green", "Make the <code>h1</code> rule in styles.css say <code>color: green;</code>."), VALID],
   "solution": HOME2, "solution_files": {"about.html": ABOUT2, "styles.css": ["h1 {", "  color: green;", "}"]}},
  {"type": "code", "title": "Your turn: style two pages at once",
   "html": "<p>Neither page uses the stylesheet yet.</p><ul><li>Add a <strong>link tag</strong> to the head of <strong>both</strong> pages.</li><li>In <strong>styles.css</strong>, give the <code>body</code> a background colour, and give <code>h1</code> a colour.</li></ul><p>Press Run and check both pages.</p>",
   "starter": site("Robot Club", ["<h1>Robot Club</h1>", "<a href=\"about.html\">About us</a>"], css=False),
   "files": {"about.html": site("About us", ["<h1>About us</h1>", "<a href=\"index.html\">Home</a>"], css=False), "styles.css": ["/* Write your rules here */"]},
   "hint": "In each head: <link rel=\"stylesheet\" href=\"styles.css\">. In styles.css: body { background: lightyellow; } and h1 { color: teal; }",
   "checks": [link_to(), link_to("about.html"),
              css_in("body", "background", label="styles.css gives the body a background"),
              css_in("h1", "color", label="styles.css gives h1 a colour"), VALID],
   "solution": site("Robot Club", ["<h1>Robot Club</h1>", "<a href=\"about.html\">About us</a>"]),
   "solution_files": {"about.html": site("About us", ["<h1>About us</h1>", "<a href=\"index.html\">Home</a>"]), "styles.css": ["body {", "  background: lightyellow;", "}", "h1 {", "  color: teal;", "}"]}},
 ]})

# ---------- Lesson 3: relative and absolute paths ----------
lessons.append({"id": "relative-and-absolute-paths", "title": "Relative and Absolute Paths",
 "summary": "Find out why paths like images/robot.png keep working when a website moves, and why paths like C:\\Users\\... break.",
 "steps": [
  {"type": "learn", "title": "Telling a page where a file is",
   "html": "<p>Every <code>src</code> and <code>href</code> holds a <strong>path</strong>: it tells the page where to find a file.</p><!--term-->"
           "<p>A <strong>relative path</strong> starts from the page's own folder. <code>about.html</code> means \"in my folder\". <code>images/robot.png</code> means \"in the images folder inside my folder\". Copy the whole folder to another computer, or put it on the web, and these paths still work.</p><!--term-->"
           "<p>An <strong>absolute path</strong> gives the whole way from the top, such as <code>C:\\Users\\Sam\\site\\robot.png</code>. That folder is only on Sam's computer, so the picture breaks everywhere else. Full web addresses such as <code>https://www.nasa.gov</code> are absolute too. They are right for other people's websites. Look at the picture.</p><!--term-->"
           "<p>A page inside a folder can reach a file one folder up with <strong>../</strong>. A page in <code>clubs/chess.html</code> links home with <code>../index.html</code>.</p><!--term-->",
   "terms": [T["path"], T["relative path"], T["absolute path"], T["../"]],
   "image": img("html2-site-paths", ALT["paths"]),
   "code": site("Robot Club", ["<h1>Robot Club</h1>", "<img src=\"images/robot.png\" alt=\"A small robot\" width=\"150\">", "<p><a href=\"about.html\">About us</a></p>", "<p><a href=\"https://www.nasa.gov\" target=\"_blank\">NASA</a></p>"]),
   "files": {"about.html": ABOUT2, "styles.css": CSS},
   "after": "<ul><li>Try it. The stylesheet, the picture and the About link all use relative paths.</li><li>The NASA link is a full web address, because NASA's page is not in your folder.</li><li>Change the picture's path to <code>C:\\Users\\Sam\\robot.png</code>, press Run, then <strong>Check your code</strong>. The picture breaks, and the help box explains why.</li></ul>",
   "cheat": [{"code": "images/robot.png", "say": "Relative: the images folder inside my folder."}, {"code": "../index.html", "say": "Relative: up one folder, then index.html."}, {"code": "https://www.nasa.gov", "say": "Absolute: another website."}]},
  {"type": "quiz", "ask": "Which of these is a relative path?",
   "options": ["images/robot.png", "C:\\Users\\Sam\\robot.png", "file:///C:/Users/Sam/robot.png", "/Users/sam/Desktop/robot.png"], "answer": 0,
   "explain": "images/robot.png starts from the page's own folder. The others start from the top of one computer."},
  {"type": "quiz", "ask": "Sam's page uses <code>C:\\Users\\Sam\\site\\logo.png</code>. Why does the logo break when the website goes online?",
   "options": ["The web server has no C:\\Users\\Sam folder", "Pictures cannot be shown online", "The file name has a capital letter", "Logos must be in a .css file"], "answer": 0,
   "explain": "That path only exists on Sam's computer. A relative path, such as logo.png or images/logo.png, works anywhere."},
  {"type": "quiz", "ask": "A page is in the folder <code>clubs/</code>. Which link goes to <code>index.html</code>, one folder up?",
   "options": ["../index.html", "clubs/index.html", "index.html/..", "up/index.html"], "answer": 0,
   "explain": "../ means go up one folder. From inside clubs/, ../index.html is the home page."},
  {"type": "quiz", "predict": True, "ask": "Predict what the preview shows. Choose your answer, then run it to check.",
   "code": ["<h1>My robot</h1>", "<img src=\"C:\\Users\\Sam\\Desktop\\robot.png\" alt=\"A small robot\">"],
   "options": ["Only the alt text, because the picture cannot be found", "The robot picture", "Nothing at all", "An error page"], "answer": 0,
   "explain": "That path is on Sam's computer, not on this one, so the picture cannot be found. The browser shows the alt text instead.",
   "remember": REM[3]},
  {"type": "fill", "ask": "Complete the paths so they work on any computer.",
   "code": L("<link rel=\"stylesheet\" href=\"[[styles.css]]\">", "<img src=\"[[images/robot.png]]\" alt=\"A robot\">"),
   "extra": ["C:\\Users\\Sam\\styles.css", "file:///robot.png"],
   "explain": "Relative paths start from the page's own folder, so they keep working when the website moves."},
  {"type": "code", "title": "Spot the bug: it only works on Sam's computer",
   "html": "<p>Sam built this page on a laptop. Online, the stylesheet and the picture are missing. Press <strong>Check your code</strong>, then change both paths to relative paths.</p>",
   "starter": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Robot Club</title>", "    <link rel=\"stylesheet\" href=\"C:\\Users\\Sam\\Desktop\\site\\styles.css\">", "  </head>", "  <body>", "    <h1>Robot Club</h1>",
               "    <img src=\"file:///C:/Users/Sam/Desktop/site/images/robot.png\" alt=\"A small robot\" width=\"150\">", "  </body>", "</html>"],
   "files": {"styles.css": CSS},
   "hint": "The stylesheet is in the same folder, so href=\"styles.css\". The picture is in the images folder, so src=\"images/robot.png\".",
   "checks": [link_to(), attr_("img", "src", "The picture uses images/robot.png", "Change the picture's path to <code>images/robot.png</code>.", value="images/robot.png"),
              shows("h1", "color", "navy", "The stylesheet works: the heading is navy", "Fix the link tag so it finds styles.css."), VALID],
   "solution": site("Robot Club", ["<h1>Robot Club</h1>", "<img src=\"images/robot.png\" alt=\"A small robot\" width=\"150\">"]),
   "solution_files": {"styles.css": CSS}},
  {"type": "code", "title": "Your turn: paths for every file",
   "html": "<p>Finish the home page of a space club. Use the right path for each file:</p><ul><li>Link the page to <strong>styles.css</strong>.</li><li>Show <strong>rocket.png</strong> from the <strong>images</strong> folder, with alt text.</li><li>Link to <strong>about.html</strong>.</li><li>Link to NASA, <strong>https://www.nasa.gov</strong>.</li></ul>",
   "starter": site("Space Club", ["<h1>Space Club</h1>", "<!-- Add the picture and the two links here -->"], css=False, head=["<!-- Link the stylesheet here -->"]),
   "files": {"about.html": ABOUT2, "styles.css": CSS},
   "hint": "<link rel=\"stylesheet\" href=\"styles.css\"> in the head. <img src=\"images/rocket.png\" alt=\"A rocket\">, <a href=\"about.html\">About</a> and <a href=\"https://www.nasa.gov\">NASA</a> in the body.",
   "checks": [link_to(),
              cnt("img[src=\"images/rocket.png\"][alt]", "The picture uses images/rocket.png, with alt text", "Add <code>&lt;img src=\"images/rocket.png\" alt=\"A rocket\"&gt;</code>."),
              cnt("a[href=\"about.html\"]", "There is a link to about.html", "Add <code>&lt;a href=\"about.html\"&gt;About&lt;/a&gt;</code>."),
              cnt("a[href^=\"https://www.nasa.gov\"]", "There is a link to https://www.nasa.gov", "Add a link with <code>href=\"https://www.nasa.gov\"</code>."), VALID],
   "solution": site("Space Club", ["<h1>Space Club</h1>", "<img src=\"images/rocket.png\" alt=\"A rocket\" width=\"150\">", "<p><a href=\"about.html\">About</a></p>", "<p><a href=\"https://www.nasa.gov\">NASA</a></p>"]),
   "solution_files": {"about.html": ABOUT2, "styles.css": CSS}},
 ]})

# ---------- Lesson 4: links between your pages ----------
MENU_CSS = CSS + ["nav {", "  display: flex;", "  gap: 16px;", "  background: navy;", "  padding: 10px;", "}", "nav a {", "  color: white;", "}"]
def menu_page(title, nav=None, text="Welcome!"):
    return site(title, (nav if nav is not None else NAV3) + ["<h1>" + title + "</h1>", "<p>" + text + "</p>"])
lessons.append({"id": "links-between-pages", "title": "Links Between Your Pages",
 "summary": "Join the pages of your website with internal links, and put the same navigation menu on every page.",
 "steps": [
  {"type": "learn", "title": "The same menu everywhere",
   "html": "<p>An <strong>internal link</strong> goes to another page of your own website. It uses a relative path, such as <code>about.html</code>, not a full web address.</p><!--term-->"
           "<p>Visitors should be able to reach every page from every page. So websites put a <strong>navigation menu</strong> at the top of every page, with the same links in the same order. You built menus with <code>nav</code> and flexbox in Section 7. Look at the picture.</p><!--term-->",
   "terms": [T["internal link"], T["navigation menu"]],
   "image": img("html2-site-menu", ALT["menu"]),
   "code": menu_page("Home"), "files": {"about.html": menu_page("About us", text="We meet on Mondays."), "contact.html": menu_page("Contact", text="Email us any time."), "styles.css": MENU_CSS},
   "after": "<ul><li>Try it. Press Run and click the links in the menu. Every page has the same menu, so you can always move on.</li><li>The menu's look comes from <strong>styles.css</strong>, so it matches on every page.</li><li>Copy the same <code>nav</code> into each page. In Section 11 you will see why it pays to keep them exactly the same.</li></ul>",
   "cheat": [{"code": "<nav>\n  <a href=\"index.html\">Home</a>\n  <a href=\"about.html\">About</a>\n</nav>", "say": "A menu of internal links. Put the same one on every page."}]},
  {"type": "quiz", "ask": "Why should every page have the same menu?",
   "options": ["So visitors can always reach the other pages", "Because a page with no menu will not load", "So the stylesheet loads faster", "Because search engines need exactly two menus"], "answer": 0,
   "explain": "With the same menu everywhere, visitors never get stuck on a page with no way out."},
  {"type": "quiz", "ask": "True or false? <code>&lt;a href=\"about.html\"&gt;</code> uses a relative path.",
   "options": ["True", "False"], "answer": 0,
   "explain": "about.html starts from the page's own folder, so it is relative. It keeps working when the website moves."},
  {"type": "quiz", "predict": True, "ask": "Run it, click <strong>About</strong>, then try to get back to Home without the file tabs. Predict what happens. Choose your answer, then run it to check.",
   "code": site("Home", NAV + ["<h1>Home</h1>"]), "files": {"about.html": site("About us", ["<h1>About us</h1>", "<p>We meet on Mondays.</p>"]), "styles.css": MENU_CSS},
   "options": ["You are stuck, because about.html has no menu", "The menu follows you to about.html", "about.html opens in a new tab", "The page goes back on its own"], "answer": 0,
   "explain": "The menu is only on index.html. Each page needs its own copy of the menu.",
   "remember": REM[4]},
  {"type": "fill", "ask": "Complete the menu so it links to the home page and the about page.",
   "code": L("<[[nav]]>", "  <a href=\"[[index.html]]\">Home</a>", "  <a href=\"[[about.html]]\">About</a>", "</nav>"),
   "extra": ["menu", "About.html", "home.html"],
   "explain": "nav holds the menu. The links use the exact file names, index.html and about.html."},
  {"type": "code", "title": "Spot the bug: the Home link is broken",
   "html": "<p>Press Run, click <strong>About</strong>, then click <strong>Home</strong>. Nothing happens. Press <strong>Check your code</strong>, then fix the menu on <strong>about.html</strong>.</p>",
   "starter": menu_page("Home", NAV), "files": {"about.html": menu_page("About us", ["<nav>", "  <a href=\"home.html\">Home</a>", "  <a href=\"about.html\">About</a>", "</nav>"], "We meet on Mondays."), "styles.css": MENU_CSS},
   "hint": "The home page is called index.html, not home.html. Click the about.html tab and change the Home link.",
   "checks": [on("about.html", cnt("nav a[href=\"index.html\"]", "The menu on about.html links to index.html", "In about.html, change <code>home.html</code> to <code>index.html</code>.")), VALID],
   "solution": menu_page("Home", NAV), "solution_files": {"about.html": menu_page("About us", NAV, "We meet on Mondays."), "styles.css": MENU_CSS}},
  {"type": "code", "title": "Your turn: a menu on every page",
   "html": "<p>This website has three pages, but no menu. Add the same <strong>nav</strong> menu to the top of the body on <strong>all three pages</strong>, with links to index.html, about.html and contact.html. The stylesheet already styles the menu.</p>",
   "starter": menu_page("Home", []), "files": {"about.html": menu_page("About us", [], "We meet on Mondays."), "contact.html": menu_page("Contact", [], "Email us any time."), "styles.css": MENU_CSS},
   "hint": "Write the menu once, copy it, then paste it into the body of each page: <nav> <a href=\"index.html\">Home</a> <a href=\"about.html\">About</a> <a href=\"contact.html\">Contact</a> </nav>",
   "checks": [cnt("nav a[href]", "index.html has a menu with three links", "Add a <code>nav</code> with three links to index.html.", min=3),
              on("about.html", cnt("nav a[href]", "about.html has a menu with three links", "Add the same <code>nav</code> to about.html.", min=3)),
              on("contact.html", cnt("nav a[href]", "contact.html has a menu with three links", "Add the same <code>nav</code> to contact.html.", min=3)),
              cnt("nav a[href=\"contact.html\"]", "The menu links to contact.html", "Add <code>&lt;a href=\"contact.html\"&gt;Contact&lt;/a&gt;</code> to the menu."), VALID],
   "solution": menu_page("Home"), "solution_files": {"about.html": menu_page("About us", text="We meet on Mondays."), "contact.html": menu_page("Contact", text="Email us any time."), "styles.css": MENU_CSS}},
 ]})

# ---------- Lesson 5: the cascade ----------
CASCADE_CSS = ["p {", "  color: blue;", "}"]
lessons.append({"id": "which-style-wins", "title": "Which Style Wins: the Cascade",
 "summary": "Mix a stylesheet, a style block and an inline style, and find out which one wins when they clash.",
 "steps": [
  {"type": "learn", "title": "Three places for styles",
   "html": "<p>A page can get its styles from three places: the stylesheet, a <code>style</code> block, and a <code>style</code> attribute. When they clash, the <strong>cascade</strong> decides which one wins.</p><!--term-->"
           "<p>An <strong>internal style</strong> is a <code>style</code> block in the head. It styles only its own page. When it comes after the link tag, its rules come later, and the later rule wins.</p><!--term-->"
           "<p>An <strong>inline style</strong> is a <code>style</code> attribute on one tag. It is the closest to the tag, so it beats the other two. Look at the picture.</p><!--term-->",
   "terms": [T["cascade"], T["internal style"], T["inline style"]],
   "image": img("html2-site-cascade", ALT["cascade"]),
   "code": site("Cascade", ["<p>Stylesheet, then a style block</p>", "<p style=\"color: red;\">An inline style</p>"], head=["<style>", "  p {", "    color: green;", "  }", "</style>"]),
   "files": {"styles.css": CASCADE_CSS},
   "after": "<ul><li>Try it. styles.css says blue, the style block says green, and the second paragraph has an inline style that says red.</li><li>The first paragraph is green: the style block comes after the link, so it wins.</li><li>The second paragraph is red: the inline style beats both.</li><li>From Section 3: a rule with an id or a class still beats a rule with just a tag name, wherever it is.</li></ul>",
   "cheat": [{"code": "<link rel=\"stylesheet\" href=\"styles.css\">\n<style> p { color: green; } </style>", "say": "The style block comes later, so it wins over the stylesheet."}, {"code": "<p style=\"color: red;\">", "say": "An inline style beats both."}]},
  {"type": "quiz", "ask": "Which style wins: a rule in styles.css, a rule in a style block, or a style attribute on the tag?",
   "options": ["The style attribute on the tag", "The rule in styles.css", "The rule in the style block", "None of them: the text stays black"], "answer": 0,
   "explain": "An inline style is closest to the tag, so it beats the stylesheet and the style block."},
  {"type": "quiz", "ask": "True or false? A style block is the best place for rules that every page needs.",
   "options": ["True", "False"], "answer": 1,
   "explain": "A style block only styles its own page. Rules for every page belong in the stylesheet."},
  {"type": "quiz", "predict": True, "ask": "Here the style block comes <strong>before</strong> the link tag. Predict the heading's colour. Choose your answer, then run it to check.",
   "code": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Order</title>", "    <style>", "      h1 {", "        color: orange;", "      }", "    </style>", "    <link rel=\"stylesheet\" href=\"styles.css\">", "  </head>", "  <body>", "    <h1>Which colour?</h1>", "  </body>", "</html>"],
   "files": {"styles.css": ["h1 {", "  color: blue;", "}"]},
   "options": ["Blue, because the stylesheet comes last", "Orange, because style blocks always win", "Black", "Half orange and half blue"], "answer": 0,
   "explain": "Both rules use the selector h1, so the one that comes last wins. Here that is the stylesheet.",
   "remember": REM[5]},
  {"type": "fill", "ask": "Complete the head so the page's own rule beats the stylesheet.",
   "code": L("<[[link]] rel=\"stylesheet\" href=\"styles.css\">", "<[[style]]>", "  h1 { color: purple; }", "</style>"),
   "extra": ["script", "css", "div"],
   "explain": "The link tag comes first and the style block second. The later rule wins, so the heading is purple."},
  {"type": "code", "title": "Spot the bug: the heading is not purple",
   "html": "<p>On this one page, the heading should be purple. The rule is there, but the heading is navy. Do not use a style attribute. Move one thing in the head so the page's own rule wins.</p>",
   "starter": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Purple page</title>", "    <style>", "      h1 {", "        color: purple;", "      }", "    </style>", "    <link rel=\"stylesheet\" href=\"styles.css\">", "  </head>", "  <body>", "    <h1>Our club</h1>", "  </body>", "</html>"],
   "files": {"styles.css": CSS},
   "hint": "Move the link tag up, above the style block, so the style block comes last.",
   "checks": [NO_STYLE_ATTR, shows("h1", "color", "purple", "The heading is purple", "Put the <code>style</code> block after the link tag."), VALID],
   "solution": site("Purple page", ["<h1>Our club</h1>"], head=["<style>", "  h1 {", "    color: purple;", "  }", "</style>"]),
   "solution_files": {"styles.css": CSS}},
  {"type": "code", "title": "Your turn: one page, its own look",
   "html": "<p>The stylesheet makes every heading navy. Do not change styles.css. On this page only:</p><ul><li>Use a <strong>style block</strong> to make the <code>h1</code> dark green (<code>darkgreen</code>).</li><li>Give the warning paragraph an <strong>inline style</strong> that makes it red.</li></ul>",
   "starter": site("Trip page", ["<h1>School trip</h1>", "<p>We leave at 8 o'clock.</p>", "<p>Warning: bring a coat!</p>"], head=["<!-- Add a style block here -->"]),
   "files": {"styles.css": CSS},
   "hint": "After the link tag: <style> h1 { color: darkgreen; } </style>. On the warning: <p style=\"color: red;\">",
   "checks": [shows("h1", "color", "darkgreen", "The heading is dark green", "Add a style block after the link tag with <code>h1 { color: darkgreen; }</code>."),
              css_in("h1", "color", "navy", label="styles.css still makes headings navy", fail="Do not change styles.css: put <code>h1 { color: navy; }</code> back."),
              cnt("p[style]", "One paragraph has an inline style", "Add <code>style=\"color: red;\"</code> to the warning paragraph."),
              shows("p[style]", "color", "red", "The warning is red", "Make the inline style say <code>color: red;</code>."), VALID],
   "solution": site("Trip page", ["<h1>School trip</h1>", "<p>We leave at 8 o'clock.</p>", "<p style=\"color: red;\">Warning: bring a coat!</p>"], head=["<style>", "  h1 {", "    color: darkgreen;", "  }", "</style>"]),
   "solution_files": {"styles.css": CSS}},
 ]})

# ---------- Lesson 6: email links ----------
lessons.append({"id": "email-links", "title": "Email Links",
 "summary": "Make links that open the visitor's email app with mailto:, and fill in the subject line for them.",
 "steps": [
  {"type": "learn", "title": "A link that starts an email",
   "html": "<p>A link that starts with <strong>mailto:</strong> does not open a page. It opens the visitor's email app, with a new email already addressed to you.</p><!--term-->"
           "<p>Add <code>?subject=</code> after the address to fill in the <strong>subject</strong> line too. An address cannot hold spaces, so write <code>%20</code> for each space. Look at the picture.</p><!--term-->",
   "terms": [T["mailto:"], T["subject"]],
   "image": img("html2-site-mailto", ALT["mailto"]),
   "code": site("Contact", ["<h1>Contact us</h1>", "<p><a href=\"mailto:club@school.com\">Email the club</a></p>", "<p><a href=\"mailto:club@school.com?subject=Join%20the%20club\">Ask to join</a></p>"]),
   "files": {"styles.css": CSS},
   "after": "<ul><li>Try it. Press Run and click a link. In this editor, a note says what would happen. On a real website, the email app opens.</li><li><code>club@school.com</code> is a made-up address for practice.</li><li>A real website often shows the address as text too, for visitors who have no email app.</li></ul>",
   "cheat": [{"code": "<a href=\"mailto:club@school.com\">Email us</a>", "say": "Opens a new email to that address."}, {"code": "mailto:club@school.com?subject=Hi%20there", "say": "Fills in the subject. %20 is a space."}]},
  {"type": "quiz", "ask": "What does a <code>mailto:</code> link open?",
   "options": ["The visitor's email app, with a new email", "A page called mailto.html", "A form on your website", "The visitor's inbox, showing old emails"], "answer": 0,
   "explain": "mailto: starts a new email to the address in the link."},
  {"type": "quiz", "ask": "True or false? In a mailto: link, <code>%20</code> stands for a space.",
   "options": ["True", "False"], "answer": 0,
   "explain": "Addresses cannot hold spaces, so a space is written as %20."},
  {"type": "quiz", "predict": True, "ask": "Predict what the subject line will say. Choose your answer, then run it and click the link to check.",
   "code": ["<a href=\"mailto:art@school.com?subject=Art%20club%20news\">Email the art club</a>"],
   "options": ["Art club news", "Art%20club%20news", "art@school.com", "The subject is empty"], "answer": 0,
   "explain": "Each %20 becomes a space, so the subject line says Art club news."},
  {"type": "quiz", "ask": "Which link is written correctly?",
   "options": ["<code>href=\"mailto:club@school.com\"</code>", "<code>href=\"club@school.com\"</code>", "<code>href=\"email:club@school.com\"</code>", "<code>href=\"mailto//club@school.com\"</code>"], "answer": 0,
   "explain": "The link starts with mailto and a colon, then the address. Without mailto:, the browser looks for a file with that name.",
   "remember": REM[6]},
  {"type": "fill", "ask": "Complete the link so it emails the art club with the subject Art club.",
   "code": L("<a href=\"[[mailto]]:art@school.com?[[subject]]=Art[[%20]]club\">Email us</a>"),
   "extra": ["email", "title", "_"],
   "explain": "mailto: starts the email, ?subject= fills in the subject, and %20 is the space between Art and club."},
  {"type": "code", "title": "Spot the bug: the email link does not work",
   "html": "<p>This link should start a new email to the art club, but it does not. Fix it.</p>",
   "starter": site("Art club", ["<h1>Art club</h1>", "<p><a href=\"art@school.com\">Email the art club</a></p>"]),
   "files": {"styles.css": CSS},
   "hint": "An email link starts with mailto: before the address.",
   "checks": [attr_("a", "href", "The link starts a new email to art@school.com", "Write <code>href=\"mailto:art@school.com\"</code>.", value="mailto:art@school.com"), VALID],
   "solution": site("Art club", ["<h1>Art club</h1>", "<p><a href=\"mailto:art@school.com\">Email the art club</a></p>"]),
   "solution_files": {"styles.css": CSS}},
  {"type": "code", "title": "Your turn: a contact page",
   "html": "<p>Finish the contact page of the chess club:</p><ul><li>An email link to <strong>chess@school.com</strong> with the words <em>Email the chess club</em>.</li><li>A second email link to the same address that fills in the subject <strong>Join the club</strong>.</li></ul><p>Remember: no spaces in the address. Use <code>%20</code>.</p>",
   "starter": site("Contact", ["<h1>Contact the chess club</h1>", "<!-- Add the two email links here -->"]),
   "files": {"styles.css": CSS},
   "hint": "<a href=\"mailto:chess@school.com\">Email the chess club</a> and <a href=\"mailto:chess@school.com?subject=Join%20the%20club\">Ask to join</a>",
   "checks": [cnt("a[href^=\"mailto:chess@school.com\"]", "There are two email links to chess@school.com", "Add two links that start with <code>mailto:chess@school.com</code>.", min=2),
              attr_("a", "href", "One link fills in the subject Join the club", "Add <code>?subject=Join%20the%20club</code> to the second link.", value="mailto:chess@school.com?subject=Join%20the%20club"),
              lacks("href\\s*=\\s*\"mailto:[^\"]*\\s", "No email link has a space in it", "Replace each space in an email link with <code>%20</code>."), VALID],
   "solution": site("Contact", ["<h1>Contact the chess club</h1>", "<p><a href=\"mailto:chess@school.com\">Email the chess club</a></p>", "<p><a href=\"mailto:chess@school.com?subject=Join%20the%20club\">Ask to join</a></p>"]),
   "solution_files": {"styles.css": CSS}},
 ]})

# ---------- Lesson 7: where a link opens ----------
lessons.append({"id": "where-links-open", "title": "Where a Link Opens",
 "summary": "Choose where a link opens with target: the same tab, a new tab, or a named window, and set it for every link with base.",
 "steps": [
  {"type": "learn", "title": "Same tab or new tab?",
   "html": "<p>The <strong>target</strong> attribute says where a link opens.</p><!--term-->"
           "<p>There are two special values, <strong>_blank and _self</strong>. <code>_blank</code> opens a new tab or window, and your page stays open behind it. <code>_self</code> opens in the same tab. That is the default, so a link with no target does the same.</p><!--term-->"
           "<p>Any other word makes a <strong>named window</strong>. The first link with <code>target=\"pics\"</code> opens a new window called pics. Every later link with the same name opens in that window again, instead of making more tabs. Look at the picture.</p><!--term-->",
   "terms": [T["target"], T["_blank and _self"], T["named window"]],
   "image": img("html2-site-targets", ALT["targets"]),
   "code": site("Links", ["<p><a href=\"about.html\" target=\"_self\">About us (same tab)</a></p>", "<p><a href=\"https://www.nasa.gov\" target=\"_blank\">NASA (new tab)</a></p>",
                          "<p><a href=\"https://www.esa.int\" target=\"pics\">ESA</a> and <a href=\"https://www.jaxa.jp\" target=\"pics\">JAXA</a> (one window called pics)</p>"]),
   "files": {"about.html": ABOUT2, "styles.css": CSS},
   "after": "<ul><li>Try it. Click each link. In this editor, a note says where the link would open. About us opens in the preview, because it is your own page.</li><li>Use <code>_blank</code> for other websites, so visitors do not lose your page.</li><li>Do not open your own pages in new tabs. Visitors end up with lots of tabs.</li></ul>",
   "cheat": [{"code": "target=\"_blank\"", "say": "Opens a new tab."}, {"code": "target=\"_self\"", "say": "Opens in the same tab (the default)."}, {"code": "target=\"pics\"", "say": "Opens a window called pics, and uses it again."}]},
  {"type": "learn", "title": "One target for every link",
   "html": "<p>Writing a target on every link takes a long time. A <strong>base target</strong> sets it for every link at once. Put <code>&lt;base target=\"_blank\"&gt;</code> in the head, and every link opens a new tab.</p><!--term-->"
           "<p>A link can still have its own target. Its own target wins over the base.</p>",
   "terms": [T["base target"]],
   "code": site("Space links", ["<p><a href=\"https://www.nasa.gov\">NASA</a></p>", "<p><a href=\"https://www.esa.int\">ESA</a></p>", "<p><a href=\"about.html\" target=\"_self\">About us</a></p>"], head=["<base target=\"_blank\">"]),
   "files": {"about.html": ABOUT2, "styles.css": CSS},
   "after": "<ul><li>Try it. NASA and ESA have no target of their own, so they use the base: a new tab.</li><li>About us has <code>target=\"_self\"</code>, which beats the base.</li><li>A page has only one <code>base</code> tag, and it goes in the head.</li></ul>",
   "cheat": [{"code": "<base target=\"_blank\">", "say": "In the head: every link opens a new tab."}]},
  {"type": "quiz", "ask": "Which target opens a link in a new tab?",
   "options": ["_blank", "_self", "new", "blank"], "answer": 0,
   "explain": "_blank, with the underscore, opens a new tab. Without the underscore, blank is just a window name."},
  {"type": "quiz", "ask": "Two links both have <code>target=\"maps\"</code>. You click the first, then the second. What happens?",
   "options": ["The second page opens in the same maps window", "Two new tabs open", "The second link does nothing", "Both pages open in your own tab"], "answer": 0,
   "explain": "The first click makes a window called maps. The second link uses that window again."},
  {"type": "quiz", "predict": True, "ask": "The head has <code>&lt;base target=\"_blank\"&gt;</code>. Predict where <strong>Club news</strong> opens. Choose your answer, then run it and click the link to check.",
   "code": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Links</title>", "    <base target=\"_blank\">", "  </head>", "  <body>", "    <a href=\"https://www.bbc.co.uk/news\" target=\"_self\">Club news</a>", "  </body>", "</html>"],
   "options": ["In the same tab, because the link's own target wins", "In a new tab, because of the base", "In a window called _self", "Nowhere: the two targets cancel out"], "answer": 0,
   "explain": "The base sets the target only for links that have none. This link has its own target, _self, so it opens in the same tab.",
   "remember": REM[7]},
  {"type": "fill", "ask": "Complete the code: every link opens a new tab, except the Home link.",
   "code": L("<head>", "  <[[base]] target=\"[[_blank]]\">", "</head>", "<a href=\"index.html\" [[target]]=\"[[_self]]\">Home</a>"),
   "extra": ["link", "blank", "self", "href"],
   "explain": "base sets _blank for every link. The Home link's own target, _self, wins."},
  {"type": "code", "title": "Spot the bug: no new tab",
   "html": "<p>The NASA link should open a new tab, but it does not. Press <strong>Check your code</strong> and fix the target.</p>",
   "starter": site("Space", ["<h1>Space links</h1>", "<p><a href=\"https://www.nasa.gov\" target=\"blank\">NASA</a></p>"]),
   "files": {"styles.css": CSS},
   "hint": "The special value has an underscore at the start: _blank.",
   "checks": [attr_("a", "target", "The NASA link opens a new tab", "Write <code>target=\"_blank\"</code>, with the underscore.", value="_blank"), VALID],
   "solution": site("Space", ["<h1>Space links</h1>", "<p><a href=\"https://www.nasa.gov\" target=\"_blank\">NASA</a></p>"]),
   "solution_files": {"styles.css": CSS}},
  {"type": "code", "title": "Your turn: a page of game links",
   "html": "<p>Finish this page of links:</p><ul><li>Add a <strong>base</strong> tag to the head, so every link opens a new tab.</li><li>Make the <strong>Home</strong> link open in the same tab.</li><li>Make the two <strong>game</strong> links share one window called <code>games</code>.</li></ul>",
   "starter": site("Game links", ["<p><a href=\"index.html\">Home</a></p>", "<p><a href=\"https://www.bbc.co.uk\">BBC</a></p>",
                                  "<p><a href=\"https://scratch.mit.edu\">Game 1</a></p>", "<p><a href=\"https://www.codecademy.com\">Game 2</a></p>"], head=["<!-- Add the base tag here -->"]),
   "files": {"styles.css": CSS},
   "hint": "<base target=\"_blank\"> in the head. Home: target=\"_self\". Game 1 and Game 2: target=\"games\".",
   "checks": [attr_("head base", "target", "The base tag makes links open a new tab", "Add <code>&lt;base target=\"_blank\"&gt;</code> to the head.", value="_blank"),
              cnt("a[href=\"index.html\"][target=\"_self\"]", "The Home link opens in the same tab", "Add <code>target=\"_self\"</code> to the Home link."),
              cnt("a[target=\"games\"]", "Two links share the window games", "Add <code>target=\"games\"</code> to both game links.", min=2), VALID],
   "solution": site("Game links", ["<p><a href=\"index.html\" target=\"_self\">Home</a></p>", "<p><a href=\"https://www.bbc.co.uk\">BBC</a></p>",
                                   "<p><a href=\"https://scratch.mit.edu\" target=\"games\">Game 1</a></p>", "<p><a href=\"https://www.codecademy.com\" target=\"games\">Game 2</a></p>"], head=["<base target=\"_blank\">"]),
   "solution_files": {"styles.css": CSS}},
 ]})

# ---------- Lesson 8: quiz and project ----------
P_HOME0 = site("Chess Club", ["<h1>Chess Club</h1>", "<p>Welcome to the school chess club.</p>"], css=False, head=["<!-- Link the stylesheet here -->"])
P_ABOUT0 = site("About the club", ["<h1>About the club</h1>", "<p>We meet every Monday after school.</p>"], css=False, head=["<!-- Link the stylesheet here -->"])
P_CSS = ["body {", "  font-family: Arial, sans-serif;", "  margin: 0;", "}", "nav {", "  display: flex;", "  gap: 20px;", "  background: #1e3a8a;", "  padding: 12px;", "}", "nav a {", "  color: white;", "}", "h1, p {", "  margin: 12px;", "}"]
P_NAV = ["<nav>", "  <a href=\"index.html\">Home</a>", "  <a href=\"about.html\">About</a>", "</nav>"]
P_HOME = site("Chess Club", P_NAV + ["<h1>Chess Club</h1>", "<p>Welcome to the school chess club.</p>", "<img src=\"images/robot.png\" alt=\"Our club robot, who plays chess\" width=\"150\">"])
P_ABOUT = site("About the club", P_NAV + ["<h1>About the club</h1>", "<p>We meet every Monday after school.</p>",
                                          "<p><a href=\"mailto:chess@school.com?subject=Join%20the%20club\">Email us to join</a></p>",
                                          "<p><a href=\"https://lichess.org\" target=\"_blank\">Play chess online</a></p>"])
lessons.append({"id": "section-9-quiz-and-project", "title": "Section 9 Quiz and Project",
 "summary": "Check what you know about websites with several files, then build a two-page club website that shares one stylesheet.",
 "steps": [
  {"type": "learn", "title": "Section 9 review",
   "html": "<p>Time to check what you have learned in Section 9.</p><ol><li>Answer six quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: a two-page club website.</li></ol><p>Look at the picture to remember how a website is put together.</p>",
   "image": img("html2-site-folder", ALT["folder"]),
   "remember": REM[8]},
  {"type": "quiz", "ask": "What is the home page of a website usually called?",
   "options": ["index.html", "home.css", "main.htm", "start.html"], "answer": 0,
   "explain": "A web server opens index.html first, so it is the home page."},
  {"type": "quiz", "ask": "True or false? One stylesheet can style every page of a website.",
   "options": ["True", "False"], "answer": 0,
   "explain": "Each page links to the same styles.css, so the same rules style them all."},
  {"type": "quiz", "ask": "Which path will still work after the website is put online?",
   "options": ["images/logo.png", "C:\\Users\\Ana\\logo.png", "file:///C:/site/logo.png", "/Users/ana/Desktop/logo.png"], "answer": 0,
   "explain": "images/logo.png is relative, so it works wherever the website folder is."},
  {"type": "quiz", "predict": True, "ask": "Predict the colour of the paragraph. Choose your answer, then run it to check.",
   "code": site("Colours", ["<p style=\"color: orange;\">Which colour am I?</p>"], head=["<style>", "  p {", "    color: green;", "  }", "</style>"]),
   "files": {"styles.css": ["p {", "  color: blue;", "}"]},
   "options": ["Orange", "Green", "Blue", "Black"], "answer": 0,
   "explain": "The inline style is on the tag itself, so it beats the style block and the stylesheet."},
  {"type": "quiz", "ask": "Which link starts a new email to the club?",
   "options": ["<code>&lt;a href=\"mailto:club@school.com\"&gt;</code>", "<code>&lt;a href=\"club@school.com\"&gt;</code>", "<code>&lt;a mail=\"club@school.com\"&gt;</code>", "<code>&lt;a href=\"email.html\"&gt;</code>"], "answer": 0,
   "explain": "An email link starts with mailto: and then the address."},
  {"type": "quiz", "ask": "Which tag in the head makes every link on the page open a new tab?",
   "options": ["<code>&lt;base target=\"_blank\"&gt;</code>", "<code>&lt;link target=\"_blank\"&gt;</code>", "<code>&lt;meta target=\"new\"&gt;</code>", "<code>&lt;a target=\"all\"&gt;</code>"], "answer": 0,
   "explain": "base sets the target for every link that has no target of its own."},
  {"type": "fill", "ask": "Complete the head of a page that uses the website's stylesheet.",
   "code": L("<head>", "  <title>About us</title>", "  <[[link]] rel=\"[[stylesheet]]\" href=\"[[styles.css]]\">", "</head>"),
   "extra": ["style", "css", "C:\\styles.css"],
   "explain": "The link tag joins the page to styles.css. rel=\"stylesheet\" says what the file is, and the relative path says where it is."},
  {"type": "fill", "ask": "Complete the links: one to another page of the website, one email link, and one that opens a new tab.",
   "code": L("<a href=\"[[about.html]]\">About</a>", "<a href=\"[[mailto]]:club@school.com\">Email us</a>", "<a href=\"https://www.nasa.gov\" target=\"[[_blank]]\">NASA</a>"),
   "extra": ["About Us.html", "email", "_self"],
   "explain": "about.html is a relative path, mailto: starts an email, and _blank opens a new tab."},
  {"type": "code", "title": "Project: two-page club website", "project": True,
   "html": "<p>Build a small <strong>chess club website</strong> with two pages, <strong>index.html</strong> and <strong>about.html</strong>, and one stylesheet, <strong>styles.css</strong>. Use the file tabs. Your website needs:</p>"
           "<ul><li>Both pages linked to <strong>styles.css</strong>, with a relative path.</li><li>The same <strong>nav</strong> menu at the top of both pages, linking to index.html and about.html.</li>"
           "<li>In <strong>styles.css</strong>: a font for the <code>body</code>, and a <code>nav</code> rule that gives the menu a background colour.</li>"
           "<li>On the home page: the picture <strong>robot.png</strong> from the <strong>images</strong> folder, with alt text.</li>"
           "<li>On the about page: an <strong>email link</strong> to chess@school.com with a subject, and a link to another website that opens in a <strong>new tab</strong>.</li></ul>",
   "starter": P_HOME0, "files": {"about.html": P_ABOUT0, "styles.css": ["/* Write the rules for the whole website here */"]},
   "hint": "Head of each page: <link rel=\"stylesheet\" href=\"styles.css\">. Top of each body: <nav> <a href=\"index.html\">Home</a> <a href=\"about.html\">About</a> </nav>. styles.css: body { font-family: Arial, sans-serif; } nav { background: navy; }",
   "checks": [link_to(), link_to("about.html"),
              cnt("nav a[href=\"about.html\"]", "index.html has a menu that links to about.html", "Add a <code>nav</code> menu to index.html with a link to about.html."),
              on("about.html", cnt("nav a[href=\"index.html\"]", "about.html has a menu that links to index.html", "Add the same <code>nav</code> menu to about.html.")),
              css_in("body", "font-family", label="styles.css sets a font for the body"),
              css_in("nav", "background", label="styles.css gives the nav a background"),
              cnt("img[src=\"images/robot.png\"][alt]", "The home page shows images/robot.png with alt text", "Add <code>&lt;img src=\"images/robot.png\" alt=\"...\"&gt;</code> to index.html."),
              on("about.html", cnt("a[href^=\"mailto:chess@school.com?subject=\"]", "about.html has an email link with a subject", "Add <code>&lt;a href=\"mailto:chess@school.com?subject=Join%20the%20club\"&gt;</code> to about.html.")),
              on("about.html", cnt("a[href^=\"https://\"][target=\"_blank\"]", "about.html has a link to another website that opens a new tab", "Add a link to another website with <code>target=\"_blank\"</code> to about.html.")),
              VALID],
   "solution": P_HOME, "solution_files": {"about.html": P_ABOUT, "styles.css": P_CSS}},
 ]})

for l in lessons:
    for s in l["steps"]:
        for c in s.get("checks", []):
            if c.get("text") == "":
                del c["text"]

if __name__ == "__main__":
    json.dump({"lessons": lessons}, open(C2 / "section-9.json", "w"), indent=1, ensure_ascii=False)
    open(C2 / "section-9.json", "a").write("\n")
    print("lessons", len(lessons))
