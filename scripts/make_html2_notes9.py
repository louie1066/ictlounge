"""Builds content/html-course-2/notes-9.json (Section 9 notes; key word cards and alt text come from make_html2_section9.py).
Run: python3 scripts/make_html2_notes9.py
Examples and practice tasks with "files" open in the editor with file tabs."""
import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from make_html2_section9 import T, ALT, C2, site, CSS, NAV   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], "say": T[n]["say"]} for n in names]


def im(key):
    return {"src": f"html-course-2/html2-site-{key}.svg", "alt": ALT[key]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


ABOUT = site("About us", ["<h1>About us</h1>", "<p>We meet on Mondays.</p>", "<a href=\"index.html\">Home</a>"])
NAV_CSS = CSS + ["nav {", "  display: flex;", "  gap: 16px;", "  background: navy;", "  padding: 10px;", "}", "nav a {", "  color: white;", "}"]

concepts = [
 {"id": "files-folders-paths", "lesson": "files-and-folders", "title": "Files, folders and paths",
  "intro": "<p>A <strong>website</strong> is a folder of files: pages, a stylesheet and pictures. The home page is always <strong>index.html</strong>. Every <code>src</code> and <code>href</code> holds a <strong>path</strong> to a file. A <strong>relative path</strong>, such as <code>images/robot.png</code>, starts from the page's own folder, so it works on any computer. An <strong>absolute path</strong>, such as <code>C:\\Users\\Sam\\robot.png</code>, only works on one computer. <strong>../</strong> goes up one folder.</p>",
  "terms": terms("website", "file name", "folder", "index.html", "relative path", "absolute path", "../"),
  "steps": ["Make one folder for the whole website.",
            "Save the home page in it as <code>index.html</code>.",
            "Make a folder called <code>images</code> inside it for the pictures.",
            "Name every file in small letters with no spaces.",
            "Write paths from the page's own folder: <code>about.html</code>, <code>images/robot.png</code>.",
            "Press Check your code. It warns you about absolute paths and file names that do not match."],
  "images": [im("folder"), im("paths")],
  "example": {"title": "a home page with a picture and a link", "intro": "<p>Click <strong>Try it</strong>. Click the file tabs, then press Run and click <strong>About us</strong>.</p>",
              "code": site("Robot Club", ["<h1>Robot Club</h1>", "<img src=\"images/robot.png\" alt=\"A small robot\" width=\"150\">", "<p><a href=\"about.html\">About us</a></p>"]),
              "files": {"about.html": ABOUT, "styles.css": CSS},
              "explain": ["images/robot.png is in the images folder.", "about.html is in the same folder as index.html.", "Both paths are relative, so the website can move."]},
  "mistakes": [
    {"wrong": "<img src=\"C:\\Users\\Sam\\robot.png\">", "why": "This path is only on Sam's computer. The picture breaks online.", "right": "<img src=\"images/robot.png\">"},
    {"wrong": "<a href=\"About Us.html\">About</a>", "why": "The file is called about.html. Names must match exactly, with no spaces.", "right": "<a href=\"about.html\">About</a>"},
    {"wrong": "<img src=\"robot.png\">", "why": "The picture is in the images folder, so the path must say so.", "right": "<img src=\"images/robot.png\">"}],
  "practice": [
    {"level": "Easy", "title": "Fix the file name", "task": "<p>The link does not open the about page. Fix it so it matches the file tab.</p>",
     "starter": site("Club", ["<h1>Club</h1>", "<a href=\"About.html\">About us</a>"]), "files": {"about.html": ABOUT, "styles.css": CSS},
     "solution": site("Club", ["<h1>Club</h1>", "<a href=\"about.html\">About us</a>"]), "solution_files": {"about.html": ABOUT, "styles.css": CSS},
     "explain": pts("File names must match exactly, capital letters included.")},
    {"level": "Medium", "title": "Make the path relative", "task": "<p>Change the picture's path so it works on any computer. The picture is <code>tree.png</code> in the <code>images</code> folder.</p>",
     "starter": ["<h1>Our garden</h1>", "<img src=\"C:\\Users\\Ana\\Desktop\\site\\images\\tree.png\" alt=\"A tree\">"],
     "solution": ["<h1>Our garden</h1>", "<img src=\"images/tree.png\" alt=\"A tree\">"],
     "explain": pts("Start from the page's own folder: images/tree.png.")},
    {"level": "Challenge", "title": "Up one folder", "task": "<p>This page is saved in the folder <code>clubs/</code>. Write a link back to the home page, <code>index.html</code>, which is one folder up.</p>",
     "starter": ["<h1>Chess club</h1>", "<!-- Link back to the home page here -->"],
     "solution": ["<h1>Chess club</h1>", "<a href=\"../index.html\">Home</a>"],
     "explain": pts("../ means go up one folder.", "Then index.html is the home page in that folder.")}]},
 {"id": "external-stylesheets", "lesson": "external-stylesheets", "title": "External stylesheets",
  "intro": "<p>An <strong>external stylesheet</strong> is a file, usually <code>styles.css</code>, that holds the CSS rules for the whole website. Each page joins itself to it with a <strong>link tag</strong> in its head. A <strong>.css file</strong> holds only rules, with no <code>&lt;style&gt;</code> tags. Change one rule, and every page changes.</p>",
  "terms": terms("external stylesheet", "link tag", ".css file"),
  "steps": ["Make a file called <code>styles.css</code> in the website folder.",
            "Move your rules into it, without the <code>&lt;style&gt;</code> tags.",
            "In the head of every page, add <code>&lt;link rel=\"stylesheet\" href=\"styles.css\"&gt;</code>.",
            "Delete the old <code>style</code> blocks, so each rule lives in one place.",
            "Press Run on each page to check that it uses the new rules."],
  "images": [im("stylesheet")],
  "example": {"title": "two pages, one stylesheet", "intro": "<p>Click <strong>Try it</strong>. Change a colour in the <strong>styles.css</strong> tab, press Run, then visit both pages.</p>",
              "code": site("Robot Club", ["<h1>Robot Club</h1>", "<a href=\"about.html\">About us</a>"]), "files": {"about.html": ABOUT, "styles.css": CSS},
              "explain": ["Both pages link to styles.css.", "One change in styles.css changes both pages."]},
  "mistakes": [
    {"wrong": "<style>\nh1 { color: navy; }\n</style>", "why": "This is in styles.css. A .css file holds only rules, so the style tags break the first rule.", "right": "h1 { color: navy; }"},
    {"wrong": "<link href=\"styles.css\">", "why": "Without rel=\"stylesheet\", the browser does not know it is a stylesheet.", "right": "<link rel=\"stylesheet\" href=\"styles.css\">"},
    {"wrong": "<link rel=\"stylesheet\" href=\"style.css\">", "why": "The file is called styles.css. A wrong name means no styles at all.", "right": "<link rel=\"stylesheet\" href=\"styles.css\">"}],
  "practice": [
    {"level": "Easy", "title": "Link the stylesheet", "task": "<p>Add a link tag to the head so the page uses styles.css.</p>",
     "starter": site("Club", ["<h1>Club</h1>"], css=False, head=["<!-- Link the stylesheet here -->"]), "files": {"styles.css": CSS},
     "solution": site("Club", ["<h1>Club</h1>"]), "solution_files": {"styles.css": CSS},
     "explain": pts("The link tag goes in the head.")},
    {"level": "Medium", "title": "Clean up the .css file", "task": "<p>The heading should be orange. Fix <strong>styles.css</strong>.</p>",
     "starter": site("Club", ["<h1>Club</h1>"]), "files": {"styles.css": ["<style>", "h1 {", "  color: orange;", "}", "</style>"]},
     "solution": site("Club", ["<h1>Club</h1>"]), "solution_files": {"styles.css": ["h1 {", "  color: orange;", "}"]},
     "explain": pts("A .css file holds only rules, with no style tags.")},
    {"level": "Challenge", "title": "Move the rules out", "task": "<p>Move the rules from the style block into <strong>styles.css</strong>, delete the style block, and link the page to the stylesheet.</p>",
     "starter": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Club</title>", "    <style>", "      h1 {", "        color: teal;", "      }", "      p {", "        font-size: 20px;", "      }", "    </style>", "  </head>", "  <body>", "    <h1>Club</h1>", "    <p>Hello!</p>", "  </body>", "</html>"],
     "files": {"styles.css": ["/* Move the rules here */"]},
     "solution": site("Club", ["<h1>Club</h1>", "<p>Hello!</p>"]), "solution_files": {"styles.css": ["h1 {", "  color: teal;", "}", "p {", "  font-size: 20px;", "}"]},
     "explain": pts("The rules now live in one file that every page can use.")}]},
 {"id": "links-and-menus", "lesson": "links-between-pages", "title": "Links between your pages",
  "intro": "<p>An <strong>internal link</strong> goes to another page of your own website with a relative path, such as <code>&lt;a href=\"about.html\"&gt;</code>. Put a <strong>navigation menu</strong> with the same links at the top of every page, so visitors can always reach every page.</p>",
  "terms": terms("internal link", "navigation menu"),
  "steps": ["Write the menu once: a <code>nav</code> holding one link for each page.",
            "Use the exact file names: <code>index.html</code>, <code>about.html</code>.",
            "Copy the menu into the top of the body of every page.",
            "Style the menu in styles.css, so it looks the same everywhere.",
            "Press Run and click every link on every page."],
  "images": [im("menu")],
  "example": {"title": "a menu on two pages", "intro": "<p>Click <strong>Try it</strong>, press Run and move between the pages with the menu.</p>",
              "code": site("Home", NAV + ["<h1>Home</h1>"]), "files": {"about.html": site("About us", NAV + ["<h1>About us</h1>"]), "styles.css": NAV_CSS},
              "explain": ["Each page has its own copy of the same menu.", "styles.css styles the menu on both pages."]},
  "mistakes": [
    {"wrong": "<a href=\"home.html\">Home</a>", "why": "The home page is called index.html.", "right": "<a href=\"index.html\">Home</a>"},
    {"wrong": "<a href=\"https://www.mysite.com/about.html\">About</a>", "why": "A full address breaks while you test the website on your own computer. Use a relative path for your own pages.", "right": "<a href=\"about.html\">About</a>"},
    {"wrong": "(a menu only on index.html)", "why": "Visitors on the other pages cannot move on. Every page needs the menu.", "right": "<nav> ... </nav> on every page"}],
  "practice": [
    {"level": "Easy", "title": "Add a link home", "task": "<p>Add a link to the home page, index.html, on the about page.</p>",
     "starter": ["<h1>About us</h1>", "<!-- Link home here -->"], "solution": ["<h1>About us</h1>", "<a href=\"index.html\">Home</a>"],
     "explain": pts("index.html is the home page.")},
    {"level": "Medium", "title": "Fix the menu", "task": "<p>One link in the menu on <strong>about.html</strong> is broken. Press Check your code, then fix it.</p>",
     "starter": site("Home", NAV + ["<h1>Home</h1>"]), "files": {"about.html": site("About us", ["<nav>", "  <a href=\"Index.html\">Home</a>", "  <a href=\"about.html\">About</a>", "</nav>", "<h1>About us</h1>"]), "styles.css": NAV_CSS},
     "solution": site("Home", NAV + ["<h1>Home</h1>"]), "solution_files": {"about.html": site("About us", NAV + ["<h1>About us</h1>"]), "styles.css": NAV_CSS},
     "explain": pts("Index.html with a capital I is a different name from index.html.")},
    {"level": "Challenge", "title": "A menu for both pages", "task": "<p>Add the same menu to both pages, with links to index.html and about.html.</p>",
     "starter": site("Home", ["<h1>Home</h1>"]), "files": {"about.html": site("About us", ["<h1>About us</h1>"]), "styles.css": NAV_CSS},
     "solution": site("Home", NAV + ["<h1>Home</h1>"]), "solution_files": {"about.html": site("About us", NAV + ["<h1>About us</h1>"]), "styles.css": NAV_CSS},
     "explain": pts("Write the menu once, then copy it to the other page.")}]},
 {"id": "the-cascade", "lesson": "which-style-wins", "title": "Which style wins: the cascade",
  "intro": "<p>Styles come from three places: the stylesheet, an <strong>internal style</strong> block, and an <strong>inline style</strong> attribute. The <strong>cascade</strong> decides which wins. When two rules with the same selector clash, the last one wins, so a style block after the link tag beats the stylesheet. An inline style beats both. A rule with an id or a class still beats a plain tag rule.</p>",
  "terms": terms("cascade", "internal style", "inline style"),
  "steps": ["Put rules for the whole website in styles.css.",
            "For one page only, add a <code>style</code> block after the link tag.",
            "Use an inline style only for one tag, and only when nothing else will do.",
            "If a style does not show, ask: is another rule later, or more exact?"],
  "images": [im("cascade")],
  "example": {"title": "three colours, one winner", "intro": "<p>Click <strong>Try it</strong>. Then move the style block above the link tag and press Run again.</p>",
              "code": site("Cascade", ["<p>Stylesheet, then a style block</p>", "<p style=\"color: red;\">An inline style</p>"], head=["<style>", "  p {", "    color: green;", "  }", "</style>"]),
              "files": {"styles.css": ["p {", "  color: blue;", "}"]},
              "explain": ["The first paragraph is green: the style block comes last.", "The second is red: the inline style beats both."]},
  "mistakes": [
    {"wrong": "<style> h1 { color: purple; } </style>\n<link rel=\"stylesheet\" href=\"styles.css\">", "why": "The stylesheet comes last, so its h1 rule wins.", "right": "<link rel=\"stylesheet\" href=\"styles.css\">\n<style> h1 { color: purple; } </style>"},
    {"wrong": "<p style=\"color: red;\"> on every paragraph", "why": "Inline styles on every tag are hard to change. Use one rule in styles.css.", "right": "p { color: red; }"}],
  "practice": [
    {"level": "Easy", "title": "Predict and check", "task": "<p>Which colour will the heading be? Run it to check, then make it purple with an inline style.</p>",
     "starter": site("Test", ["<h1>Hello</h1>"]), "files": {"styles.css": ["h1 {", "  color: blue;", "}"]},
     "solution": site("Test", ["<h1 style=\"color: purple;\">Hello</h1>"]), "solution_files": {"styles.css": ["h1 {", "  color: blue;", "}"]},
     "explain": pts("The inline style beats the stylesheet.")},
    {"level": "Medium", "title": "Put them in order", "task": "<p>Make the page's own rule win by putting the link tag and the style block in the right order.</p>",
     "starter": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Order</title>", "    <style>", "      h1 {", "        color: orange;", "      }", "    </style>", "    <link rel=\"stylesheet\" href=\"styles.css\">", "  </head>", "  <body>", "    <h1>Hello</h1>", "  </body>", "</html>"],
     "files": {"styles.css": ["h1 {", "  color: blue;", "}"]},
     "solution": site("Order", ["<h1>Hello</h1>"], head=["<style>", "  h1 {", "    color: orange;", "  }", "</style>"]), "solution_files": {"styles.css": ["h1 {", "  color: blue;", "}"]},
     "explain": pts("The later rule wins, so the style block goes after the link.")},
    {"level": "Challenge", "title": "One page, one change", "task": "<p>Without changing styles.css, make the paragraphs on this page grey with a style block.</p>",
     "starter": site("Page", ["<p>One</p>", "<p>Two</p>"]), "files": {"styles.css": ["p {", "  color: black;", "}"]},
     "solution": site("Page", ["<p>One</p>", "<p>Two</p>"], head=["<style>", "  p {", "    color: grey;", "  }", "</style>"]), "solution_files": {"styles.css": ["p {", "  color: black;", "}"]},
     "explain": pts("A style block changes only its own page.")}]},
 {"id": "email-and-targets", "lesson": "email-links", "title": "Email links and where links open",
  "intro": "<p>A <strong>mailto:</strong> link opens the visitor's email app with a new email to you. <code>?subject=</code> fills in the <strong>subject</strong>, with <code>%20</code> for each space. The <strong>target</strong> attribute says where a link opens: <strong>_blank and _self</strong> mean a new tab or the same tab, and any other word makes a <strong>named window</strong> that is used again. A <strong>base target</strong> in the head sets the target for every link.</p>",
  "terms": terms("mailto:", "subject", "target", "_blank and _self", "named window", "base target"),
  "steps": ["For an email link, write <code>href=\"mailto:</code>, then the address.",
            "To fill in the subject, add <code>?subject=</code> and the words, with <code>%20</code> for spaces.",
            "For another website, add <code>target=\"_blank\"</code> so your page stays open.",
            "To set every link at once, put <code>&lt;base target=\"_blank\"&gt;</code> in the head.",
            "Give a link its own target when it must open somewhere else."],
  "images": [im("mailto"), im("targets")],
  "example": {"title": "a contact page", "intro": "<p>Click <strong>Try it</strong>, press Run and click each link. A note says what would happen on a real website.</p>",
              "code": site("Contact", ["<h1>Contact</h1>", "<p><a href=\"mailto:club@school.com?subject=Hello%20club\">Email us</a></p>", "<p><a href=\"https://www.nasa.gov\" target=\"_blank\">NASA</a></p>"]),
              "files": {"styles.css": CSS},
              "explain": ["The email link fills in the subject Hello club.", "NASA opens in a new tab."]},
  "mistakes": [
    {"wrong": "<a href=\"club@school.com\">Email us</a>", "why": "Without mailto:, the browser looks for a file with that name.", "right": "<a href=\"mailto:club@school.com\">Email us</a>"},
    {"wrong": "mailto:club@school.com?subject=Join the club", "why": "Spaces are not allowed in an address. Use %20.", "right": "mailto:club@school.com?subject=Join%20the%20club"},
    {"wrong": "<a href=\"https://www.nasa.gov\" target=\"blank\">", "why": "The special value needs its underscore: _blank.", "right": "<a href=\"https://www.nasa.gov\" target=\"_blank\">"}],
  "practice": [
    {"level": "Easy", "title": "An email link", "task": "<p>Make a link that starts a new email to <code>art@school.com</code>.</p>",
     "starter": ["<!-- Write the email link here -->"], "solution": ["<a href=\"mailto:art@school.com\">Email the art club</a>"],
     "explain": pts("mailto: comes before the address.")},
    {"level": "Medium", "title": "Add a subject", "task": "<p>Make the email link fill in the subject <strong>Art club</strong>.</p>",
     "starter": ["<a href=\"mailto:art@school.com\">Email us</a>"], "solution": ["<a href=\"mailto:art@school.com?subject=Art%20club\">Email us</a>"],
     "explain": pts("?subject= adds the subject, and %20 is the space.")},
    {"level": "Challenge", "title": "New tabs for every link", "task": "<p>Make every link on the page open a new tab with one tag in the head.</p>",
     "starter": site("Links", ["<p><a href=\"https://www.nasa.gov\">NASA</a></p>", "<p><a href=\"https://www.esa.int\">ESA</a></p>"], head=["<!-- One tag here -->"]), "files": {"styles.css": CSS},
     "solution": site("Links", ["<p><a href=\"https://www.nasa.gov\">NASA</a></p>", "<p><a href=\"https://www.esa.int\">ESA</a></p>"], head=["<base target=\"_blank\">"]), "solution_files": {"styles.css": CSS},
     "explain": pts("base sets the target for every link that has none.")}]},
]
notes = {"title": "Section 9 Notes: A Website with Several Files",
         "summary": "Detailed notes for Section 9 of HTML and CSS Advanced: websites as folders of files, file names, index.html, relative and absolute paths, external stylesheets and the link tag, menus that link your pages, the cascade, mailto: email links, and link targets with base.",
         "concepts": concepts}
json.dump(notes, open(C2 / "notes-9.json", "w"), indent=1, ensure_ascii=False)
open(C2 / "notes-9.json", "a").write("\n")
print("concepts", len(concepts))
