"""Builds content/css-course/notes-1.json (CSS Basic Section 1 notes; key word cards, alt text and Remember points come from
make_css_section1.py). Run: python3 scripts/make_css_notes1.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_css_section1 import T, ALT, REM, CC, CSS, page, css   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], "say": T[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"css-course/{name}.svg", "alt": ALT[key]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def task(level, title, text, html, start, end, explain, unlock=False):
    t = {"level": level, "title": title, "task": text, "starter": html[0], "files": start,
         "solution": html[1], "solution_files": end, "explain": pts(*explain)}
    if unlock:   # Try it lets the learner change index.html too
        t["unlock"] = True
    return t


ZOO = page(["<h1>City Zoo</h1>", "<p>Open every day.</p>"], "Zoo")
SHOP = page(["<h1>Toy Shop</h1>", "<p>New games today!</p>"], "Toy Shop")

concepts = [
 {"id": "what-css-is", "lesson": "what-css-is", "title": "What CSS is",
  "intro": "<p>A web page is made of two languages. <strong>HTML</strong> says what is on the page: the headings, paragraphs, pictures and links. <strong>CSS</strong> says how it looks: the colours, sizes, fonts and spacing. The look of something is its <strong>style</strong>. The same HTML can look completely different with different CSS.</p>",
  "terms": terms("CSS", "Style"),
  "steps": ["Open the <strong>index.html</strong> tab to see what is on the page. It is locked, because you only write CSS.",
            "Open the <strong>styles.css</strong> tab. This is where your CSS goes.",
            "Change a colour in styles.css.",
            "Press <strong>Run</strong> and watch the page change. The words stay the same."],
  "images": [im("css-plain-vs-styled", "plain")],
  "example": {"title": "two looks for one page", "intro": "<p>Click <strong>Try it</strong>, then change <code>black</code> to <code>white</code> and <code>gold</code> to <code>navy</code>. Press Run.</p>",
              "code": ZOO, "files": css("body {", "  background-color: black;", "}", "h1 {", "  color: gold;", "}", "p {", "  color: white;", "}"),
              "explain": ["The HTML gives the heading and the paragraph.", "The CSS makes the page dark, the heading gold and the paragraph white.", "Changing only the CSS gives the page a new look."]},
  "mistakes": [
    {"wrong": "h1 { color: blue; }\n(page uses h2)", "why": "A rule only styles the tags it names. If the page has no h1, nothing changes.", "right": "h2 { color: blue; }"},
    {"wrong": "Typing CSS into index.html", "why": "In this course the HTML is given and locked. Your CSS goes in the styles.css tab.", "right": "styles.css:\nh1 { color: blue; }"}],
  "remember": REM[1],
  "practice": [
    task("Easy", "A blue heading", "<p>Make the heading blue.</p>", (ZOO, ZOO), css(""), css("h1 { color: blue; }"),
         ["The rule starts with h1, the tag the page uses."]),
    task("Medium", "A dark page", "<p>Give the body a black background and make the paragraph white, so it is easy to read.</p>", (ZOO, ZOO), css(""),
         css("body {", "  background-color: black;", "}", "p { color: white; }"), ["body colours the whole page.", "Light text on a dark background is easy to read."]),
    task("Challenge", "Your own look", "<p>Give the Toy Shop page a look of your own: a background colour for the body, and different colours for the h1 and the p.</p>",
         (SHOP, SHOP), css(""), css("body {", "  background-color: ivory;", "}", "h1 { color: red; }", "p { color: purple; }"),
         ["Your colours will be different. That is fine.", "Check that all the text is easy to read."])]},
 {"id": "your-first-rule", "lesson": "your-first-rule", "title": "Your first rule",
  "intro": "<p>CSS is written as <strong>rules</strong>. A rule picks what to style, then says how to style it. The rule <code>h1 { color: red; }</code> makes every h1 heading red. The property <strong>color</strong> sets the text colour. CSS uses the US spelling, with no u.</p>",
  "terms": terms("Rule", "color"),
  "steps": ["Write the name of the tag to style, with no angle brackets: <code>h1</code>.",
            "Add a space and an opening curly bracket <code>{</code>.",
            "Write <code>color:</code>, a colour name such as <code>red</code>, and a semicolon.",
            "Close the rule with <code>}</code>.",
            "Press Run. Every h1 on the page is red."],
  "images": [im("css-first-rule", "first")],
  "example": {"title": "a rule for each tag", "intro": "<p>Click <strong>Try it</strong>. Change <code>teal</code> to <code>crimson</code> and press Run.</p>",
              "code": ZOO, "files": css("h1 { color: teal; }", "p { color: purple; }"),
              "explain": ["The h1 rule only styles the heading.", "The p rule only styles the paragraph."]},
  "mistakes": [
    {"wrong": "h1 { colour: red; }", "why": "CSS uses the US spelling. The browser ignores colour.", "right": "h1 { color: red; }"},
    {"wrong": "<h1> { color: red; }", "why": "In CSS, the tag name has no angle brackets.", "right": "h1 { color: red; }"}],
  "remember": REM[2],
  "practice": [
    task("Easy", "A red paragraph", "<p>Make the paragraph red.</p>", (ZOO, ZOO), css(""), css("p { color: red; }"), ["The rule starts with p."]),
    task("Medium", "Fix the spelling", "<p>The heading should be green. Fix the rule.</p>", (SHOP, SHOP), css("h1 { colour: green; }"), css("h1 { color: green; }"),
         ["CSS spells it color."]),
    task("Challenge", "Two colours", "<p>Make the heading orange and the paragraph navy.</p>", (SHOP, SHOP), css(""),
         css("h1 { color: orange; }", "p { color: navy; }"), ["Write one rule for each tag."])]},
 {"id": "parts-of-a-rule", "lesson": "parts-of-a-rule", "title": "The parts of a rule",
  "intro": "<p>Every rule has the same parts: <code>selector { property: value; }</code>. The <strong>selector</strong> picks what to style. The <strong>property</strong> is what to change. The <strong>colon</strong> joins it to its <strong>value</strong>, which is its setting, and the <strong>semicolon</strong> ends the declaration. A property, a colon, a value and a semicolon make a <strong>declaration</strong>. The <strong>curly brackets</strong> hold the declarations, and one rule can hold many of them.</p>",
  "terms": terms("Selector", "Property", "Colon", "Value", "Semicolon", "Declaration", "Curly brackets"),
  "steps": ["Write the selector, then <code>{</code>.",
            "On the next line, indent two spaces and write a declaration: <code>color: white;</code>.",
            "Add more declarations, one on each line, each ending with a semicolon.",
            "Close the rule with <code>}</code> on its own line.",
            "Press Run. If nothing happens, check for a missing semicolon or bracket."],
  "images": [im("css-rule-parts", "parts")],
  "example": {"title": "a heading band", "intro": "<p>Click <strong>Try it</strong>, then add <code>font-size: 48px;</code> as a new line and press Run.</p>",
              "code": ZOO, "files": css("h1 {", "  color: white;", "  background-color: green;", "  text-align: center;", "}"),
              "explain": ["The selector is h1.", "The rule has three declarations.", "background-color colours the space behind the text."]},
  "mistakes": [
    {"wrong": "h1 {\n  color: navy\n  font-size: 40px;\n}", "why": "The first declaration has no semicolon, so the browser cannot read the rule.", "right": "h1 {\n  color: navy;\n  font-size: 40px;\n}"},
    {"wrong": "h1 {\n  color = navy;\n}", "why": "A declaration uses a colon, not an equals sign.", "right": "h1 {\n  color: navy;\n}"},
    {"wrong": "h1 {\n  color: navy;", "why": "The rule has no closing bracket, so the rules after it can stop working.", "right": "h1 {\n  color: navy;\n}"}],
  "remember": REM[3],
  "practice": [
    task("Easy", "Name the parts", "<p>Write a rule that makes the paragraph brown. Then say which part is the selector, the property and the value.</p>",
         (ZOO, ZOO), css(""), css("p { color: brown; }"), ["p is the selector.", "color is the property and brown is the value."]),
    task("Medium", "Fix the rule", "<p>The heading should be white on navy, but the rule does not work. Fix it.</p>", (SHOP, SHOP),
         css("h1 {", "  color: white", "  background-color: navy;", "}"), css("h1 {", "  color: white;", "  background-color: navy;", "}"),
         ["Every declaration ends with a semicolon."]),
    task("Challenge", "Three declarations", "<p>Give the heading a text colour, a background colour and <code>text-align: center</code>, in one rule.</p>", (SHOP, SHOP), css(""),
         css("h1 {", "  color: yellow;", "  background-color: purple;", "  text-align: center;", "}"), ["One pair of curly brackets holds all three declarations."])]},
 {"id": "where-css-lives", "lesson": "where-css-lives", "title": "Where CSS lives",
  "intro": "<p>CSS can go in three places. An <strong>inline style</strong> is a style attribute on one tag. A <strong>style tag</strong> in the head holds rules for one page. A <strong>stylesheet</strong> is a separate .css file that many pages can share. A <strong>link tag</strong> in the head joins the stylesheet to the page. This course uses a stylesheet called styles.css, because one change restyles every page that links to it.</p>",
  "terms": terms("Inline style", "style tag", "Stylesheet", "link tag"),
  "steps": ["Write your rules in a file called <code>styles.css</code>.",
            "In the head of each page, add <code>&lt;link rel=\"stylesheet\" href=\"styles.css\"&gt;</code>.",
            "Check that the name in <code>href</code> matches the file name exactly, with the same small letters.",
            "Press Run. Every page with the link uses the same rules."],
  "images": [im("css-three-places", "places"), im("css-link-tag", "link")],
  "example": {"title": "the link at work", "intro": "<p>Click <strong>Try it</strong>, then click the index.html tab and find the link tag in the head.</p>",
              "code": ZOO, "files": css("h1 { color: darkgreen; }"),
              "explain": ["The link tag in the head names styles.css.", "So the rule in styles.css styles the heading."]},
  "mistakes": [
    {"wrong": "href=\"style.css\"", "why": "The file is called styles.css. A name that does not match means no CSS at all.", "right": "href=\"styles.css\""},
    {"wrong": "<link href=\"styles.css\">", "why": "Without rel=\"stylesheet\" the browser does not know it is a stylesheet.", "right": "<link rel=\"stylesheet\"\n  href=\"styles.css\">"}],
  "remember": REM[4],
  "practice": [
    task("Easy", "Use the stylesheet", "<p>Make the heading purple, using styles.css.</p>", (ZOO, ZOO), css(""), css("h1 { color: purple; }"),
         ["The link tag in index.html already joins styles.css."]),
    task("Medium", "Move an inline style", "<p>In this task the index.html tab is unlocked. Delete the style attribute from the h1, and write the same style as a rule in styles.css.</p>",
         (page(['<h1 style="color: red;">', "  City Zoo", "</h1>"], "Zoo"), page(["<h1>", "  City Zoo", "</h1>"], "Zoo")), css(""), css("h1 { color: red; }"),
         ["The page looks the same, but the style now lives in styles.css."], unlock=True),
    task("Challenge", "Fix the link", "<p>The page has no style. The index.html tab is unlocked. Find the mistake in the link tag and fix it.</p>",
         (["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Zoo</title>", '    <link rel="stylesheet"', '      href="style.css">', "  </head>", "  <body>",
           "    <h1>City Zoo</h1>", "  </body>", "</html>"], page(["<h1>City Zoo</h1>"], "Zoo")),
         css("h1 { color: green; }"), css("h1 { color: green; }"), ["The href must say styles.css, the exact file name."], unlock=True)]},
 {"id": "css-comments", "lesson": "css-comments", "title": "CSS comments",
  "intro": "<p>A <strong>CSS comment</strong> is a note for people. It starts with <code>/*</code> and ends with <code>*/</code>, and the browser skips everything between them. Use comments to label the parts of a stylesheet, or put one around a rule to switch it off while you test. HTML comments do not work in CSS.</p>",
  "terms": terms("CSS comment"),
  "steps": ["Type <code>/*</code>, your note, then <code>*/</code>.",
            "Put a comment above a rule to say what it styles.",
            "To switch a rule off, put <code>/*</code> before it and <code>*/</code> after it.",
            "Press Run. Take the marks away to switch the rule on again."],
  "images": [im("css-comment", "comment")],
  "example": {"title": "a labelled stylesheet", "intro": "<p>Click <strong>Try it</strong>. Take the comment marks away from the p rule and press Run.</p>",
              "code": ZOO, "files": css("/* Heading */", "h1 { color: navy; }", "", "/* Switched off */", "/* p { color: red; } */"),
              "explain": ["The first comment labels the h1 rule.", "The p rule is inside a comment, so the paragraph stays black."]},
  "mistakes": [
    {"wrong": "<!-- Heading -->\nh1 { color: navy; }", "why": "An HTML comment is not a CSS comment. It breaks the rule under it.", "right": "/* Heading */\nh1 { color: navy; }"},
    {"wrong": "/* Heading\nh1 { color: navy; }", "why": "The comment never ends, so the rule is skipped too.", "right": "/* Heading */\nh1 { color: navy; }"}],
  "remember": REM[5],
  "practice": [
    task("Easy", "Label a rule", "<p>Add a comment above the rule that says what it styles.</p>", (ZOO, ZOO), css("h1 { color: teal; }"),
         css("/* Main heading */", "h1 { color: teal; }"), ["Your words can be different."]),
    task("Medium", "Switch it off", "<p>Switch off the p rule with a comment, so the paragraph is black.</p>", (SHOP, SHOP), css("h1 { color: blue; }", "p { color: red; }"),
         css("h1 { color: blue; }", "/* p { color: red; } */"), ["The whole rule goes between /* and */."]),
    task("Challenge", "Fix the comment", "<p>The heading should be maroon. Fix the comment.</p>", (SHOP, SHOP), css("<!-- Heading -->", "h1 { color: maroon; }"),
         css("/* Heading */", "h1 { color: maroon; }"), ["CSS comments use /* and */."])]},
]

notes = {"title": "Section 1 Notes: Meet CSS",
         "summary": "Detailed notes for Section 1 of CSS Basic: what CSS is, your first rule, the parts of a rule, the three places CSS can live with the link tag, and CSS comments, with diagrams, worked examples, common mistakes and practice tasks.",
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
    json.dump(notes, open(CC / "notes-1.json", "w"), indent=1, ensure_ascii=False)
    open(CC / "notes-1.json", "a").write("\n")
    print("concepts", len(concepts))
